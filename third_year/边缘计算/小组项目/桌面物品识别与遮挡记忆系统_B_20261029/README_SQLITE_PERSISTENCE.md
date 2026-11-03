# SQLite 实时 ObjectMemory 说明

## 1. 目标架构

最终 B→C 数据流为：

```text
A 的 DetectionResult
→ BService.ingest_frame
→ ObjectManager / ObjectMemory
→ SQLite 每帧原子提交
→ C 的 MCP Server 只读查询 SQLite
```

B 是唯一写入者，C 是只读者。不要让 C 修改数据库中的对象状态。

## 2. 启用持久化

创建 BService 时显式指定数据库路径：

```python
from object_manager import BService, ObjectManagerConfig

service = BService(
    ObjectManagerConfig(),
    database_path="data/object_memory.db",
)
```

A 每产生一帧：

```python
service.ingest_frame(frame_payload)
```

该调用返回时，这一帧对应的状态已经提交到 SQLite。

程序退出前调用：

```python
service.close()
```

也可以使用上下文管理器：

```python
with BService(database_path="data/object_memory.db") as service:
    for frame_payload in detector_results:
        service.ingest_frame(frame_payload)
```

## 3. 数据库内容

数据库包含三张表。

### `objects`

保存每个 Object ID 的当前完整状态，包括：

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

`occluded_by` 以 JSON 文本保存直接遮挡者的 `object_id` 和 `class_name`。嵌套遮挡通过多条对象记录组成链，例如 `key_01 → book_01 → storage_box_01`。

### `observations`

保存每个对象当前内存中保留的有限历史，默认最多 20 条：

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

这两个值用于程序重启后继续检查帧顺序，防止接受旧帧。

## 4. C 的只读查询方式

C 使用独立只读连接：

```python
from memory.database import SQLiteObjectReader

reader = SQLiteObjectReader("data/object_memory.db")
```

查找钥匙：

```python
result = reader.find_object("key")
```

结果符合冻结的 B→C 语义：

```json
{
  "object": null
}
```

或返回完整 ObjectState。

列出当前可见物体：

```python
result = reader.list_objects()
```

列出全部已记录物体：

```python
result = reader.list_objects(include_non_visible=True)
```

C 的 MCP 工具只需要包装这些查询，不需要导入或运行 ObjectManager。

使用完毕后：

```python
reader.close()
```

## 5. 命令行查询

查找钥匙：

```text
python -m demo.query_sqlite data\object_memory.db find key
```

列出当前可见物体：

```text
python -m demo.query_sqlite data\object_memory.db list
```

列出全部状态：

```text
python -m demo.query_sqlite data\object_memory.db list --include-non-visible
```

## 6. 用回放数据生成数据库

```text
python -m demo.run_b_demo tests\fixtures\key_covered_by_book.jsonl --log logs\sqlite_demo.jsonl --database data\demo_object_memory.db
```

其中 `demo_object_memory.db` 只用于演示，不能直接作为真实系统的初始数据库。

## 7. 实时读取的一致性

数据库使用 SQLite WAL 模式。B 每帧在一个事务中完成整个快照更新，因此：

- C 不会读到只更新了一半的对象表；
- B 尚未提交时，C 看到上一份完整快照；
- B 提交后，C 下一次查询看到新快照；
- C 不需要关闭并重新打开连接。

SQLite 可能在数据库旁产生：

```text
object_memory.db-wal
object_memory.db-shm
```

这是 WAL 的正常文件，不应在程序运行时单独删除或复制其中一个文件。

## 8. 重启恢复

B 重新创建同一路径的 BService 时，会恢复：

- 所有 ObjectState；
- 每个对象的有限历史；
- 遮挡关系；
- ID 计数；
- 最后 frame_id；
- 最后 timestamp。

因此重启后不会从 `key_01` 错误重新编号，也不会接受 frame_id 倒退的数据。

## 9. 使用限制

- 当前按每帧完整替换快照，适合桌面少量物品，不适合数万对象。
- B 应保持单写者；多个 B 进程同时写同一数据库不在当前支持范围内。
- C 只查询 `objects`，不要直接更新表。
- SQLite 提高持久化和跨进程可读性，不提高识别或遮挡判断准确率。
- 真实运行的数据库应与演示数据库分开。
