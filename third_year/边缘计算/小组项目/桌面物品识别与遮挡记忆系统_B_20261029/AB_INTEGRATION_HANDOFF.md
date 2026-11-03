# A-B 联调交接说明

## 1. 文档目的

本文档用于成员 A（目标检测）与成员 B（Object ID、状态管理、遮挡记忆和 SQLite 持久化）进行接口交接和联调。

当前建议的第一版连接方式是：A 与 B 在同一个 Python 进程中，由 A 将每帧检测结果组织成 Python `dict`，再调用 B 的 `BService.ingest_frame()`。

数据流如下：

```text
A 获取图像并完成目标检测
        ↓ A→B 单帧 JSON 结构（Python dict）
BService.ingest_frame(frame_payload)
        ↓
ObjectManager / ObjectMemory
        ↓ 每帧原子提交
SQLite：data/object_memory.db
        ↓ 只读查询
C 的 MCP Server
```

需要明确：SQLite 是 B 向 C 提供实时对象状态的持久化接口，不是 A 向 B 传输检测结果的接口。A 不应直接写 SQLite。

## 2. 双方职责

### 2.1 成员 A 的职责

A 负责：

- 获取摄像头图像；
- 对每帧图像进行目标检测；
- 输出类别、置信度和边界框；
- 将检测结果转换为本文档规定的 A→B 数据结构；
- 即使当前帧没有检测到任何物体，也必须向 B 发送空检测帧；
- 在联调阶段保存未经 B 修改的原始输出 JSONL，供离线复现。

A 不负责：

- 分配 `key_01`、`book_01` 等 Object ID；
- 判断 VISIBLE、TEMPORARILY_MISSING、OCCLUDED 或 LOST；
- 判断遮挡物；
- 直接修改 B 的 SQLite 数据库。

A 不需要自行完成“两帧确认”。A 逐帧发送检测结果，B 将首次出现的实例放入待确认轨迹，连续两帧匹配后才分配正式 Object ID。只出现一帧的候选不会进入 ObjectMemory 或 SQLite `objects` 表。

### 2.2 成员 B 的职责

B 负责：

- 校验 A 的单帧输入；
- 为检测对象分配并维护稳定 Object ID；
- 维护每个对象的 `ObjectState`；
- 判断对象可见、短暂丢失、被遮挡或丢失；
- 记录最后位置、最后 bbox 和遮挡关系；
- 每帧将完整状态原子写入 SQLite；
- 向 C 提供只读查询所需的数据结构；
- 保存关联、状态转换和遮挡证据等调试日志。

## 3. A→B 冻结接口

正式 JSON Schema 文件为：

```text
a_to_b_interface.json
```

单帧示例：

```json
{
  "schema_version": "1.0",
  "frame_id": 1024,
  "timestamp": 1760000000.2,
  "image": {
    "width": 1280,
    "height": 720
  },
  "detections": [
    {
      "class_name": "key",
      "confidence": 0.89,
      "bbox": [900, 280, 980, 340]
    },
    {
      "class_name": "book",
      "confidence": 0.94,
      "bbox": [420, 210, 700, 520]
    }
  ]
}
```

没有检测到物体时：

```json
{
  "schema_version": "1.0",
  "frame_id": 1025,
  "timestamp": 1760000000.4,
  "image": {
    "width": 1280,
    "height": 720
  },
  "detections": []
}
```

### 3.1 字段约束

| 字段 | 约束 |
|---|---|
| `schema_version` | 固定为字符串 `"1.0"` |
| `frame_id` | 非负整数，必须严格递增，可以不连续 |
| `timestamp` | 非负 Unix 秒时间戳，不能倒退 |
| `image.width` | 当前检测图像的实际像素宽度 |
| `image.height` | 当前检测图像的实际像素高度 |
| `detections` | 数组；无检测结果时必须传 `[]` |
| `class_name` | 小写英文规范名，多单词使用下划线 |
| `confidence` | 0～1 的数值 |
| `bbox` | `[x1, y1, x2, y2]` 像素坐标 |

bbox 还必须满足：

- 原点位于图像左上角；
- `x1 < x2`；
- `y1 < y2`；
- `0 <= x1 < x2 <= image.width`；
- `0 <= y1 < y2 <= image.height`；
- 不得传递 0～1 归一化坐标，除非 A 在发送前已经转换成像素坐标。

## 4. 联调前 A 必须确认的信息

A 需要向 B 明确以下内容：

1. 实际送入检测器的图像宽度和高度；
2. 检测结果的有效输出频率，而不是摄像头标称 FPS；
3. `timestamp` 表示图像采集时间还是推理完成时间；
4. bbox 是否对应 `image.width` 和 `image.height` 所描述的同一幅图；
5. A 是否已经做置信度过滤，以及过滤阈值；
6. 完整英文类别表；
7. 没有检测结果时，是否仍会输出 `detections: []`；
8. A 原始检测库输出的 bbox 格式，例如 xyxy、xywh 或归一化 xywh；
9. 是否存在跳帧、多线程推理或结果乱序。

其中第 7 项不能省略。B 通过连续空检测帧累计 `missing_frames`；如果 A 在未检测到物体时完全不调用 B，B 无法判断短暂漏检、遮挡和 LOST。

## 5. 第一阶段：保存 A 的真实输出

实时接入前，A 先将每帧结果按照 A→B v1.0 格式保存为 JSONL，每行一帧。

建议准备：

```text
real_data/
├── 01_static_30s.jsonl
├── 02_move_key_left_to_right.jsonl
├── 03_short_hand_block.jsonl
├── 04_book_covers_key.jsonl
├── 05_book_removed_key_reappears.jsonl
├── 06_key_removed_without_cover.jsonl
└── 07_book_passes_near_key.jsonl
```

每段数据应从操作开始前录制，持续到操作结束且场景重新稳定。不能只保存少数关键帧，因为 B 的判断依赖连续帧和时间顺序。

JSONL 示例：

```json
{"schema_version":"1.0","frame_id":1,"timestamp":1760000000.0,"image":{"width":1280,"height":720},"detections":[{"class_name":"key","confidence":0.91,"bbox":[900,280,980,340]}]}
{"schema_version":"1.0","frame_id":2,"timestamp":1760000000.2,"image":{"width":1280,"height":720},"detections":[]}
```

## 6. 第二阶段：离线回放

在项目根目录运行：

```powershell
python -m demo.run_b_demo real_data\04_book_covers_key.jsonl `
  --log logs\real_book_covers_key.jsonl `
  --database data\ab_integration.db
```

查询数据库中的钥匙状态：

```powershell
python -m demo.query_sqlite data\ab_integration.db find key
```

查询全部对象，包括非可见对象：

```powershell
python -m demo.query_sqlite data\ab_integration.db list --include-non-visible
```

`data/demo_object_memory.db` 是已有演示数据，不应作为正式联调数据库。联调数据库建议使用 `data/ab_integration.db`，正式运行再使用 `data/object_memory.db`。

## 7. 第三阶段：实时函数接入

离线数据通过后，再由 A 在检测循环中调用 B。

```python
import time

from object_manager import BService, ObjectManagerConfig


service = BService(
    ObjectManagerConfig(),
    database_path="data/object_memory.db",
)

try:
    frame_id = 0

    for image, detections_from_a in detector_results:
        frame_id += 1

        frame_payload = {
            "schema_version": "1.0",
            "frame_id": frame_id,
            "timestamp": time.time(),
            "image": {
                "width": image.width,
                "height": image.height,
            },
            "detections": [
                {
                    "class_name": item.class_name,
                    "confidence": float(item.confidence),
                    "bbox": [
                        float(item.x1),
                        float(item.y1),
                        float(item.x2),
                        float(item.y2),
                    ],
                }
                for item in detections_from_a
            ],
        }

        object_states = service.ingest_frame(frame_payload)

finally:
    service.close()
```

上述变量名只是接口示例。`image.width`、`item.x1` 等字段必须根据 A 的实际检测代码转换。

实时接入要求：

- `BService` 在循环外只创建一次；
- 不能每帧重新创建 `BService`；
- 每一帧都调用一次 `ingest_frame()`；
- A 的检测结果为空时，仍然传入空 `detections`；
- 同一时刻只运行一个 B 写入进程；
- A 不直接更新数据库；
- 实时运行时继续保存原始 A→B JSONL，便于故障复现。

因为 B 的新对象确认依赖连续帧，A 如果在无检测时不发送帧，会使“连续两帧”的含义失真。

如果 A 和 B 无法运行在同一 Python 进程中，需要另行增加 HTTP、Socket 或消息队列适配层。当前 `BService` 提供的是 Python 函数入口，本项目尚未把它实现成 HTTP 服务。

## 8. SQLite 实时检查

A+B 实时程序运行时，可以在另一个终端查询：

```powershell
python -m demo.query_sqlite data\object_memory.db find key
```

持续观察全部对象：

```powershell
while ($true) {
    Clear-Host
    python -m demo.query_sqlite data\object_memory.db list --include-non-visible
    Start-Sleep -Milliseconds 500
}
```

SQLite 使用 WAL 模式。运行过程中可能出现：

```text
object_memory.db
object_memory.db-wal
object_memory.db-shm
```

这些文件属于正常现象。程序运行时不要单独删除或复制 `-wal`、`-shm` 文件。

## 9. 有效 FPS 与状态阈值

有效检测 FPS 按以下公式计算：

```text
effective_fps = (总帧数 - 1) / (最后时间戳 - 第一时间戳)
```

当前默认参数主要基于约 5 FPS 的假数据。真实联调时可先按时间目标换算：

```text
temporary_missing_frames ≈ effective_fps × 0.4 秒
occlusion_check_from_missing_frames ≈ effective_fps × 0.6 秒
lost_after_missing_frames ≈ effective_fps × 2.0 秒
cover_removed_grace_frames ≈ effective_fps × 0.4 秒
```

结果至少为 1，并四舍五入为整数。

当前程序不会自动读取 `config/object_manager.yaml`。修改 YAML 本身不代表配置已经生效，联调参数需要传给 `ObjectManagerConfig`：

```python
config = ObjectManagerConfig(
    temporary_missing_frames=4,
    occlusion_check_from_missing_frames=6,
    lost_after_missing_frames=20,
    cover_removed_grace_frames=4,
)

service = BService(
    config,
    database_path="data/object_memory.db",
)
```

以上数值只适用于约 10 FPS 的示例，不应未经测量直接采用。

## 10. 联调场景及验收标准

### 10.1 静止物品

操作：钥匙、书、手机等保持静止 30 秒。

验收：

- 每个物品只产生一个 Object ID；
- bbox 抖动不会生成新 ID；
- 不发生无原因的 OCCLUDED 或 LOST。

### 10.2 移动钥匙

操作：钥匙从左侧缓慢移动到中间，再移动到右侧。

验收：

- 全程保持同一 Object ID，例如 `key_01`；
- position 与实际区域变化一致；
- 不产生无原因的 `key_02`。

### 10.3 手短暂遮挡

操作：分别遮挡约 0.5 秒、1 秒和 2 秒，然后移开手。

验收：

- 短暂漏检不立即进入 LOST；
- 钥匙重新出现后仍使用原 Object ID；
- 如果 A 不检测 `hand` 类别，B 不应凭空生成手作为 `occluded_by`。

### 10.4 书覆盖钥匙

操作：钥匙和书稳定可见后，将书移动到钥匙位置并完全覆盖。

验收：

- 钥匙从 VISIBLE 转为 OCCLUDED；
- `position` 为 `null`；
- `last_position` 保留；
- `occluded_by.object_id` 指向对应的书；
- SQLite 查询能够看到上述状态。

### 10.5 移开书

操作：从遮挡状态移开书，使钥匙重新出现。

验收：

- 钥匙从 OCCLUDED 恢复为 VISIBLE；
- 仍使用原 Object ID；
- `occluded_by` 被清空；
- `position` 恢复为当前区域。

### 10.6 直接拿走钥匙

操作：不使用其他物体覆盖，直接将钥匙移出画面。

验收：

- 不应进入 OCCLUDED；
- 超过超时阈值后进入 LOST；
- `occluded_by` 为 `null`；
- `last_position` 保留。

### 10.7 书经过钥匙附近但不覆盖

操作：让书从钥匙附近经过，但不覆盖钥匙最后中心位置。

验收：

- 不误判为 OCCLUDED；
- 短暂漏检后继续使用原 Object ID。

## 11. 问题定位与责任边界

| 现象 | 优先检查位置 |
|---|---|
| B 报缺少字段或存在未知字段 | A 的 payload 组装代码 |
| bbox 越界、位置区域错误 | A 的 bbox 格式和坐标转换 |
| 没有检测后状态长期不变化 | A 是否继续发送空检测帧 |
| 帧顺序校验失败 | A 的多线程结果是否乱序，frame_id/timestamp 是否倒退 |
| 同一物品频繁产生新 ID | A 的检测框抖动、漏检情况和 B 的关联阈值 |
| 书覆盖后钥匙仍为 VISIBLE | A 是否仍持续误检出钥匙 |
| 书覆盖后钥匙变成 LOST | B 的遮挡证据或 missing frame 阈值 |
| 书靠近但未覆盖时误报 OCCLUDED | B 的覆盖率、运动量或证据阈值 |
| SQLite 没有生成或没有变化 | 是否设置 `database_path`，是否持续调用 `ingest_frame()` |
| 查询结果一直是旧数据 | B 和查询程序是否使用了不同数据库路径 |
| 程序重启后拒绝新帧 | A 的 frame_id/timestamp 是否小于数据库中保存的最后值 |

判断问题归属时应保留原始输入和 B 日志，不能仅根据最终状态判断 A 或 B 的责任。

## 12. 每次联调需要保存的信息

| 项目 | 内容 |
|---|---|
| 日期和场景 | 例如“书覆盖钥匙” |
| A 的代码版本 | Git commit 或压缩包版本 |
| B 的代码版本 | Git commit 或压缩包版本 |
| 图像尺寸 | 例如 1280×720 |
| 有效检测 FPS | 根据时间戳计算 |
| 类别表 | A 实际使用的英文类名 |
| 配置参数 | 本次 B 的全部阈值 |
| 总帧数 | 实际输入帧数 |
| ID Switch 次数 | Object ID 错误变化次数 |
| 预期状态 | VISIBLE/OCCLUDED/LOST |
| 实际状态 | B 的输出状态 |
| 状态延迟 | 事件发生到状态变化的时间 |
| 原始数据 | A 输出的 JSONL 路径 |
| B 日志 | 对应调试日志路径 |
| 数据库 | 本次 SQLite 文件路径 |
| 结论 | 通过或失败及原因 |

## 13. 联调完成标准

满足以下条件后，A+B 联调才算完成：

1. A 的真实输出连续通过 A→B 接口校验；
2. A 在空检测帧仍然调用 B；
3. 静止场景没有无原因的 ID Switch；
4. 钥匙跨区域移动时保持同一 Object ID；
5. 短暂漏检不会立即进入 LOST；
6. 书覆盖钥匙后能够进入 OCCLUDED，并记录正确遮挡物；
7. 移开书后能够恢复 VISIBLE；
8. 直接拿走钥匙最终进入 LOST，不误报 OCCLUDED；
9. 书从附近经过不会误报遮挡；
10. SQLite 在每帧处理后能够被另一个进程读取到最新完整状态；
11. 每个失败场景都有原始 A 输出和 B 调试日志，可以离线复现；
12. 调整参数后，B 的全部自动化测试仍然通过。

## 14. 相关文件

- `a_to_b_interface.json`：A→B 冻结 JSON Schema；
- `README_A_TO_B.md`：A→B 字段说明；
- `object_manager/service.py`：B 的公共服务入口；
- `STEP16_AB_INTEGRATION.md`：原始联调测试清单；
- `README_SQLITE_PERSISTENCE.md`：SQLite 持久化和 C 端读取说明；
- `demo/run_b_demo.py`：离线回放入口；
- `demo/query_sqlite.py`：SQLite 命令行查询入口。
