# 微电子与半导体物理 · 融合知识库

四本教材、5140 个知识块，统一到同一检索层与主题体系。

> 融合方法见 [README_FUSION.md](README_FUSION.md)｜主题对照见 [TOPICS.md](TOPICS.md)

## 一、按主题（跨书对照）

| 主题 | 命中章数 | 覆盖教材 |
| --- | --- | --- |
| T01 数理方法 | 4 | 微电子物理基础导论 |
| T02 量子力学 | 12 | 半导体物理与器件、微电子物理基础导论、现代信息电子学物理、现代量子力学（第2版）、电子工程物理基础 |
| T03 热统物理 | 5 | 微电子物理基础导论 |
| T04 晶体结构 | 4 | 半导体物理与器件、现代信息电子学物理、电子工程物理基础 |
| T05 能带理论 | 3 | 半导体物理与器件、现代信息电子学物理、电子工程物理基础 |
| T06 载流子输运 | 3 | 半导体物理与器件 |
| T07 pn结与结型 | 4 | 半导体物理与器件、现代信息电子学物理 |
| T08 场效应与双极 | 8 | Device Electronics for Integrated Circuits、Nanotechnology for Electronic Materials and Devices、半导体物理与器件 |
| T09 光电子学 | 2 | 半导体物理与器件、现代信息电子学物理 |
| T10 前沿专题 | 5 | 半导体物理与器件、现代信息电子学物理 |
| T11 高等量子力学 | 4 | 现代量子力学（第2版） |
| T12 工艺与集成 | 2 | 半导体物理与器件 |
| T13 器件模型与电路 | 53 | Device Electronics for Integrated Circuits、Microelectronic Devices and Circuits、Nanotechnology for Electronic Materials and Devices、半导体物理与器件、现代信息电子学物理、现代量子力学（第2版）、电子工程物理基础 |
| T14 纳米材料与器件 | 32 | Device Electronics for Integrated Circuits、Nanotechnology for Electronic Materials and Devices、半导体物理与器件、现代信息电子学物理、现代量子力学（第2版）、电子工程物理基础 |

详见 [TOPICS.md](TOPICS.md)。

## 二、按教材

| 教材 | 章 | 节 | 块 | 页数 | 公式 | 图表 | 知识库 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 微电子物理基础导论 | 13 | 33 | 290 | 2–248 | 1073 | 195 | [`WDPHYS/`](../微电子物理基础导论_kb/WDPHYS/INDEX.md) |
| 半导体物理与器件 | 15 | 44 | 617 | 2–562 | 1962 | 683 | [`NEAMEN/`](../半导体物理与器件_kb/NEAMEN/INDEX.md) |
| 现代信息电子学物理 | 9 | 10 | 208 | 8–240 | 250 | 262 | [`MIEP/`](../现代信息电子学物理_kb/MIEP/INDEX.md) |
| 电子工程物理基础 | 5 | 40 | 210 | 2–210 | 555 | 185 | [`EEPHY/`](../电子工程物理基础_kb/EEPHY/INDEX.md) |
| Device Electronics for Integrated Circuits | 10 | 17 | 1336 | 2–271 | 647 | 2 | [`DEVIC/`](../器件电子学IC_kb/DEVIC/INDEX.md) |
| Microelectronic Devices and Circuits | 15 | 37 | 1251 | 2–699 | 712 | 221 | [`FONSTAD/`](../微电子器件与电路_kb/FONSTAD/INDEX.md) |
| Nanotechnology for Electronic Materials and Devices | 8 | 44 | 770 | 2–372 | 366 | 72 | [`NANO/`](../纳米电子材料与器件_kb/NANO/INDEX.md) |
| 现代量子力学（第2版） | 8 | 29 | 458 | 2–411 | 2157 | 409 | [`SAKURAI/`](../现代量子力学樱井纯_kb/SAKURAI/INDEX.md) |

## 三、怎么用

- **跨书检索**：`python retrieve.py 载流子 扩散`（可加 `--book NEAMEN`、`--topic T06`、`--chapter 第5章`）
- **统一数据**：`chunks_all.jsonl`（字段 `book/code/chapter/chapter_no/topics/sid/cid/pages/text`）
- **主题地图**：`topics.json`（结构化）/ `TOPICS.md`（可读，带原文链接）
- **单书原文**：`<教材目录>/<CODE>/INDEX.md`

每个知识块记录带 `book`（书名）、`code`（代号）、`chapter`（所属章）、
`chapter_no`（章号）、`topics`（主题编号数组）、`sid`（节号）、`pages`（页码，0-based）。
