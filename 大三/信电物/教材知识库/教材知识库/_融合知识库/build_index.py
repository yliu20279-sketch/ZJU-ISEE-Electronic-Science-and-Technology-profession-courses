# -*- coding: utf-8 -*-
"""自动概念/术语索引构建 —— 让融合回答不再依赖"手写概念卡"。

背景：原先 synthesis/concepts.json 只有 8 个**人工**节点，学生问的问题只要不在
这 8 个里，就退回普通检索、于是回答又变成"按书分列"。要覆盖"任意问题"，
概念层必须**自动、全量**地从四书语料里长出来。

本脚本从 chunks_all.jsonl 自动抽取：
  · 术语词表：chunk.keywords + 小节标题 + 正文里的「中文（English）」对照
  · 每个术语的 df（出现在多少块）/ 覆盖书目 / 页码锚点 / 英文别名
  · **跨书术语**（≥2 本书都出现）—— 这些才是"四书融合"的真正骨架
产物：
  index/terms.json    术语 → {df, idf, books, pages, aliases, cross}
  index/aliases.tsv   中英/别名归并（供同义扩展）
  index/TERMS.md      人可读的术语总览（按跨书覆盖排序）

用法：python build_index.py
"""
import json
import math
import re
from collections import defaultdict

# 前缀污染用的功能字集：跨行/跨页处上一行末尾的字会粘到术语前面
# （实测「一半导体」「为倒格矢」「几种场效应晶体管」「例如发光二极管」「和费兰克尔缺陷」）。
FUNC_PREFIX = set("一为和与及或则其即在被所由从对将把并而也又更最只要会能可该此这那些个"
                  "中上下前后时了的是有和几例多各某双全同若如果")
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "index"

CJK = re.compile(r"[\u4e00-\u9fff]")
# 「中文（English）」/「English（中文）」对照
RE_ZH_EN = re.compile(r"([\u4e00-\u9fff]{2,10})\s*[（(]\s*([A-Za-z][A-Za-z0-9 \-\+]{2,40})\s*[）)]")
RE_EN_ZH = re.compile(r"([A-Za-z][A-Za-z0-9 \-\+]{2,40})\s*[（(]\s*([\u4e00-\u9fff]{2,10})\s*[）)]")
# 标题前的编号：1.2 / 1.2.3 / 第3章 / (2-5)
RE_HEADNUM = re.compile(r"^\s*(第\s*[0-9一二三四五六七八九十]+\s*[章节]|[0-9]+(\.[0-9]+)*|[（(][0-9\-]+[）)])\s*")
# \macro 形式的 LaTeX 命令名（要过滤：它们会从公式里漏进 keywords）
RE_MACRO = re.compile(r"\\([A-Za-z]{2,})")

# ---- 英文别名清洗 / 拆词恢复 ----
# OCR 常把 "allowed energy band" 识别成 "allowedenergyband"、把折行的
# "simple triclinic lattice" 识别成 "simpletricliniclat- tice"。这里用一份
# 物理/半导体常用英文词表做**贪心最长匹配**拆词，把无空格复合词恢复成带空格形式，
# 这样英文提问 "allowed energy band" 才能命中别名（否则只匹配无空格形态）。
PHYS_WORDS = set("""
allowed elemental ternary binary optical electrical thermal chemical mechanical quantum
electronic photonic magnetic electric dielectric ferroelectric pyroelectric piezoelectric
energy band gap state level electron hole phonon photon photo plasma polariton plasmon
carrier charge current voltage field potential force flux density concentration mobility
crystal lattice vector basis primitive unit cell axis direction plane reciprocal point
junction diode transistor gate source drain channel base collector emitter contact ohmic
schottky mos cmos mosfet fet bjt led pin pn np hbt hemt mems
metal oxide insulator semiconductor substrate heterojunction homojunction interface
surface bulk depletion inversion accumulation diffusion drift recombination generation
conduction valence intrinsic extrinsic majority minority equilibrium steady transient dynamic
linear nonlinear ideal real effective direct indirect radiative nonradiative
frequency wavelength speed velocity momentum mass spin temperature pressure power gain
noise signal sensor amplifier oscillator switch rectifier regulator memory logic
fabrication process integration package reliability yield cost application trend future
review summary conclusion method model equation constant coefficient parameter variable
function distribution probability wave scattering tunneling resonance emission absorption
device circuit system array cell module layer film structure material compound element
region mode phase cycle period micro nano thin
fermi boltzmann dirac bloch bragg pauli einstein ohm ampere lorentz maxwell
luminescence photovoltaic conductivity resistivity permeability susceptibility tensor matrix
operator hamiltonian theorem theory approximation boundary condition solution integral
derivative gradient laplacian entropy enthalpy free expansion coefficient
electroluminescence heterostructure superlattice microstructure nanocrystal nanorod nanowire
crystallography polymorphism stoichiometry heterojunction homojunction
photoconductor photodiode photodetector electroluminescent luminescent radiative nonradiative
""".split())


def split_en(en):
    """清洗一个英文别名；OCR 吞掉空格的复合词用物理词表拆词恢复。
    返回清洗后的字符串，或 None（噪声丢弃）。"""
    if not en:
        return None
    en = re.sub(r"\s+", " ", en).strip()
    if not re.fullmatch(r"[A-Za-z][A-Za-z \-]*", en):   # 仅允许字母、空格、连字符
        return None
    if len(en) > 30:
        return None
    if " " in en:
        # 已有空格：拒绝折行伪迹（- 与空格相邻，如 "simpletricliniclat- tice"）
        if re.search(r"[- ] ?[- ]", en) or re.search(r"\s-\w|-\s", en):
            return None
        return en
    s = en.lower()
    if not s.isalpha():
        return None
    # 无空格：贪心最长匹配拆词
    i, parts = 0, []
    while i < len(s):
        hit = None
        for L in range(min(14, len(s) - i), 1, -1):
            if s[i:i + L] in PHYS_WORDS:
                hit = s[i:i + L]
                break
        if hit:
            parts.append(hit)
            i += len(hit)
        else:
            parts.append(s[i])
            i += 1
    # 含单字母噪声（如 x-xo -> xxo）直接丢弃
    if any(len(p) == 1 and p not in ("a", "i") for p in parts):
        return None
    # 至少要含一个真实物理词，否则视为乱码
    if not any(p in PHYS_WORDS for p in parts):
        return None
    return " ".join(parts) if len(parts) >= 2 else (s if len(s) <= 13 else None)
# 已知 LaTeX 关键字/希腊字母名（即使偶尔不带反斜杠也过滤）
LATEX_STOP = set("""
mathrm aligned frac right left quad times partial delta begin end array varepsilon varphi
alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma
tau upsilon phi chi psi omega prime boldsymbol overline sqrt cdot cdots ldots dots text sum int
infty nabla propto approx equiv leq geq neq pm mp otimes oplus to leftarrow rightarrow
langle rangle lceil rceil lfloor rfloor forall exists in notin subset cap cup star ast circ bullet
limits displaystyle textstyle scriptstyle mathbf mathit mathcal mathbb mathsf mathtt operatorname
dfrac tfrac binom vec hat tilde widehat widetilde bar overline underline stackrel overset underset
""".split())

STOP = set("""
我们 可以 这个 那个 这些 那些 由于 因此 所以 但是 如果 这样 就是 不是 以及 并且 其中 通过
对于 关于 进行 具有 表示 例如 如图 如表 所示 得到 一个 一种 必须 应该 能够 需要 因为 于是
上述 以下 以上 下面 上面 如下 即可 就是 这是 那是 如果 那么 而且 或者 还有 没有 什么 怎么
本书 本章 本节 该 其 之 与 和 或 在 是 的 了 和 等 中 上 下 内 外 时 后 前 由 为 以 及 而
""".split())


def strip_head(s: str) -> str:
    return RE_HEADNUM.sub("", s or "").strip()


def ok_term(t: str) -> bool:
    t = t.strip()
    if not t or t in STOP or t.lower() in LATEX_STOP:
        return False
    if CJK.search(t):
        return 2 <= len(t) <= 10
    t2 = t.replace(" ", "")
    return 3 <= len(t2) <= 30 and bool(re.search(r"[A-Za-z]", t2))


def main():
    rows = [json.loads(l) for l in (HERE / "chunks_all.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    N = len(rows)
    print(f"载入 {N} 个知识块")

    # ---- 术语统计 ----
    df = defaultdict(int)                        # 出现在多少块
    books = defaultdict(set)                     # 覆盖哪些书
    pages = defaultdict(list)                    # 页码锚点 (code, page)
    titles = defaultdict(set)                    # 作为小节标题出现过
    alias_pairs = defaultdict(set)               # canonical -> aliases

    for r in rows:
        code = r.get("code")
        pg = (r.get("pages") or [0])[0] + 1
        seen = set()
        txt = r.get("text") or ""
        macros = {m.lower() for m in RE_MACRO.findall(txt)}   # 本块里出现的 LaTeX 宏名

        for kw in (r.get("keywords") or []):
            k = (kw or "").strip().lower()
            if ok_term(k) and k not in macros and not k.startswith("\\"):
                seen.add(k)

        ttl = strip_head(r.get("title") or "")
        if ok_term(ttl):
            seen.add(ttl)
            titles[ttl].add(code)
        # 标题里按标点/空格切出更多短语
        for seg in re.split(r"[\s、，,；;：:/·\-—]+", ttl):
            seg = seg.strip()
            if ok_term(seg):
                seen.add(seg)

        # 中英对照
        for zh, en in RE_ZH_EN.findall(txt):
            zh, en = zh.strip(), en.strip()
            if ok_term(zh) and re.search(r"[A-Za-z]", en):
                e2 = split_en(en)
                if e2:
                    alias_pairs[zh].add(e2)
                    # 同时保留原始（无空格）形态，兼容"photoluminescence"这类整词提问
                    ec = en.lower()
                    if ec.replace("-", "").isalpha() and 3 <= len(ec) <= 18 and ec != e2:
                        alias_pairs[zh].add(ec)
                seen.add(zh.lower())
        for en, zh in RE_EN_ZH.findall(txt):
            en, zh = en.strip(), zh.strip()
            if ok_term(zh) and re.search(r"[A-Za-z]", en):
                e2 = split_en(en)
                if e2:
                    alias_pairs[zh].add(e2)
                    ec = en.lower()
                    if ec.replace("-", "").isalpha() and 3 <= len(ec) <= 18 and ec != e2:
                        alias_pairs[zh].add(ec)
                seen.add(zh.lower())

        for t in seen:
            df[t] += 1
            books[t].add(code)
            pages[t].append((code, pg))

    # ---- 组装 ----
    terms = {}
    for t, d in df.items():
        if d < 2:                     # 只出现一次的噪声多，丢弃
            continue
        bs = sorted(books[t])
        terms[t] = {
            "df": d,
            "idf": round(math.log(N / d), 3),
            "books": bs,
            "cross": len(bs) >= 2,
            "cross3": len(bs) >= 3,
            "pages": sorted(set(pages[t]))[:40],
            "as_title_in": sorted(titles.get(t, [])),
            "aliases": sorted(alias_pairs.get(t, set()))[:8],
        }

    # ---- 二遍：短语挖掘 ----
    # chunk.keywords 会漏掉核心复合术语（如「倒格子」「能带图」「有效质量」）。
    # 这里直接在正文里挖 2–7 字 n-gram，保留「出现在 ≥5 块 且 跨 ≥2 本书」的，
    # 这类短语才是真正"四书共有的概念骨架"。
    # 关键修正：连字符（中/英短横、en/em dash）会打断 CJK 连续串，导致「费米-狄拉克分布」
    # 被切成「费米」「狄拉克分布」而漏掉整词。这里先把多种横杠归一为一个占位符再挖。
    RE_LATEX = re.compile(r"\$[^$]*\$|\\[A-Za-z]+")
    DASH = "‐"  # 归一化后的占位连字符（非常用字，不会与正文冲突）
    DASHES = "‐-–—−－~∼"

    def norm_dash(s: str) -> str:
        for d in DASHES:
            s = s.replace(d, DASH)
        return s
    g_df = defaultdict(int)
    g_books = defaultdict(set)
    g_pages = defaultdict(list)
    for r in rows:
        txt = norm_dash(RE_LATEX.sub(" ", r.get("text") or ""))
        code = r.get("code")
        pg = (r.get("pages") or [0])[0] + 1
        grams = set()
        for run in re.findall(r"[\u4e00-\u9fff" + DASH + r"]{2,}", txt):
            if run == DASH or run.startswith(DASH) or run.endswith(DASH):
                continue
            for n in (2, 3, 4, 5, 6, 7):
                for i in range(len(run) - n + 1):
                    grams.add(run[i:i + n])
        for g in grams:
            g_df[g] += 1
            g_books[g].add(code)
            g_pages[g].append((code, pg))

    EDGE_STOP = set("的了和与或及在是把被对为以于由此其该那很更最将若第们也都很就才再又且则而")
    GENERIC = set("""
情况 关系 考虑 不同 分别 确定 之间 说明 两个 常数 相同 可能 结果 它们 体中 定义 时候 一般
进行 具有 表示 得到 应该 能够 需要 由于 因此 所以 但是 如果 就是 不是 以及 并且 其中 通过
对于 关于 必须 可以 一个 一种 任何 各种 所有 主要 重要 基本 特殊 通常 简单 复杂 容易 明显
显然 实际 理论 数值 计算 方法 问题 内容 部分 形式 作用 影响 变化 增加 减少 提高 降低 达到
超过 小于 大于 等于 近似 精确 估计 大约 依次 同时 而且 或者 还有 没有 什么 怎么 上面 下面
如下 例如 如图 如表 所示 上述 以下 以上 即为 一定 各自 彼此 相互 包含 包括 属于 位于 存在
出现 发生 产生 引起 导致 使得 从而 进而 于是 然而 不过 此外 另外 首先 其次 最后 总之 综上
可见 比如 前面 后面 左边 右边 根据 给出 满足 分析 描述 随着 式中 理想 范围 位置 应用 表达
情况 况下 时候 之间 一般 通常 这样 那样 怎样 如何 是否 因此 可知 同理 反之 所谓 不妨
区别 有什么 什么 怎么 为什么 工作原理 原理 作用 影响 特点 特征 规律 关系 分类 类型 种类
对比 比较 使用 介绍 说明 定义 含义 概念 内容 方法 过程 结果 目的 意义 条件 情况 问题
""".split())

    def looks_term(s):
        return bool(s) and s[0] not in EDGE_STOP and s[-1] not in EDGE_STOP \
            and s not in STOP and s not in GENERIC

    # 不做"极大化"剪枝：碎片（载流/流子）与真术语（载流子）并存无害——
    # ask.py 匹配时按"长词优先 + 覆盖去重"择优，短碎片不会被选中。
    # 索引端只保留三条：出现≥5 块、跨≥2 本书、非通用词。
    # 关键修正：早期版本用 `g in df` 直接跳过——但 `df` 里含大量 df<2 的
    # 一次性关键词（如「布洛赫」只在 1 个块的 keywords 里出现），它们**不会**进
    # terms（下面 d<2 被丢），于是既挡住正文挖掘、自己又消失，导致「布洛赫」这种
    # 真术语被漏掉、只剩「布洛/洛赫」碎片。改为：只有当该词**确实已作为术语存活**
    # （df[g]≥2）时才走「合并」，否则按正文挖掘正常收编。
    mined = []
    for g, d in g_df.items():
        g = g.replace(DASH, "-")
        if d < 5 or len(g_books[g]) < 2 or not looks_term(g):
            continue
        mined.append((d, g))
    mined.sort(reverse=True)
    # 不设 df 截断：按 df 排序截断会把「倒格子(df=10)」这类低频关键术语挤出榜外，
    # 而留下「情况/关系」等高频垃圾。全量保留（匹配是 O(词表) 的字符串包含，足够快）。
    for d, g in mined:
        bs = sorted(g_books[g])
        if g in terms:          # 已由关键词/标题得到 → 合并（取更大 df、并集书目/页码）
            cur = terms[g]
            cur["df"] = max(cur["df"], d)
            cur["idf"] = round(math.log(N / cur["df"]), 3)
            cur["books"] = sorted(set(cur["books"]) | set(bs))
            cur["cross"] = len(cur["books"]) >= 2
            cur["cross3"] = len(cur["books"]) >= 3
            cur["pages"] = sorted(set(cur["pages"]) | set(g_pages[g]))[:40]
            cur["mined"] = True
        else:
            terms[g] = {"df": d, "idf": round(math.log(N / d), 3), "books": bs,
                        "cross": len(bs) >= 2, "cross3": len(bs) >= 3,
                        "pages": sorted(set(g_pages[g]))[:40],
                        "as_title_in": [], "aliases": [], "mined": True}
    print(f"短语挖掘收编 {len(mined)} 个术语（df≥5 且跨≥2 书）")

    # ---- 前缀污染合并 ----
    # chunk.keywords / n-gram 挖掘会在跨行处把上一行末尾的字粘到术语前面，
    # 产生「一半导体」「为倒格矢」「几种场效应晶体管」这类伪词条。
    # 若去掉首字后是一个已存在的术语，就并回去（合并 df/books/pages/aliases）并删除伪词条。
    for _t in list(terms):
        if (len(_t) >= 3 and _t[0] in FUNC_PREFIX and _t[1:] in terms
                and terms[_t].get("df", 0) <= terms[_t[1:]].get("df", 0)):
            _host = terms[_t[1:]]
            _src = terms[_t]
            _host["df"] = max(_host.get("df", 0), _src.get("df", 0))
            _host["books"] = sorted(set(_host.get("books", [])) | set(_src.get("books", [])))
            _host["cross"] = len(_host["books"]) >= 2
            _host["cross3"] = len(_host["books"]) >= 3
            _host["pages"] = sorted(set(_host.get("pages", [])) | set(_src.get("pages", [])))[:40]
            _host["aliases"] = sorted(set(_host.get("aliases", [])) | set(_src.get("aliases", [])))[:8]
            del terms[_t]
    print(f"前缀污染合并后术语数：{len(terms)}")

    # ---- 三遍：权威词种注入（联网+学科交叉核实后的黄金术语表）----
    # 挖掘器会因「连字符打断 / 词长>5 / df 偏低」漏掉核心复合术语
    # （费米-狄拉克分布、高电子迁移率晶体管、平带电压…）。这里把人工核对过的
    # 学科黄金术语作为「种子」并入索引：用语料真实 df 计算，确保这些核心概念
    # 一定可被融合检索识别；并补齐规范英文别名。
    import importlib.util as _ilu
    _gp = Path(r"C:/Users/puppy/QSYNC/文档/workbuddy/文件处理python/textbook_kb/_term_golden.py")
    _spec = _ilu.spec_from_file_location("_term_golden", str(_gp))
    _golden_mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_golden_mod)
    GOLDEN = getattr(_golden_mod, "GOLDEN", [])

    # 预建 术语→术语 的反向索引，便于找 host（同义宿主）。
    #
    # 教训：**绝不能用子串匹配找 host**。黄金词条「金属-氧化物-半导体」会被
    # find_host 判成宿主「半导体」（因为前者包含后者），于是把 MOS /
    # metal-oxide-semiconductor 这些**属于 MOSFET 的别名**并到了「半导体」上
    # ——别名污染，检索时问「半导体」会把肖特基、MOS 全捞回来。
    # 现在只接受：① 完全相等；② 仅连字符形态不同（金属-氧化物-半导体 ≡ 金属氧化物半导体）。
    _DASH = "‐-–—−－~∼"

    def _dashnorm(s: str) -> str:
        return re.sub("[" + _DASH + "]", "", s)

    _dash_idx = defaultdict(list)
    for t in terms:
        if len(t) >= 3:
            _dash_idx[_dashnorm(t)].append(t)

    def find_host(zh: str):
        if zh in terms:
            return zh
        d = _dashnorm(zh)
        if len(d) >= 3:
            cands = _dash_idx.get(d)
            if cands:
                return max(cands, key=len)
        return None

    seed_added = seed_alias = 0
    for zh, ens in GOLDEN:
        zh = (zh or "").strip()
        if not zh:
            continue
        # 语料真实出现（多种横杠都试一遍，避免「费米-狄拉克分布」因连字符形态不一而漏计）
        df_zh, books_zh, pages_zh = 0, set(), []
        for r in rows:
            tx = r.get("text") or ""
            hit = zh in tx or any(zh.replace(d, "-") in tx for d in "‐-–—−－~∼")
            if hit:
                df_zh += 1
                books_zh.add(r.get("code"))
                pages_zh.append((r.get("code"), (r.get("pages") or [0])[0] + 1))
        host = find_host(zh)
        if host:
            cur = terms[host]
            changed = False
            if zh != host and zh not in cur.get("aliases", []):
                cur.setdefault("aliases", []).append(zh); changed = True
            for e in (ens or []):
                if e.lower() not in [a.lower() for a in cur.get("aliases", [])]:
                    cur.setdefault("aliases", []).append(e); changed = True
            if df_zh > cur.get("df", 0):
                cur["df"] = df_zh
                cur["idf"] = round(math.log(N / df_zh), 3)
                cur["books"] = sorted(set(cur.get("books", [])) | books_zh)
                cur["cross"] = len(cur["books"]) >= 2
                cur["cross3"] = len(cur["books"]) >= 3
                cur["pages"] = sorted(set(cur.get("pages", [])) | set(pages_zh))[:40]
            if changed:
                cur["aliases"] = sorted(set(cur.get("aliases", [])))[:8]
                seed_alias += 1
            # 若 zh 自身在语料里高频且还不是独立主键，另立独立键，
            # 避免它只当别名、而 ask.py 早期版本不查别名时漏识别。
            if zh != host and df_zh >= 2 and zh not in terms:
                terms[zh] = {"df": df_zh, "idf": round(math.log(N / df_zh), 3),
                             "books": sorted(books_zh), "cross": len(books_zh) >= 2,
                             "cross3": len(books_zh) >= 3,
                             "pages": sorted(set(pages_zh))[:40],
                             "as_title_in": [], "aliases": sorted(set(ens or [])),
                             "seed": True, "mined": True}
                seed_added += 1
            continue
        # 无宿主：新建种子术语
        if df_zh >= 1:
            terms[zh] = {"df": df_zh, "idf": round(math.log(N / df_zh), 3),
                         "books": sorted(books_zh), "cross": len(books_zh) >= 2,
                         "cross3": len(books_zh) >= 3,
                         "pages": sorted(set(pages_zh))[:40],
                         "as_title_in": [], "aliases": sorted(set(ens or [])),
                         "seed": True, "mined": True}
            seed_added += 1
        else:
            # 语料完全未出现（如「磁阻」「费米黄金规则」）：仅作概念锚点
            terms[zh] = {"df": 0, "idf": 0.0, "books": [], "cross": False,
                         "cross3": False, "pages": [], "as_title_in": [],
                         "aliases": sorted(set(ens or [])), "seed": True,
                         "seed_only": True, "mined": False}
            seed_added += 1
    print(f"权威词种注入：新增 {seed_added} 个术语，补别名 {seed_alias} 个")

    out = {"_meta": {"chunks": N, "terms": len(terms),
                     "cross2": sum(1 for v in terms.values() if v["cross"]),
                     "cross3": sum(1 for v in terms.values() if v["cross3"])},
           "terms": terms}
    OUT.mkdir(exist_ok=True)
    (OUT / "terms.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- 别名表（中英对照，自动） ----
    #
    # 清洗两道（两处都是实测抓到的真问题）：
    # ① 键前缀污染：chunk.keywords 是自动挖的，跨行/跨页处会把上一行末尾的字粘过来——
    #    「一半导体」「为倒格矢」「几种场效应晶体管」「例如发光二极管」「和费兰克尔缺陷」。
    #    若去掉首字后恰好是一个术语，就以前者为准。
    # ② 别名错配：同一个英文缩写被多个中文键瓜分（mosfet 同时挂在「半导体场效应晶体管」
    #    「双下标电压变量」「几种场效应晶体管」；bjt 挂在「双极晶体管」「分布参数」）。
    #    一个别名只能有一个主人：**键最长者优先**（最具体），并列时取 df 大者。
    _cl = defaultdict(set)
    for t, al in alias_pairs.items():
        t2 = t
        if (t not in terms and len(t) >= 3
                and t[0] in FUNC_PREFIX and t[1:] in terms):
            t2 = t[1:]
        if t2 in terms:
            # 「见 xxx」的交叉引用痕迹粘进了英文别名（实测 二极管 → "Seepn junction diode"）
            _cl[t2] |= {re.sub(r"^(?i:see)\s*", "", a).strip() for a in al}
    _owner = {}
    for t in sorted(_cl, key=lambda x: (-len(x), -terms[x].get("df", 0))):
        for a in sorted(_cl[t]):
            _owner.setdefault(a.lower(), t)
    alias_pairs = {t: {a for a in al if _owner.get(a.lower()) == t} for t, al in _cl.items()}
    alias_pairs = defaultdict(set, alias_pairs)

    lines = ["# 自动抽取的中英别名（canonical\talias1,alias2）", "# 由 build_index.py 生成"]
    for t in sorted(alias_pairs):
        al = sorted(a for a in alias_pairs[t] if a.lower() != t.lower())
        if al:
            lines.append(f"{t}\t{','.join(al)}")
    (OUT / "aliases.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ---- 人可读总览 ----
    cross3 = sorted([t for t, v in terms.items() if v["cross3"]], key=lambda t: -terms[t]["df"])
    cross2 = sorted([t for t, v in terms.items() if v["cross"] and not v["cross3"]], key=lambda t: -terms[t]["df"])
    md = [f"# 术语总览（自动生成）\n",
          f"共 **{len(terms)}** 个术语；其中跨 **3+** 书 {len(cross3)} 个、跨 **2** 书 {len(cross2)} 个。\n",
          "\n## 跨 3 本书以上（融合主骨架，前 120 个）\n",
          "| 术语 | df | 覆盖 | 别名 |", "|---|---|---|---|"]
    for t in cross3[:120]:
        v = terms[t]
        md.append(f"| {t} | {v['df']} | {'/'.join(v['books'])} | {', '.join(v['aliases'][:3])} |")
    md.append(f"\n## 跨 2 本书（前 150 个）\n")
    md.append("| 术语 | df | 覆盖 |")
    md.append("|---|---|---|")
    for t in cross2[:150]:
        v = terms[t]
        md.append(f"| {t} | {v['df']} | {'/'.join(v['books'])} |")
    (OUT / "TERMS.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"✅ terms.json：{len(terms)} 个术语"
          f"（跨3+书 {out['_meta']['cross3']}，跨2书 {out['_meta']['cross2']}）")
    print(f"✅ aliases.tsv：{sum(1 for _ in lines)-2} 组中英别名")
    print(f"✅ TERMS.md")
    print("\n跨 3+ 书的高频术语（前 25）：")
    for t in cross3[:25]:
        print(f"   {t:<12} df={terms[t]['df']:<4} {'/'.join(terms[t]['books'])}")


if __name__ == "__main__":
    main()
