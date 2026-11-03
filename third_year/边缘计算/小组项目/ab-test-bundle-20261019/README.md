# A→B→C 联调测试包（2026-10-19）

A 用真实摄像头录的 15 段场景的检测结果，加上回放脚本和 A 跑出的参考结果。**不含任何图片**，不需要 A 的模型、显卡或摄像头；只要 Python 3.11 以上和 B 的代码。

```text
jsonl/          A→B v1.0 检测结果，每行一帧（15 个文件）
scenarios.json  每个场景用哪些文件、按什么顺序、预期结果
replay.py       回放脚本（只用标准库）
expected/       A 用仓库里的 B 代码快照跑出的参考结果
```

## B：一条命令跑全部场景

```powershell
python replay.py --b-root "<你的代码目录，就是包含 object_manager 的那一层>" --compare
```

脚本会对每个场景：新建一个 SQLite → 把 JSONL 逐帧送进 `BService.ingest_frame()` → 按 `scenarios.json` 检查结果 → 和 `expected/` 对比。结果写到 `results/`。

- 帧数阈值按 2.5 FPS 换算：`temporary_missing_frames=1`、`occlusion_check_from_missing_frames=2`、`lost_after_missing_frames=5`、`cover_removed_grace_frames=1`。其他参数用你的默认值。
- 每个 JSONL 文件的 `frame_id` 都从 1 开始。同一场景有多个文件时（`04` 接 `05`），脚本会把帧号接着往下编。
- 如果你改了代码，"不同"不一定是坏事：看 `results/summary.json` 和 `expected/summary.json` 哪里变了，判断是不是你想要的改进。

A 的参考结果：12 个验收场景全部通过，另有 2 个信息项。

| 场景 | 钥匙状态变化 |
|---|---|
| 04+05 书盖住再移开 | VISIBLE → 11.1 s OCCLUDED（遮挡物 book_01）→ 05 中恢复 VISIBLE |
| 06 直接拿走 | VISIBLE → 11.1 s LOST |
| h2_06 抬高机位书盖钥匙 | VISIBLE → 4.8 s OCCLUDED → 19.8 s VISIBLE |
| 01、02、03、07、h2_01–04、h2_07 | 始终 VISIBLE，钥匙只有 key_01 |
| h2_05、h2_08（信息项） | 钥匙被手拿起、放到远处后新建了 ID（h2_05 到 key_05，h2_08 到 key_02） |

## C：不用装任何东西就能开始测

`expected/` 里每个场景有两个文件：

- `<场景>.b_to_c.json`：场景结束时 `find_object({"class_name": "key"})` 和 `list_objects({"include_non_visible": true})` 的返回值，就是你会收到的格式（B→C v1.0）；
- `<场景>.timeline.jsonl`：**每一帧之后** `list_objects` 的完整返回，带相对时间 `t`。可以用它模拟"用户在第 t 秒问钥匙在哪"，覆盖 VISIBLE、OCCLUDED（含 `occluded_by`）、LOST，以及 `position` 为空的情况。

推荐用来测试回答的时刻：

| 文件 | 时刻 | 应该怎么回答 |
|---|---|---|
| `04_05_book_cover_then_remove.timeline.jsonl` | t≈15 s | 钥匙被书挡住了（最后在中间区域） |
| `06_key_removed.timeline.jsonl` | t≈20 s | 钥匙不见了，最后在中间区域 |
| `h2_06_book_cover.timeline.jsonl` | t≈10 s、t≈25 s | 被书挡住；已经露出来，在右侧中间 |
| `01_static.timeline.jsonl` | 任意 | 钥匙在下方中间，当前可见 |

真实运行时请通过 B 的查询接口读取，不要直接读 SQLite 的表结构。

## 数据说明

- 摄像头：Nano 33 BLE Sense + OV7675，约 2.5 FPS；`image` 为 320×240，像素宽:高 = 2:1（九宫格按归一化坐标算，不受影响）；
- `timestamp` 为采集时刻（Unix 秒）；
- 检测模型：A 自训练的 YOLO11s（r2）；置信度阈值 0.5，钥匙 0.65；
- 原机位（`01`–`07`）画面约 68 × 25 cm；抬高机位（`h2_*`）约 93 × 35 cm，换了桌面和部分物品；
- 已知问题：`02` 画面左边缘的白色桌面被检测成书（`book_02`），是 A 的误检，A 会加有效区域过滤。

## 想请 B 看的两点

1. 只出现一帧的误检会被建成正式物品，消失后可能被判 OCCLUDED（之前的幽灵钥匙，A 已用阈值挡住）。建议新物品连续检出 ≥2 帧再建档，并把"至少可见 2 次"作为判 OCCLUDED 的硬性前提；
2. 钥匙被拿起、放到远处后会新建 ID。是否要把一段时间内重新出现的同类物品认回原 ID，由你决定。
