# -*- coding: utf-8 -*-
"""ask.py —— 知识库的【默认入口】：任意问题 → 融合简报（不按书分列）。

为什么要有它：原设计要靠人工先写概念卡，学生问的东西只要不在卡里就退回普通检索、
回答又变"分立"。本脚本改成**对任意问题自动生成"融合简报"**：
它把四书证据按【叙述逻辑】分节（定义/来历/公式/图像/性质/关系/应用/例题），
而不是按【书】分节；并给出差异候选、原图候选、网补建议与自检清单。
Agent 拿到这份简报，就按统一叙述成篇（书只在脚注出现）。

用法：
    python ask.py "倒格子的来历"
    python ask.py "MOSFET 的工作原理是什么" --depth 本科高年级
    python ask.py "肖特基势垒和pn结的区别" --top 40
    python ask.py "费米能级" --json > brief.json     # 结构化输出
"""
import argparse
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYN = HERE / "synthesis" / "synonyms.tsv"
ALI = HERE / "index" / "aliases.tsv"
TERMS = HERE / "index" / "terms.json"
CONCEPTS = HERE / "synthesis" / "concepts.json"

RE_CJK = re.compile(r"[\u4e00-\u9fff]")
CJK = RE_CJK  # 别名，便于与 build_index.py 保持一致
RE_SENT = re.compile(r"[。！？；;!?\n]")
DEF_CUES = ["定义为", "是指", "称为", "叫做", "称为", "即为", "是一种", "是所谓"]
# 疑问/意图词：出现在问题里但不是"概念"，不能当检索主体
# 疑问外壳：匹配前先剥掉，避免在「么/什/怎」处起步命中词表碎片
Q_WRAPPER = ["为什么说", "为什么", "什么是", "什么叫", "是什么", "怎么样", "怎样",
             "怎么", "如何", "请问", "何为", "哪些", "是否", "能不能", "可不可以",
             "有哪些", "有什么用", "干什么", "做什么", "是啥", "啥是"]
QUERY_STOP = set("区别 有什么 什么 怎么 为什么 原理 工作原理 作用 影响 特点 特征 规律 关系 "
                 "分类 类型 种类 对比 比较 使用 介绍 说明 定义 含义 概念 内容 方法 过程 结果 "
                 "目的 意义 条件 情况 问题 怎么样 如何 是否 哪些 一下 一下下 "
                 # v16：自问自答压测实测混入的虚词/碎片，列为非概念，不当检索主体
                 "留下 变化 方向 中电 导率 关系图 示意 如下 图中 所示".split())
# v16：词表里混有跨词边界挖出来的长碎片（「电子浓度和空穴」df=15、「浓度的关系」df=10、
# 「么半导体」df=5）。正向最大匹配会优先命中它们，反而把真正的术语（电子浓度 df=131）
# 盖掉。凡含这些虚词的候选一律让位给更短但干净的候选。
FUNC_CHARS = set("和的与或了是在吗呢吧啊把被而及其为之就都也很再又")

# 叙述分节（按叙述逻辑，不按书）
ASPECT_ORDER = ["定义与概念", "来历与动机", "形式化与公式", "图像与结构",
                "性质与规律", "关系与分类", "应用与器件", "例题与练习", "其他"]
ASPECT_CUES = {
    "定义与概念": ["定义", "概念", "含义", "是指", "称为", "叫做", "基本", "简介", "概述", "导论", "绪论"],
    "来历与动机": ["引言", "引论", "为什么", "目的", "意义", "背景", "历史", "起源", "发展", "提出", "需要", "用途"],
    "形式化与公式": ["方程", "公式", "推导", "证明", "理论", "关系式", "数学", "求解", "表达", "定理", "分布函数"],
    "图像与结构": ["图", "示意", "结构", "模型", "分布", "形状", "几何", "能带图", "晶格", "布里渊", "能级图"],
    "性质与规律": ["性质", "特点", "特征", "规律", "效应", "条件", "边界", "极限", "定则", "定律"],
    "关系与分类": ["分类", "类型", "种类", "对比", "比较", "区别", "关系", "体系", "演化"],
    "应用与器件": ["应用", "器件", "工艺", "制作", "设计", "测量", "实验", "电路", "晶体管", "二极管", "太阳能"],
    "例题与练习": ["例题", "习题", "练习", "思考题", "答案", "解题"],
}
# 问题类型 → 建议的叙述骨架（对应 synthesis/answer_recipes.md）
QTYPE_RULES = [
    ("R2", ["推导", "证明", "怎么得到", "为什么等于", "如何推出", "导出", "怎么推"]),
    ("R3", ["区别", "对比", "比较", "不同", "哪个好", "取舍", "差异", "vs"]),
    ("R4", ["器件", "应用", "怎么用", "工程", "工艺", "设计", "制程", "有什么用", "做什么用"]),
    ("R5", ["计算", "求", "算一下", "多少", "估算", "等于几", "多大"]),
]
QTYPE_DEFAULT = "R1"
QTYPE_SECTIONS = {
    "R1": "一句话定义 → 为什么需要它 → 形式化定义 → 直观图像 → 关键性质 → 与相邻概念关系 → 有什么用 → 常见陷阱/差异 → 速记卡",
    "R2": "已知与目标 → 关键思想 → 分步推导 → 结论 → 物理意义 → 复算提示",
    "R3": "判据先行 → 对照表 → 总结取舍 → 典型例子",
    "R4": "物理起点 → 模型 → 关键参数 → 器件行为 → 设计含义",
    "R5": "公式 → 代入（含单位） → 数值 → 数量级检验 → 解读",
}


# ------------------------------------------------------------------ 载入
def load_chunks():
    return [json.loads(l) for l in (HERE / "chunks_all.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def load_terms():
    if not TERMS.exists():
        return {}
    return json.loads(TERMS.read_text(encoding="utf-8")).get("terms", {})


def _read_pairs(path):
    m = {}
    if not path.exists():
        return m
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        canon = parts[0].strip()
        group = {canon} | {a.strip() for a in parts[1].split(",") if a.strip()}
        for w in group:
            m.setdefault(w, set()).update(group)
    return m


def synonyms_for(k, syn):
    """查同义词组。第二个分支只做**近似同形**匹配：

    旧实现是 `k in key or key in k`，于是查「半导体」时命中 key「金属-半导体势垒」，
    把肖特基势垒/金半接触整组捞了进来——「半导体」与「肖特基势垒」根本不是同义词。
    现在要求长度接近（差 ≤2 字），即只有拼写变体（如「肖特基垒」↔「肖特基势垒」）才算。
    """
    out = set(syn.get(k, set()))
    for key, grp in syn.items():
        if key != k and (k in key or key in k) and abs(len(key) - len(k)) <= 2:
            out |= grp
    return out


def load_alias_index(terms):
    """把【所有】别名来源（术语自带别名 + aliases.tsv + synonyms.tsv）合并成
    `lower_alias -> canonical_中文术语键` 的映射，供 extract_terms 做匹配使用。

    两个坑（都实测踩过）：
    ① `_read_pairs` 把同义组做成**无向图**（组里每个成员都是键），于是英文
       `semiconductor` 也成了键；若它**恰好也是被挖出来的词条**，canon 就会判成
       `semiconductor` 自己，反过来把中文别名 `半导体` 映射成 `semiconductor`
       —— 提问「半导体」时显示的概念就变成了 df=26 的 semiconductor。
       修法：canon 优先取**含中文**的那个，且用 setdefault 不让后来者覆盖。
    ② 一个别名必须只有一个主人。
    """
    amap = {}
    for t, v in terms.items():
        for a in (v.get("aliases") or []):
            if len(a) >= 2:
                amap.setdefault(a.lower(), t)

    def _pick_canon(w, grp):
        # ① 本体就是中文术语 → 用它
        if w in terms and RE_CJK.search(w):
            return w
        # ② 组里含中文的术语 → 取 df 最大者（最常用的规范名）
        cjk = [g for g in grp if g in terms and RE_CJK.search(g)]
        if cjk:
            return max(cjk, key=lambda x: terms[x].get("df", 0))
        # ③ 退而求其次：本体在词表里 → 用它自身
        if w in terms:
            return w
        other = [g for g in grp if g in terms]
        return other[0] if other else None

    for path in (ALI, SYN):
        if not path.exists():
            continue
        for w, grp in _read_pairs(path).items():
            if len(w) < 2:
                continue
            canon = _pick_canon(w, grp)
            if not canon:
                continue
            for g in grp:
                if len(g) >= 2:
                    amap.setdefault(g.lower(), canon)
    return amap


# ------------------------------------------------------------------ 抽取
# 英文停用词：仅作术语键时跳过（"the/and/for" 之类不该成为概念）
LATIN_STOP = set("the and for of to in is a an on at by with as that this or from be are was "
                 "were it its no not can will which what how why all any one two has have had "
                 "we you they he she his her their our your my i you our your "
                 "gap layer type mode side area form case part term unit line core body face size "
                 "rate time work flow load wire wall port link root seed tree grid mesh pool ring "
                 "step rule path edge node".split())
RE_BOUND = re.compile(r"[a-z0-9]")


def _match(t, ql):
    """t 是否命中问题 ql。
    中文（含 CJK）：子串即可；拉丁词：必须整词边界，避免 'and' 嵌在 'band' 里被误中。"""
    tl = t.lower()
    if RE_CJK.search(t):
        return tl in ql
    return re.search(r"(?<![a-z0-9])" + re.escape(tl) + r"(?![a-z0-9])", ql) is not None


def extract_terms(q, terms, amap=None):
    """在问题里找概念；返回 [(原形, 归一)]。

    用**正向最大匹配**（forward maximum matching）而不是「找出所有作为子串出现的词」。
    后者会让问题里的偶然片段被当成概念——实测问「为什么半导体里要讲空穴」时，
    词表里的「么半导体」(df=5) 被当成了概念。最大匹配只取**最长且对齐**的命中，
    天然避免这种跨词边界的碎片。

    匹配术语**键**与**别名**（terms.json 自带 + aliases.tsv + synonyms.tsv 三处），
    命中别名归一到其规范键。拉丁词按整词边界匹配。
    """
    ql = q.lower()
    alias_map = {}
    for t, v in terms.items():
        for a in (v.get("aliases") or []):
            if len(a) >= 2:
                alias_map[a.lower()] = t
    if amap:                       # 并入 aliases.tsv / synonyms.tsv 的别名（含英文）
        for a, t in amap.items():
            alias_map.setdefault(a, t)

    keys = {t for t in terms if len(t) >= 2}
    keys |= {a for a in alias_map if len(a) >= 2}
    # v16：术语键可能含拉丁大写（MOS电容 / HEMT / 2DEG / BJT），而 probe 已小写，
    # 不做大小写归一就永远匹配不上——压测「MOS电容的阈值电压」只认出「电容」+「阈值电压」，
    # 真正的概念「MOS电容」反而落空。这里补一份小写别名并记住回原形的映射。
    lower2orig = {}
    for k in list(keys):
        lk = k.lower()
        if lk != k and lk not in keys:
            lower2orig[lk] = k
            keys.add(lk)
    maxlen = min(max((len(k) for k in keys), default=2), 24)

    # 先剥掉疑问外壳：术语表是用「停用词过滤」挖出来的，不含「为什么/什么是」这类词，
    # 于是「为什么半导体…」会在「么」处起步，命中词表里的碎片「么半导体」(df=5)。
    # 把外壳去掉后，「半导体」自然对齐到正确起点。
    probe = ql
    for w in Q_WRAPPER:
        probe = probe.replace(w, " ")

    # 拉丁词必须按整词边界（避免 and ⊂ band）；中文没有词边界，直接匹配。
    def _latin_ok(s, i):
        j = i + len(s)
        before = probe[i - 1] if i else ""
        after = probe[j] if j < len(probe) else ""
        return not (before.isalnum()) and not (after.isalnum())

    hits, seen, i, n = [], set(), 0, len(probe)
    while i < n:
        hit = None
        for L in range(min(maxlen, n - i), 1, -1):
            cand = probe[i:i + L]
            if cand in keys and cand not in QUERY_STOP and cand not in LATIN_STOP:
                if RE_CJK.search(cand) or _latin_ok(cand, i):
                    # 含虚词的长碎片让位（见 FUNC_CHARS 注释）
                    if len(cand) >= 4 and any(ch in cand for ch in FUNC_CHARS):
                        continue
                    hit = cand
                    break
        if hit:
            # 命中可能是补进去的小写形式，要还原成词表里的原形（否则 terms.get() 取不到 df/别名）
            norm = alias_map.get(hit, lower2orig.get(hit, hit))
            if norm.lower() not in seen:        # 同一概念问句里出现多次只留一条
                seen.add(norm.lower())
                hits.append((hit, norm))
            i += len(hit)
        else:
            i += 1
    return hits


def fallback_ngrams(q, kmin=2, kmax=4):
    """词表没命中时，把问题按标点切开、再切 n-gram 当检索词。"""
    out = set()
    for seg in re.split(r"[\s,，。？！、；;:：/()（）]+", q):
        seg = seg.strip()
        if not seg:
            continue
        if RE_CJK.search(seg):
            for n in range(kmin, min(kmax, len(seg)) + 1):
                for i in range(len(seg) - n + 1):
                    out.add(seg[i:i + n])
        else:
            out.add(seg.lower())
    return out


def qtype_of(q):
    for t, cues in QTYPE_RULES:
        if any(c in q for c in cues):
            return t
    return QTYPE_DEFAULT


def aspect_of(r):
    title = r.get("title") or ""
    text = r.get("text") or ""
    # 标题优先
    for asp in ASPECT_ORDER[:-1]:
        for c in ASPECT_CUES[asp]:
            if c in title:
                return asp
    for asp in ASPECT_ORDER[:-1]:
        for c in ASPECT_CUES[asp]:
            if c in text:
                return asp
    return "其他"


# ------------------------------------------------------------------ 检索
def _count(tl, s):
    """统计术语 tl 在文本 s 中的出现次数；中文子串、拉丁按整词边界。"""
    if RE_CJK.search(tl):
        return s.count(tl)
    return len(re.findall(r"(?<![a-z0-9])" + re.escape(tl) + r"(?![a-z0-9])", s))


def score_chunks(rows, terms, idf):
    out = []
    for r in rows:
        text = (r.get("text") or "").lower()
        title = (r.get("title") or "").lower()
        kws = [str(k).lower() for k in (r.get("keywords") or [])]
        s = 0.0
        for t in terms:
            tl = t.lower()
            c = _count(tl, text)
            if c:
                s += idf.get(t, 1.0) * (min(c, 8) + 4 * _count(tl, title))
            if tl in kws:
                s += 2.0 * idf.get(t, 1.0)
        if s > 0:
            out.append((s, r))
    out.sort(key=lambda x: -x[0])
    return out


def best_sentence(text, cues, width=160):
    for s in RE_SENT.split(text or ""):
        if len(s) < 8:
            continue
        if any(c in s for c in cues):
            s = s.strip()
            return s[:width] + ("…" if len(s) > width else "")
    return ""


# ------------------------------------------------------------------ 输出
def build_brief(q, rows, terms, depth, top, book=None):
    idf = {t: v.get("idf", 1.0) for t, v in terms.items()}
    amap = load_alias_index(terms)
    found = extract_terms(q, terms, amap)
    # 过滤疑问/意图词，以及它们的碎片（"有什" ⊂ "有什么"）
    found = [(o, n) for o, n in found
             if n not in QUERY_STOP
             and not any(n in w for w in QUERY_STOP if len(w) > len(n))]
    used = [n for _, n in found] or []
    expanded = set(used)
    syn = _read_pairs(SYN)
    ali = _read_pairs(ALI)
    for _, norm in found:
        expanded |= {x.lower() for x in synonyms_for(norm, syn)}
        expanded |= {x.lower() for x in ali.get(norm, set())}
        expanded |= {x.lower() for x in (terms.get(norm, {}).get("aliases") or [])}
    if not found:                      # 只有"一个概念都没识别出来"才启用 n-gram 兜底；
        expanded |= {g.lower() for g in fallback_ngrams(q)}   # 否则碎片（"子的来"）会污染检索
    terms_all = sorted(expanded)

    pool = [r for r in rows if (not book or r.get("code") == book)]
    scored = score_chunks(pool, terms_all, idf)

    qtype = qtype_of(q)
    covered_books = sorted({r["code"] for _, r in scored[:max(top, 20)]})

    # 按叙述分节
    buckets = {a: [] for a in ASPECT_ORDER}
    for s, r in scored[: max(top * 4, 60)]:
        buckets[aspect_of(r)].append((s, r))

    # 差异候选：各书的"定义句"
    defs = {}
    for _, r in scored[:30]:
        b = r["code"]
        if b in defs:
            continue
        sent = best_sentence(r.get("text") or "", DEF_CUES)
        if sent:
            defs[b] = (r.get("chapter", ""), (r.get("pages") or [0])[0] + 1, sent)

    # 原图候选
    figs = []
    for _, r in scored[:12]:
        for a in (r.get("assets") or []):
            if "figure" in a:
                figs.append((r["code"], (r.get("pages") or [0])[0] + 1, a))

    # 网补建议
    webq = []
    canon = found[0][0] if found else (q[:12])
    en = ""
    for _, norm in found:
        al = terms.get(norm, {}).get("aliases") or []
        if al:
            en = al[0]
            break
    webq.append(f"{canon} {en}".strip() + " 原理 通俗解释")
    webq.append(f"{canon} 最新进展 review {en}".strip())
    if len(covered_books) < 3:
        webq.append(f"{canon} 与相邻概念的关系 对比")
    uncovered = [t for t in terms_all if t in terms and terms[t]["df"] <= 2]

    return {
        "question": q, "depth": depth, "qtype": qtype,
        "concepts": [{"term": o, "df": terms.get(n, {}).get("df"),
                      "books": terms.get(n, {}).get("books", []),
                      "aliases": terms.get(n, {}).get("aliases", [])} for o, n in found],
        "expanded_terms": terms_all,
        "covered_books": covered_books,
        "buckets": {a: [(int(s), r) for s, r in v[:6]] for a, v in buckets.items() if v},
        "defs": defs, "figs": figs, "web_queries": webq, "rare_terms": uncovered[:10],
        "total_hits": len(scored),
    }


def render(brief):
    L = []
    b = brief
    L.append("=" * 74)
    L.append(f"【融合简报】{b['question']}")
    L.append(f"  深度={b['depth']}   问题类型={b['qtype']}   命中块={b['total_hits']}   覆盖书={','.join(b['covered_books'])}")
    L.append("=" * 74)

    L.append("\n■ 识别到的概念")
    if b["concepts"]:
        for c in b["concepts"]:
            al = f"  (别名 {', '.join(c['aliases'][:4])})" if c["aliases"] else ""
            L.append(f"   · {c['term']}   df={c['df']}  覆盖={','.join(c['books'])}{al}")
    else:
        L.append("   （词表无直接命中，已用 n-gram 兜底检索）")

    L.append("\n■ 同义扩展检索词")
    L.append("   " + ", ".join(b["expanded_terms"][:24]) + (" …" if len(b["expanded_terms"]) > 24 else ""))

    L.append(f"\n■ 建议叙述骨架（{b['qtype']}）")
    L.append("   " + QTYPE_SECTIONS[b["qtype"]])
    L.append("   ※ 按此骨架写成【一篇】统一叙述；书目只进脚注，禁止「某书说…」并列三段。")

    L.append("\n■ 跨书证据（按【叙述逻辑】分节，非按书）")
    for asp in ASPECT_ORDER:
        if asp not in b["buckets"]:
            continue
        L.append(f"\n  ▸ {asp}")
        for s, r in b["buckets"][asp]:
            pg = (r.get("pages") or [0])[0] + 1
            ttl = (r.get("title") or "")[:26]
            L.append(f"     [{r['code']} {r['chapter'][:14]} p{pg}] {ttl}")
            sn = best_sentence(r.get("text") or "", b["expanded_terms"]) or (r.get("text") or "")[:110]
            L.append(f"        「{sn[:140]}」")

    if b["defs"]:
        L.append("\n■ 各书定义对照（差异候选，供单列一节）")
        for code, (ch, pg, sn) in sorted(b["defs"].items()):
            L.append(f"   [{code} {ch[:16]} p{pg}] {sn[:150]}")

    if b["figs"]:
        L.append("\n■ 原图候选（可直接引用）")
        for code, pg, a in b["figs"][:10]:
            L.append(f"   [{code} p{pg}] {a}")

    L.append("\n■ 教材未覆盖 → 建议联网检索（标 〔补充〕）")
    for w in b["web_queries"]:
        L.append(f"   · {w}")
    if b["rare_terms"]:
        L.append(f"   低频词（可能教材未展开）：{', '.join(b['rare_terms'])}")

    L.append("\n■ 交付前自检")
    for c in ["正文无按书分列的三段式", "骨架各节齐全未跳节", "关键结论有出处（书·章·页）",
              "前置概念已交代", "差异/陷阱单独成节", "外部知识已标〔补充〕", "结尾有速记卡"]:
        L.append(f"   [ ] {c}")
    return "\n".join(L)


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="知识库默认入口：任意问题 → 融合简报")
    ap.add_argument("question", nargs="+", help="用自然语言提问")
    ap.add_argument("--depth", default="本科高年级/研究生入门", help="受众深度")
    ap.add_argument("--top", type=int, default=24, help="每节取多少证据块")
    ap.add_argument("--book", help="限定某本书（默认四书通搜）")
    ap.add_argument("--json", action="store_true", help="输出结构化 JSON")
    args = ap.parse_args()

    q = " ".join(args.question)
    rows = load_chunks()
    terms = load_terms()
    if not terms:
        print("缺少 index/terms.json，请先运行 python build_index.py")
        return
    brief = build_brief(q, rows, terms, args.depth, args.top, args.book)
    if args.json:
        slim = dict(brief)
        slim["buckets"] = {a: [{"score": s, **{k: r.get(k) for k in
                            ("code", "book", "chapter", "title", "pages", "assets")}}
                           for s, r in v] for a, v in brief["buckets"].items()}
        print(json.dumps(slim, ensure_ascii=False, indent=1))
    else:
        print(render(brief))


if __name__ == "__main__":
    main()
