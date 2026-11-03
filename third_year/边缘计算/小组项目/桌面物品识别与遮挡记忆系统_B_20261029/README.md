# 桌面物品识别与遮挡记忆系统——成员 B 模块说明

## 1. 项目范围

本目录当前主要包含成员 B 负责的实现，以及 A→B、B→C 的接口契约和联调资料。

成员分工如下：

- A：摄像头图像获取与目标检测，输出每帧检测结果；
- B：Object ID、对象状态、位置记忆、目标关联、遮挡判断和 SQLite 持久化；
- C：MCP Server、类别中英文映射和面向用户的自然语言回答。

当前实际完成边界：

| 部分 | 当前状态 |
|---|---|
| B 核心数据结构 | 已实现 |
| A→B 输入校验 | 已实现 |
| Object ID 分配与目标关联 | 已实现 |
| 新对象连续 2 帧确认 | 已实现 |
| Object Memory | 已实现 |
| VISIBLE/OCCLUDED/LOST 状态管理 | 已实现 |
| 遮挡判断和解除遮挡 | 已实现 |
| 多层嵌套遮挡链 | 已实现 |
| SQLite 持久化及重启恢复 | 已实现 |
| B→C 查询逻辑和只读数据库读取器 | 已实现 |
| 假数据回放、调试日志和自动化测试 | 已实现 |
| A 的真实检测模型和摄像头程序 | 不在本目录，尚待 A 接入 |
| A+B 真实数据联调 | 尚未完成 |
| C 的实际 MCP Server | 不在本目录，尚待 C 包装查询接口 |
| 语音、ASR、TTS 和自然语言生成 | 不属于 B，本目录未实现 |

不能仅凭演示数据通过就认为整个系统已经联调完成。当前测试确认的是 B 在已有接口和测试场景下的行为，不代表 A 的真实检测质量或 C 的实际 MCP 服务已经验证。

## 2. 系统数据流

建议的第一版完整数据流为：

```text
摄像头
  ↓
A：目标检测
  ↓ 每帧 Python dict，结构符合 a_to_b_interface.json
BService.ingest_frame(frame_payload)
  ↓
输入校验 → 目标关联 → Object Memory → 状态机 → 遮挡判断
  ↓ 每帧事务提交
SQLite：data/object_memory.db
  ↓ 独立只读连接
C：MCP Server
  ↓
find_object / list_objects
  ↓
自然语言回答
```

第一版推荐 A 和 B 在同一个 Python 进程内通过函数调用连接。SQLite 是 B→C 的实时状态存储，不是 A→B 的传输通道。A 不应直接写数据库，C 也不应修改数据库。

## 3. 目录结构

以下文件树忽略运行时生成的 `__pycache__` 等缓存目录：

```text
桌面物品识别与遮挡记忆系统/
├── README.md
├── 桌面物品识别与遮挡记忆系统 README.md
├── a_to_b_interface.json
├── b_to_c_interface.json
├── README_A_TO_B.md
├── README_B_TO_C.md
├── AB_INTEGRATION_HANDOFF.md
├── STEP16_AB_INTEGRATION.md
├── B_IMPLEMENTATION_STATUS.md
├── README_B_DEMO.md
├── README_SQLITE_PERSISTENCE.md
├── config/
│   └── object_manager.yaml
├── object_manager/
│   ├── __init__.py
│   ├── models.py
│   ├── validation.py
│   ├── association.py
│   ├── state_machine.py
│   ├── manager.py
│   ├── diagnostics.py
│   └── service.py
├── memory/
│   ├── __init__.py
│   ├── memory.py
│   └── database.py
├── occlusion/
│   ├── __init__.py
│   ├── geometry.py
│   └── detector.py
├── demo/
│   ├── __init__.py
│   ├── replay_fake_detection.py
│   ├── run_object_manager.py
│   ├── run_b_demo.py
│   └── query_sqlite.py
├── data/
│   ├── demo_object_memory.db
│   ├── demo_object_memory.db-wal
│   └── demo_object_memory.db-shm
├── logs/
│   ├── sqlite_persistence_demo.jsonl
│   └── step15_key_covered_debug.jsonl
└── tests/
    ├── __init__.py
    ├── test_models.py
    ├── test_validation.py
    ├── test_geometry.py
    ├── test_association.py
    ├── test_memory.py
    ├── test_manager.py
    ├── test_occlusion.py
    ├── test_service.py
    ├── test_database.py
    ├── test_demo.py
    ├── test_fixtures.py
    ├── test_scenarios.py
    └── fixtures/
        ├── README.md
        ├── static_visible.jsonl
        ├── moving_key.jsonl
        ├── temporary_miss.jsonl
        ├── key_covered_by_book.jsonl
        ├── key_reappears.jsonl
        ├── key_removed.jsonl
        ├── cover_removed_target_absent.jsonl
        ├── nested_occlusion.jsonl
        └── book_passes_near_key.jsonl
```

## 4. 根目录文件用途

### `README.md`

本文件。用于统一说明项目当前完成状态、架构、运行方式、交接接口和各文件用途。

### `桌面物品识别与遮挡记忆系统 README.md`

项目最初的需求、方案和成员分工说明。它是背景资料，不代表当前代码已经完成其中所有功能。

### `a_to_b_interface.json`

A→B v1.0 冻结接口的 JSON Schema。定义单帧检测结果：

```text
schema_version
frame_id
timestamp
image.width
image.height
detections[]
  ├── class_name
  ├── confidence
  └── bbox
```

无检测结果时必须传递 `detections: []`。A 不向 B 提供 Object ID、位置区域、遮挡状态或历史信息。

### `b_to_c_interface.json`

B→C v1.0 冻结接口的 JSON Schema。定义 `find_object`、`list_objects` 请求和响应，以及 C 可以使用的公共 ObjectState 字段。

查不到历史对象时：

```json
{"object": null}
```

列表没有结果时：

```json
{"objects": []}
```

### `README_A_TO_B.md`

A→B 接口的详细字段解释、正确与错误示例、坐标要求及联调检查清单。

### `README_B_TO_C.md`

B→C 接口的详细说明，包括状态语义、查询规则、C 的措辞要求和 SQLite 只读查询方式。

### `AB_INTEGRATION_HANDOFF.md`

可直接交给 A 的 A+B 联调交接文档。包含双方职责、接口模板、真实数据录制、实时接入代码、测试场景和问题定位表。

### `STEP16_AB_INTEGRATION.md`

A+B 真实数据联调执行清单，重点描述有效 FPS 测量、7 个真实场景、验收标准和参数调整原则。

### `B_IMPLEMENTATION_STATUS.md`

B 从接口冻结到 SQLite 持久化的阶段性完成记录。

### `README_B_DEMO.md`

B 独立演示程序的运行方式，以及调试日志字段说明。

### `README_SQLITE_PERSISTENCE.md`

SQLite 数据库结构、B 写入方式、C 读取方式、WAL 文件、重启恢复和限制说明。

## 5. `object_manager`：对象管理核心

### `object_manager/models.py`

定义 B 的核心类型：

- `BoundingBox`：像素坐标框及中心、面积、边界校验；
- `FrameImage`：图像宽高；
- `Detection`：A 提供的单个检测；
- `FrameResult`：A 提供的一帧完整检测结果；
- `OccluderRef`：遮挡物的 Object ID 和类别；
- `TrackObservation`：单个对象的一条有限历史记录；
- `ObjectState`：B 内部维护的完整对象状态；
- `ObjectStatus`：VISIBLE、OCCLUDED、LOST；
- `PositionRegion`：九宫格位置枚举；
- `StateReason`：状态变化原因枚举。

B 内部 `ObjectState` 结构为：

```python
ObjectState(
    object_id="key_01",
    class_name="key",
    state=ObjectStatus.OCCLUDED,
    position=None,
    last_position=PositionRegion.CENTER_RIGHT,
    last_seen=1300.4,
    occluded_by=OccluderRef(
        object_id="book_01",
        class_name="book",
    ),
    confidence=1.0,
    state_reason=StateReason.COVER_MOVED_OVER_LAST_POSITION,
    bbox=None,
    last_bbox=BoundingBox(
        x1=902,
        y1=300,
        x2=982,
        y2=350,
    ),
    missing_frames=3,
    visible_frames=0,
    occlusion_break_frames=0,
)
```

`history` 也是 `ObjectState` 的内部字段，但在对象打印表示中被隐藏，默认最多保留 20 条观测。

### `object_manager/validation.py`

负责 A→B 输入校验：

- 必填字段与未知字段；
- `schema_version`；
- 图像尺寸；
- 类别名格式；
- confidence 范围；
- bbox 顺序和图像边界；
- `frame_id` 严格递增；
- `timestamp` 不倒退。

### `object_manager/association.py`

负责将当前帧 Detection 与已有 ObjectState 关联：

- 只在相同 `class_name` 之间匹配；
- 使用归一化中心距离；
- 大框移动时允许使用 IoU 补充关联；
- 通过确定性贪心匹配保证每个检测和对象每帧最多匹配一次；
- 未匹配检测交给 ObjectMemory 分配新 ID。

当前是桌面少量物体场景的 MVP 关联算法，不包含复杂同类目标交叉运动 Re-ID。

### `object_manager/state_machine.py`

处理检测成功和检测缺失时的基础状态更新：

- 新对象或重新检测到对象进入 VISIBLE；
- 更新 bbox、position、last_position、last_seen 和置信度；
- 连续未匹配时增加 `missing_frames`；
- 短暂漏检不立即判为 LOST；
- 超过超时且无有效遮挡证据时进入 LOST；
- 遮挡后重新出现时恢复 VISIBLE 并复用原 ID。

### `object_manager/manager.py`

`ObjectManager` 是 B 的算法编排器，按顺序执行：

1. 帧顺序检查；
2. 低置信度过滤；
3. Detection 与历史正式对象关联；
4. 未匹配 Detection 进入待确认轨迹，连续匹配满 2 帧后才创建正式对象；
5. 更新未匹配对象；
6. 计算遮挡证据；
7. 生成状态转换和调试报告。

`ObjectManagerConfig` 保存实际运行参数。默认值适用于已有假数据，不是 A 真实数据的已确认参数。

默认 `new_object_confirmation_frames=2`。首帧 Detection 只保存在独立的待确认轨迹中，不分配正式 Object ID、不进入 ObjectMemory、不会被查询，也不会写入 SQLite `objects` 表。下一帧没有匹配到它时，该待确认轨迹直接丢弃。

### `object_manager/diagnostics.py`

定义每帧调试信息：

- Detection 与 Object ID 的关联；
- 归一化距离和 IoU；
- 新建 Object ID；
- 未匹配对象；
- 状态转换；
- 遮挡证据；
- 当前公共输出状态。

### `object_manager/service.py`

`BService` 是 A 和 C 应依赖的 B 公共入口：

- `ingest_frame(payload)`：A 每帧调用；
- `find_object({"class_name": "key"})`：进程内查询；
- `list_objects({"include_non_visible": true})`：进程内查询；
- `get_state(object_id)`：内部诊断；
- `get_last_debug_report()`：读取最近一帧调试信息；
- `database_path`：取得启用的数据库路径；
- `close()`：关闭 SQLite 连接。

传入 `database_path` 时，每帧状态更新完成后会提交 SQLite 快照；不传时只维护内存状态。

### `object_manager/__init__.py`

对外导出模型和服务类型。`ObjectManager`、`BService` 等使用延迟导入，避免独立 SQLite 读取器产生循环导入。

## 6. `memory`：内存状态与持久化

### `memory/memory.py`

`ObjectMemory` 是运行期间的内存状态仓库，核心容器是：

```python
dict[str, ObjectState]
```

它负责：

- 按类别分配递增 ID，例如 `key_01`、`key_02`；
- 新增和按 ID 获取对象；
- 按类别检索对象；
- 为 `find_object` 选择该类别的主要对象；
- 列出当前可见对象或全部历史对象；
- 在数据库恢复后继续正确递增 ID。

它不是文件夹形式的数据库。程序未启用 SQLite 时，进程退出后内存状态会消失。

待确认轨迹不属于 ObjectMemory，也不会持久化。B 在第一帧候选与第二帧确认之间重启时，需要重新累计连续 2 帧。

### `memory/database.py`

提供两个类：

- `SQLiteObjectStore`：B 使用的唯一写入者；
- `SQLiteObjectReader`：供 C 或命令行工具使用的只读连接。

主要功能：

- 创建 SQLite 表和索引；
- 启用 WAL；
- 每帧在一个事务中保存完整快照；
- 保存有限观测历史；
- 保存最后 `frame_id` 和 `timestamp`；
- B 重启后恢复 ObjectState、历史、遮挡关系和 ID 计数；
- C 的已打开连接可以读取 B 后续提交的新快照。

## 7. `occlusion`：几何与遮挡推断

### `occlusion/geometry.py`

提供纯几何函数：

- bbox 交集面积；
- IoU；
- 目标被候选遮挡物覆盖的比例；
- 中心距离；
- 按图像对角线归一化的中心距离；
- 点或目标中心是否位于候选框中；
- bbox 中心到九宫格位置的映射。

### `occlusion/detector.py`

`OcclusionDetector` 通过可解释规则组合判断遮挡。主要证据包括：

- 目标此前是否稳定可见；
- 目标是否刚刚连续消失；
- 目标最后中心是否位于候选遮挡框内；
- bbox 覆盖率是否足够；
- 候选遮挡物最近是否移动；
- 候选遮挡物面积是否足够。

证据达到阈值后，目标由 VISIBLE 转为 OCCLUDED。遮挡物移开后：

- 目标重新出现：恢复 VISIBLE；
- 目标仍未出现且超过宽限帧：转为 LOST。

遮挡 `confidence` 是规则得分归一化结果，不是经过统计校准的真实概率。

“至少存在 2 条可见观测”是进入 OCCLUDED 的硬性前提，不只是证据加分项。可见历史不足时，`OcclusionDetector` 不生成遮挡证据。

嵌套遮挡采用“每个对象记录直接遮挡者”的链式表达。例如收纳盒覆盖书、书覆盖钥匙：

```text
key_01.occluded_by = book_01
book_01.occluded_by = storage_box_01
storage_box_01.state = VISIBLE
```

已被遮挡的中间对象可以使用 `last_bbox` 继续支撑下层遮挡关系。系统会检查链条中的对象是否仍有效，并拒绝缺失链路和循环引用。同一时刻多个物体都能覆盖目标时，系统会排除包含另一个合格遮挡物的外层大框，优先保留直接相邻层。

## 8. `config`：参数参考

### `config/object_manager.yaml`

记录开发阶段默认参数：

- 最低检测置信度；
- 关联中心距离阈值；
- IoU 关联阈值；
- 短暂漏检、遮挡检查和 LOST 帧数；
- 历史长度；
- 遮挡物运动、覆盖率和证据阈值；
- 遮挡解除宽限帧数。

重要限制：当前代码不会自动读取这个 YAML。实际运行时必须把参数显式传给 `ObjectManagerConfig`。只修改 YAML 不会改变程序行为。

示例：

```python
from object_manager import BService, ObjectManagerConfig

config = ObjectManagerConfig(
    minimum_confidence=0.30,
    new_object_confirmation_frames=2,
    temporary_missing_frames=2,
    occlusion_check_from_missing_frames=3,
    lost_after_missing_frames=10,
)

service = BService(
    config,
    database_path="data/object_memory.db",
)
```

## 9. `data`：SQLite 文件

### `data/demo_object_memory.db`

由假数据生成的演示数据库，只用于检查结构和查询行为。它不是实时摄像头运行产生的正式数据库，也不应作为正式系统的初始数据。

SQLite 是二进制文件，不能用文本编辑器直接阅读。可以使用：

```powershell
python -m demo.query_sqlite data\demo_object_memory.db find key
```

或：

```powershell
python -m demo.query_sqlite data\demo_object_memory.db list --include-non-visible
```

也可以使用 DB Browser for SQLite、SQLiteStudio 或带 SQLite 插件的编辑器查看。

### `data/demo_object_memory.db-wal` 和 `data/demo_object_memory.db-shm`

SQLite WAL 模式的运行文件。数据库连接打开时不要单独删除、移动或只复制其中某一个文件。

正式实时运行建议使用另一个路径：

```text
data/object_memory.db
```

## 10. SQLite 数据库结构

数据库包含三张主要表。

### `objects`

保存每个对象的当前完整内部状态：

```text
object_id
class_name
state
position
last_position
last_seen
occluded_by
confidence
state_reason
bbox
last_bbox
missing_frames
visible_frames
occlusion_break_frames
```

`occluded_by`、`bbox` 和 `last_bbox` 以 JSON 文本存储，加载后会恢复成 `OccluderRef` 和 `BoundingBox`。

### `observations`

保存每个对象当前保留的有限观测历史：

```text
object_id
sequence_index
timestamp
bbox
position
visible
confidence
```

### `metadata`

保存：

```text
last_frame_id
last_timestamp
```

用于 B 重启后继续拒绝倒退或重复的帧。

当前实现每帧完整替换对象快照和有限历史，适合桌面少量对象，不适合数万对象或多个并发写入者。

## 11. 内部 ObjectState 与 B→C 公共响应的区别

B 内部和 SQLite 保存完整 ObjectState，包括：

```text
object_id, class_name, state, position, last_position, last_seen,
occluded_by, confidence, state_reason, bbox, last_bbox,
missing_frames, visible_frames, occlusion_break_frames, history
```

B→C v1.0 公共响应只暴露：

```text
object_id, class_name, state, position, last_position,
last_seen, occluded_by, confidence, state_reason
```

`bbox`、计数器和历史属于 B 内部实现字段，目前不属于冻结的 MCP 响应。C 如果确实需要这些字段，应先修改 `b_to_c_interface.json` 并提升接口版本，不能直接依赖 SQLite 表的内部列。

## 12. `demo`：运行和调试工具

### `demo/replay_fake_detection.py`

逐行读取 JSONL，校验 A→B 格式和跨帧顺序，不运行对象管理算法。

```powershell
python -m demo.replay_fake_detection tests\fixtures\static_visible.jsonl
```

### `demo/run_object_manager.py`

直接使用 `ObjectManager` 回放 JSONL，输出简单状态摘要。适合检查核心算法，不包含统一服务层和 SQLite。

```powershell
python -m demo.run_object_manager tests\fixtures\moving_key.jsonl
```

### `demo/run_b_demo.py`

通过正式公共入口 `BService` 回放 JSONL，打印状态转换，写入完整调试日志，并可同时生成 SQLite 数据库。

```powershell
python -m demo.run_b_demo tests\fixtures\key_covered_by_book.jsonl `
  --log logs\key_covered_debug.jsonl `
  --database data\ab_integration.db
```

### `demo/query_sqlite.py`

模拟 C 在独立进程中只读查询 B 的数据库。

```powershell
python -m demo.query_sqlite data\ab_integration.db find key
python -m demo.query_sqlite data\ab_integration.db list
python -m demo.query_sqlite data\ab_integration.db list --include-non-visible
```

## 13. `logs`：已有演示日志

### `logs/step15_key_covered_debug.jsonl`

第 15 步独立演示生成的逐帧诊断日志。

### `logs/sqlite_persistence_demo.jsonl`

生成 SQLite 演示数据库时保存的逐帧诊断日志。

每行日志通常包含：

- 原始输入帧；
- 接受和过滤的 Detection 数量；
- Detection 与 Object ID 的关联；
- 归一化中心距离和 IoU；
- 新建 ID；
- 未匹配对象；
- 状态转换；
- 遮挡证据；
- 当前公共输出状态。

这些日志来自假数据，不是 A 的真实检测日志。

## 14. `tests`：自动化测试和场景数据

### 测试文件

| 文件 | 主要用途 |
|---|---|
| `test_models.py` | 数据模型、不变量和公开序列化 |
| `test_validation.py` | A→B 字段与跨帧顺序校验 |
| `test_geometry.py` | IoU、覆盖率、距离和九宫格位置 |
| `test_association.py` | 同类关联、唯一匹配和大框 IoU 匹配 |
| `test_memory.py` | ID 分配、检索、重复 ID 和恢复后编号 |
| `test_manager.py` | 短暂漏检、LOST、重现和置信度过滤 |
| `test_occlusion.py` | 遮挡、解除遮挡和反例 |
| `test_service.py` | BService 入口和 B→C 空值语义 |
| `test_database.py` | SQLite 跨连接读取、原子快照和重启恢复 |
| `test_demo.py` | 演示程序每帧生成诊断记录 |
| `test_fixtures.py` | 所有 JSONL 测试数据格式合法性 |
| `test_scenarios.py` | 端到端场景最终状态回归 |

### 场景数据

| 文件 | 场景 |
|---|---|
| `static_visible.jsonl` | 物体静止可见及轻微 bbox 抖动 |
| `moving_key.jsonl` | 钥匙连续移动但保持同一 ID |
| `temporary_miss.jsonl` | 短暂漏检后重新出现 |
| `key_covered_by_book.jsonl` | 书移动并覆盖钥匙 |
| `key_reappears.jsonl` | 移开书后钥匙重新出现 |
| `key_removed.jsonl` | 无遮挡物时直接拿走钥匙 |
| `cover_removed_target_absent.jsonl` | 遮挡物移开但目标没有出现 |
| `nested_occlusion.jsonl` | 收纳盒覆盖书、书覆盖钥匙的两层遮挡链 |
| `book_passes_near_key.jsonl` | 书从附近经过但不构成遮挡 |

执行全部测试：

```powershell
python -m unittest discover -s tests -v
```

截至 2026-10-29，本目录代码实测为 57 项测试全部通过。新增测试覆盖单帧误检抑制、遮挡可见次数硬门槛、两层嵌套遮挡链，以及 C 通过 SQLite 读取嵌套链。该结果只覆盖当前自动化测试，不等价于真实摄像头场景验收。

## 15. A→B 交接

### A 每帧需要提供的数据

```python
frame_payload = {
    "schema_version": "1.0",
    "frame_id": 1024,
    "timestamp": 1760000000.2,
    "image": {
        "width": 1280,
        "height": 720,
    },
    "detections": [
        {
            "class_name": "key",
            "confidence": 0.89,
            "bbox": [900, 280, 980, 340],
        }
    ],
}
```

要求：

- `frame_id` 严格递增，可以不连续；
- `timestamp` 使用 Unix 秒时间戳且不能倒退；
- `image.width/height` 与 bbox 坐标系一致；
- bbox 使用像素 `xyxy` 格式；
- 类别使用固定的小写英文名；
- 无检测时仍调用 B，并传 `detections: []`；
- A 不提供 Object ID、位置、状态或遮挡信息。

A 不需要自行累计两帧；A 仍逐帧发送所有检测，连续帧确认由 B 完成。

### 推荐实时接入

```python
from object_manager import BService, ObjectManagerConfig

service = BService(
    ObjectManagerConfig(),
    database_path="data/object_memory.db",
)

try:
    for frame_payload in detector_results:
        service.ingest_frame(frame_payload)
finally:
    service.close()
```

`BService` 必须在循环外创建一次，不能每帧重新创建。

### A+B 联调前提

正式实时接入前，A 应先把真实结果保存为 JSONL，由 B 离线回放。需要测量：

- 实际检测 FPS；
- 静止 bbox 抖动范围；
- 连续漏检长度；
- 同类多实例情况；
- 检测框坐标格式；
- 多线程推理是否导致结果乱序。

详细步骤见 `AB_INTEGRATION_HANDOFF.md` 和 `STEP16_AB_INTEGRATION.md`。

## 16. B→C 交接

C 有两种读取方式。

### 方式一：独立进程读取 SQLite（推荐）

```python
from memory.database import SQLiteObjectReader

with SQLiteObjectReader("data/object_memory.db") as reader:
    result = reader.find_object("key")
```

列出当前可见对象：

```python
result = reader.list_objects()
```

列出全部历史对象：

```python
result = reader.list_objects(include_non_visible=True)
```

C 的 MCP 工具只需包装以上查询，不需要创建或运行 `ObjectManager`。

### 方式二：同进程调用 BService

如果 C 和 B 确实运行在同一个进程，也可以调用：

```python
service.find_object({"class_name": "key"})
service.list_objects({"include_non_visible": True})
```

但不能同时创建多个 B 实例写同一个数据库。

### C 需要遵守的语义

- 中文类别由 C 映射为英文，例如“钥匙”→`key`；
- 未记录过该类别时，`find_object` 返回 `{"object": null}`；
- `OCCLUDED` 是基于历史和几何证据的推断；
- 嵌套遮挡需要沿各对象的 `occluded_by.object_id` 逐层读取，不能假定底层对象直接指向最顶层对象；
- C 应回答“可能在书下面”，不能回答“确定在书下面”；
- `LOST` 表示存在历史记录但当前位置无法确认；
- `confidence` 不是统计校准概率，不能直接说“有 82% 概率”；
- C 只读数据库，不修改 `objects`、`observations` 或 `metadata`。

当前目录没有实现 MCP Server 本身，只有 C 可以包装的查询层和接口契约。

## 17. 从零运行 B 演示

### 环境要求

- Python 3.10 或更高版本；
- 当前实现只使用 Python 标准库；
- 从本项目根目录运行命令。

### 1. 验证假 A 数据

```powershell
python -m demo.replay_fake_detection tests\fixtures\key_covered_by_book.jsonl
```

### 2. 运行 B 并生成数据库

```powershell
python -m demo.run_b_demo tests\fixtures\key_covered_by_book.jsonl `
  --log logs\local_demo.jsonl `
  --database data\local_demo.db
```

### 3. 模拟 C 查询

```powershell
python -m demo.query_sqlite data\local_demo.db find key
```

预期可看到 `key_01` 为 OCCLUDED、`position` 为 `null`、`last_position` 保留，并且 `occluded_by` 指向书。

### 4. 运行全部测试

```powershell
python -m unittest discover -s tests -v
```

## 18. 状态语义

### VISIBLE

当前帧中有匹配 Detection，可以确认当前位置。`position` 为当前九宫格区域，`bbox` 为当前框。

### OCCLUDED

当前没有检测到目标，但历史、候选遮挡物运动和几何覆盖提供了足够证据。此时：

- `position = None`；
- `last_position` 保留；
- `bbox = None`；
- `last_bbox` 保留；
- `occluded_by` 指向候选遮挡物。

这是推断状态，不是对被遮挡目标的直接视觉确认。

### LOST

目标过去出现过，但当前既不可见，也没有持续有效的遮挡证据。此时：

- `position = None`；
- `last_position` 保留；
- `occluded_by = None`。

`LOST` 与 `{"object": null}` 不同：前者有历史对象，后者表示系统从未记录该类别。

## 19. 当前限制与后续工作

### 已知限制

- A 的真实检测数据尚未接入，现有阈值基于假数据；
- 新对象确认要求连续帧，若 A 间歇性跳过空检测帧，会破坏“连续”的真实语义；
- 目标关联是同类最近邻和 IoU 规则，不是复杂 Re-ID；
- 同类物品高速交叉时可能发生 ID Switch；
- 遮挡判断是规则推断，依赖 A 能检测到遮挡物；
- 嵌套链依赖每一层在被遮挡前都已正式建档并具有可用 `last_bbox`；
- 手没有作为检测类别时，B 无法把手记录为 `occluded_by`；
- YAML 尚未自动加载；
- SQLite 当前采用每帧完整快照，目标数量很大时效率有限；
- 只支持单个 B 写入者；
- 当前没有数据库 schema 迁移工具；
- 当前目录不包含实际 MCP Server。

### 下一步

1. A 提供真实连续帧 JSONL；
2. 验证格式、坐标和帧顺序；
3. 测量有效 FPS、bbox 抖动和漏检长度；
4. 依次执行静止、移动、短暂遮挡、书覆盖、解除遮挡、直接拿走和反例场景；
5. 根据日志调整配置，而不是凭感觉修改多个阈值；
6. A+B 离线回放通过后接实时检测循环；
7. C 使用 `SQLiteObjectReader` 实现实际 MCP 工具；
8. 完成 A+B+C 端到端联调。

## 20. 修改接口时的规则

当前接口版本均为 `1.0`。下列变化属于破坏性修改：

- 修改字段名；
- 修改字段类型；
- 改变 `null` 或空数组语义；
- 修改 bbox 坐标格式；
- 修改状态枚举；
- 将 B 内部字段加入或移出公共响应。

发生破坏性修改时，应：

1. 提升 `schema_version`；
2. 同时修改 JSON Schema 和对应 README；
3. 通知 A、B、C；
4. 增加兼容或迁移测试；
5. 重新执行自动化测试和真实数据联调。
