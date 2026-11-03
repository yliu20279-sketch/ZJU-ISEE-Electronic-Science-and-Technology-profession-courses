# 第十六步：A+B 联调测试执行清单

## 1. 联调目标

验证 A 的真实 DetectionResult 能够不修改字段结构地进入 B，并在真实 bbox 抖动、漏检和物体移动条件下得到稳定 Object ID 和正确状态。

本阶段先做 A+B，不接小智和 MCP。只有 A+B 的状态稳定后，才把结果提供给 C。

## 2. 联调前必须由 A 确认的信息

A 应明确提供：

- 摄像头或检测图像的实际宽度和高度；
- DetectionResult 的实际输出频率，而不只是摄像头标称 FPS；
- `timestamp` 是采集时间还是推理完成时间；
- bbox 是否基于 `image.width`、`image.height` 对应的同一幅图；
- 置信度过滤是在 A 端还是 B 端完成；
- 类别表和固定英文名称；
- 没有检测时是否仍输出包含 `detections: []` 的帧。

最后一项不能省略。B 依靠空检测帧累计 missing_frames；如果 A 在没有检测时完全不发送帧，B 无法判断漏检、遮挡和 LOST。

## 3. 第一阶段：只录制 A 的真实输出

先不要把 A 的实时程序直接接入 B。让 A 将每帧结果按 A→B v1.0 写成 JSONL，每行一帧。

建议录制以下文件：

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

每个文件必须从场景开始前录制，直到状态稳定后再停止。不要只保存“关键帧”，因为 B 需要连续时间信息。

## 4. 第二阶段：校验 A 的数据格式

对每个真实文件运行：

```text
python -m demo.replay_fake_detection real_data\01_static_30s.jsonl
```

必须满足：

- 所有行都是合法 JSON；
- `frame_id` 严格递增；
- `timestamp` 不倒退；
- bbox 不越界；
- confidence 在 0～1；
- 没有检测时使用 `detections: []`；
- 类别名称符合小写英文和下划线规则。

格式校验未通过前，不要调整 B 的跟踪或遮挡阈值。

## 5. 第三阶段：测量有效检测 FPS

使用：

```text
effective_fps = (总帧数 - 1) / (最后时间戳 - 第一时间戳)
```

当前假数据阈值按约 5 FPS 设计：

```text
temporary_missing_frames = 2
occlusion_check_from_missing_frames = 3
lost_after_missing_frames = 10
cover_removed_grace_frames = 2
```

真实联调建议按时间目标换算：

```text
temporary_missing_frames ≈ effective_fps × 0.4 秒
occlusion_check_from_missing_frames ≈ effective_fps × 0.6 秒
lost_after_missing_frames ≈ effective_fps × 2.0 秒
cover_removed_grace_frames ≈ effective_fps × 0.4 秒
```

结果至少取 1，并四舍五入为整数。

注意：当前程序不会自动读取 `config/object_manager.yaml`。联调时需要将换算结果传入 `ObjectManagerConfig`，不能只修改 YAML 后假设配置已经生效。

示例：

```python
from object_manager import BService, ObjectManagerConfig

config = ObjectManagerConfig(
    temporary_missing_frames=4,
    occlusion_check_from_missing_frames=6,
    lost_after_missing_frames=20,
    cover_removed_grace_frames=4,
)
service = BService(config)
```

上例只适用于约 10 FPS 的有效输出，不能不经测量直接使用。

## 6. 第四阶段：用独立 Demo 回放真实数据

执行：

```text
python -m demo.run_b_demo real_data\04_book_covers_key.jsonl --log logs\real_book_covers_key.jsonl
```

重点检查日志字段：

- `input_frame`：A 实际输出；
- `associations`：检测是否保持原 Object ID；
- `normalized_distance`：相邻匹配距离；
- `iou`：相邻检测框重叠；
- `transitions`：状态变化和原因；
- `occlusion_evidence`：遮挡证据、分数、覆盖率和运动量；
- `output_states`：B 最终输出给 C 的状态。

每个场景单独保存日志，不要多个场景共用同一个输出文件，因为演示程序会覆盖指定日志。

## 7. 第五阶段：按顺序执行场景测试

### 场景 1：静止物体

操作：

1. 放置钥匙、书、手机、鼠标和耳机盒。
2. 保持桌面静止 30 秒。
3. 不要改变摄像头和光照。

验收：

- 每个物体只产生一个 Object ID；
- bbox 抖动不会生成新 ID；
- 没有无原因的 LOST 或 OCCLUDED；
- 类别名称在整个序列中保持一致。

### 场景 2：钥匙连续移动

操作：

1. 钥匙先放在左侧并保持 2 秒。
2. 缓慢移动到中间并保持 2 秒。
3. 再移动到右侧并保持 2 秒。

验收：

- 全程保持 `key_01`；
- position 顺序符合实际移动；
- 不生成 `key_02`；
- 日志中的关联距离和 IoU能够解释每次匹配。

### 场景 3：短暂手遮挡

操作：

1. 钥匙稳定可见至少 2 秒。
2. 用手遮挡约 0.5 秒、1 秒和 2 秒，分别录制。
3. 移开手，让钥匙重新出现。

验收：

- 短暂漏检不立即进入 LOST；
- 钥匙重新出现后仍为 `key_01`；
- 如果 hand 不在检测类别中，不应凭空生成 `occluded_by`；
- 2 秒场景是否 LOST 取决于最终确定的超时要求，必须在测试记录中明确。

### 场景 4：书覆盖钥匙

操作：

1. 钥匙和书同时稳定可见至少 2 秒。
2. 缓慢把书移动到钥匙位置。
3. 完全覆盖钥匙并保持至少 2 秒。

验收：

- 钥匙先为 VISIBLE；
- 钥匙连续消失后转为 OCCLUDED；
- `occluded_by.object_id` 指向同一本书；
- `position` 为 `null`；
- `last_position` 保留钥匙最后位置；
- 回答语义只能是“可能在书下面”。

### 场景 5：移开书，钥匙重新出现

操作：

1. 从场景 4 的 OCCLUDED 状态继续。
2. 缓慢移开书。
3. 让钥匙重新进入检测结果。

验收：

- `OCCLUDED → VISIBLE`；
- 仍为 `key_01`；
- `occluded_by` 清空；
- position 恢复为当前区域。

### 场景 6：直接拿走钥匙

操作：

1. 钥匙稳定可见至少 2 秒。
2. 直接将钥匙拿出画面。
3. 不让书或其他已检测物体移动到钥匙最后位置。

验收：

- 不能进入 OCCLUDED；
- 超过 LOST 超时后进入 LOST；
- `occluded_by` 为 `null`；
- `last_position` 保留。

### 场景 7：书经过但不覆盖

操作：

1. 让书从钥匙附近经过。
2. 保证书 bbox 不覆盖钥匙最后中心。
3. 可以制造一两帧钥匙漏检。

验收：

- 不进入 OCCLUDED；
- 如果钥匙很快重新检测到，继续使用 `key_01`。

## 8. 第六阶段：根据日志调整阈值

只根据真实日志调整以下参数：

- `minimum_confidence`：根据误检和漏检权衡调整；
- `maximum_normalized_center_distance`：应略高于正常移动时匹配距离的高分位数，但不能大到轻易串 ID；
- `minimum_iou_for_match`：用于大物体移动时中心距离略超限的情况；
- `movement_threshold`：应高于静止 bbox 抖动，低于真实遮挡物移动量；
- `minimum_coverage_ratio`：根据书实际覆盖钥匙时的 bbox 关系调整；
- `minimum_evidence_score`：误报多时提高，漏报多时结合证据明细判断，不能盲目降低；
- 各种 missing frame 阈值：按有效 FPS 换算。

每次只调整一到两个参数，然后重新运行全部 47 项测试和真实数据回放。不要同时修改多个阈值，否则无法判断是哪项修改产生效果。

## 9. 第七阶段：实时函数接入

离线 JSONL 全部通过后，再连接 A 的实时输出：

```python
from object_manager import BService, ObjectManagerConfig

service = BService(ObjectManagerConfig(...))

for frame_payload in detector_results:
    object_states = service.ingest_frame(frame_payload)
```

建议在实时处理时继续把 `frame_payload` 原样写入 JSONL。发生问题后可以离线稳定复现，不需要反复操作摄像头。

A 和 B 第一阶段使用同一 Python 进程或生成器接口即可，不建议一开始增加 HTTP、WebSocket 或消息队列。先验证算法链路，再决定是否需要进程间通信。

## 10. 联调记录表

每次实验至少记录：

| 项目 | 内容 |
|---|---|
| 日期和场景 | 例如书覆盖钥匙 |
| A 的代码版本 | commit 或压缩包版本 |
| B 的代码版本 | commit 或压缩包版本 |
| 图像尺寸 | 例如 1280×720 |
| 有效 FPS | 根据时间戳计算 |
| 使用配置 | 所有阈值 |
| 总帧数 | 实际输入帧数 |
| ID Switch 次数 | Object ID 错误变化次数 |
| 预期状态 | VISIBLE/OCCLUDED/LOST |
| 实际状态 | B 的结果 |
| 状态延迟 | 从事件发生到状态变化的时间 |
| 日志路径 | 对应 JSONL 调试日志 |
| 结论 | 通过或失败及原因 |

## 11. 第十六步完成标准

满足以下条件才能认为 A+B 联调完成：

1. A 的真实输出连续通过接口校验。
2. 静止场景没有无原因 ID Switch。
3. 钥匙左、中、右移动过程中保持同一 Object ID。
4. 短暂漏检不会立即 LOST。
5. 书覆盖钥匙能够进入 OCCLUDED 并记录正确遮挡物。
6. 移开书后能够恢复 VISIBLE。
7. 直接拿走钥匙最终进入 LOST，不误报 OCCLUDED。
8. 书从附近经过不会误报遮挡。
9. 每个失败场景都有原始 A 输出和 B 调试日志，可以离线复现。
10. 调整后的配置重新运行全部自动化测试仍然通过。
