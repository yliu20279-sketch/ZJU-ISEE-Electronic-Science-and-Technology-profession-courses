# 成员 B 独立演示说明

## 运行方式

在项目根目录执行：

```text
python -m demo.run_b_demo tests\fixtures\key_covered_by_book.jsonl --log logs\key_covered_debug.jsonl
```

程序逐帧打印：

- 接受的检测数量；
- 因置信度不足被过滤的数量；
- ObjectState 状态变化；
- 状态变化原因；
- 遮挡候选物和证据分数。

运行结束后打印所有内部维护对象的 B→C 公共状态。

## JSONL 调试日志

`--log` 指定的文件每行对应一帧，主要字段包括：

- `frame_id`、`timestamp`：帧身份和时间；
- `input_frame`：A→B 原始帧数据；
- `accepted_detection_count`：通过置信度过滤的检测数量；
- `filtered_detection_count`：被过滤的检测数量；
- `associations`：检测与 Object ID 的匹配结果，包括归一化距离和 IoU；
- `created_object_ids`：本帧新建的 Object ID；
- `unmatched_object_ids`：本帧没有匹配检测的历史对象；
- `transitions`：状态、状态原因和 missing_frames 的变化；
- `occlusion_evidence`：遮挡候选物、分数、覆盖率、运动距离和证据列表；
- `output_states`：本帧处理完成后的 B→C 公共状态。

调试日志属于 B 的内部诊断数据，不是冻结的 B→C MCP 响应。

## 推荐演示场景

遮挡发生：

```text
python -m demo.run_b_demo tests\fixtures\key_covered_by_book.jsonl --log logs\covered.jsonl
```

解除遮挡并重新出现：

```text
python -m demo.run_b_demo tests\fixtures\key_reappears.jsonl --log logs\reappears.jsonl
```

遮挡物移开但目标未出现：

```text
python -m demo.run_b_demo tests\fixtures\cover_removed_target_absent.jsonl --log logs\cover_removed_lost.jsonl
```

直接拿走目标：

```text
python -m demo.run_b_demo tests\fixtures\key_removed.jsonl --log logs\removed.jsonl
```

## 判断问题属于 A 还是 B

- `input_frame.detections` 已缺少目标：先检查 A 的检测是否漏检。
- 输入中有目标，但 `associations` 没有匹配原 ID：检查 B 的距离和 IoU 阈值。
- 匹配正确但状态错误：检查状态机阈值和 `transitions`。
- 进入 OCCLUDED 的对象不合理：检查 `occlusion_evidence.reasons`、覆盖率和运动距离。
- A 的数据格式错误：程序会输出具体文件行号和字段错误。
