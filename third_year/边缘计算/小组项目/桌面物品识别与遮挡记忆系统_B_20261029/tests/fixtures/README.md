# 假 A 数据说明

每个 `.jsonl` 文件表示一个独立测试场景，每行是一帧符合 A→B v1.0 接口的完整 JSON 对象。不同文件的时间戳彼此独立，不能拼接后按同一序列处理。

## 场景列表

- `static_visible.jsonl`：钥匙静止可见，bbox 有小幅检测抖动。
- `moving_key.jsonl`：钥匙从左侧连续移动到右侧。
- `temporary_miss.jsonl`：钥匙漏检一帧后在原位置附近重新出现。
- `key_covered_by_book.jsonl`：书逐渐移动到钥匙位置，随后钥匙持续不可见。
- `key_reappears.jsonl`：书覆盖钥匙后移开，钥匙在原位置附近重新出现。
- `key_removed.jsonl`：钥匙消失，但没有物体移动到其最后位置。
- `book_passes_near_key.jsonl`：书从钥匙上方经过，钥匙短暂漏检，但书没有覆盖钥匙最后中心。
- `cover_removed_target_absent.jsonl`：书先遮挡钥匙，之后移开，但钥匙没有重新出现。
- `nested_occlusion.jsonl`：书先覆盖钥匙，收纳盒再覆盖书，形成 `key_01 ← book_01 ← storage_box_01` 两层遮挡链。

这些文件只表达 A 的检测输出，不包含期望 Object ID 或状态。后续关联和状态机测试应在测试代码中明确断言期望结果。

## 回放命令

在项目根目录运行：

```text
python -m demo.replay_fake_detection tests/fixtures/key_covered_by_book.jsonl
```

需要模拟帧间等待时，可以增加：

```text
--delay 0.2
```
