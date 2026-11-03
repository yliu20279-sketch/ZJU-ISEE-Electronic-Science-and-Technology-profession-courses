# B → C 数据接口说明

对应文件：`b_to_c_interface.json`

## 1. 接口用途

该接口用于成员 C 通过 MCP 工具读取成员 B 维护的对象状态。

数据流为：

```text
B：Object Manager / Object Memory / Occlusion Logic
→ ObjectState
→ C：MCP Server
→ find_object / list_objects
→ 小智生成自然语言回答
```

按照项目分工，B 负责维护状态并提供查询能力，C 负责实现 MCP Server 和面向用户的回答。B 不需要处理 ASR、TTS 或自然语言生成。

## 2. 文件性质

`b_to_c_interface.json` 描述：

- 通用 ObjectState 数据结构；
- `find_object` 的请求和响应；
- `list_objects` 的请求和响应；
- 找不到对象、空列表、遮挡和丢失等示例。

接口版本当前固定为：

```json
"schema_version": "1.1"
```

该文件是接口契约，不是 B 的运行配置，也不用于保存实时对象状态。

## 3. MCP 工具列表

第一版定义两个工具：

```text
find_object
list_objects
```

### `find_object`

用于查找一个类别的主要对象，适合回答：

```text
“钥匙在哪里？”
“手机在哪？”
```

### `list_objects`

用于列出当前可见或系统已经记录的对象，适合回答：

```text
“桌面上有什么？”
“系统记住了哪些物品？”
```

## 4. ObjectState 字段说明

### `object_id`

- 类型：字符串
- 示例：`key_01`、`book_01`
- 含义：B 为持续管理的物体实例分配的唯一 ID。

第一版 ID 可以使用：

```text
类别名_递增编号
```

C 不应根据显示名称重新生成或修改 Object ID。

### `class_name`

- 类型：字符串
- 格式：小写英文规范名
- 示例：`key`、`book`、`usb_drive`

中文名称由 C 的交互层映射。例如：

```text
key → 钥匙
book → 书
usb_drive → U盘
```

B 不需要在 ObjectState 中同时保存中文名称。

### `state`

允许值：

```text
VISIBLE
OCCLUDED
LOST
```

含义如下：

- `VISIBLE`：当前能够从视觉检测中确认该物体。
- `OCCLUDED`：当前未检测到，但历史和几何证据表明它可能被其他物体遮挡。
- `LOST`：以前检测到过，但当前无法可靠确认位置，也没有足够遮挡证据。

`OCCLUDED` 是基于历史证据的推断，不表示摄像头当前真正看见了被遮挡物体。

### `position`

- 类型：位置枚举或 `null`
- 含义：能够确认的当前桌面区域。

允许值：

```text
TOP_LEFT
TOP_CENTER
TOP_RIGHT
CENTER_LEFT
CENTER
CENTER_RIGHT
BOTTOM_LEFT
BOTTOM_CENTER
BOTTOM_RIGHT
null
```

建议规则：

- `VISIBLE`：填写当前区域。
- `OCCLUDED`：填写 `null`。
- `LOST`：填写 `null`。

### `last_position`

- 类型：位置枚举或 `null`
- 含义：该物体最后一次能够确认的位置。

如果系统从未得到有效位置，可以为 `null`。正常情况下，OCCLUDED 和 LOST 对象仍应保留 `last_position`。

### `last_seen`

- 类型：非负数值
- 单位：秒
- 格式：Unix 时间戳
- 含义：该物体最后一次被视觉检测到的时间。

该字段不是最后一次状态更新的时间。例如钥匙被遮挡后，B 可以继续更新遮挡状态，但 `last_seen` 仍应保持为钥匙最后一次可见的时间。

### `occluded_by`

- 类型：对象或 `null`
- 含义：可能遮挡当前物体的另一个对象。

示例：

```json
{
  "object_id": "book_01",
  "class_name": "book"
}
```

建议规则：

- `VISIBLE`：通常为 `null`。
- `OCCLUDED`：应填写遮挡候选对象。
- `LOST`：应为 `null`。

### `confidence`

- 类型：数值
- 范围：`0` 到 `1`
- 含义：B 对当前 ObjectState 的可信程度。

该值不一定是经过统计校准的概率，C 不应直接表述为“有 82% 的概率在书下面”，除非团队后续完成概率校准。第一版应将它用于内部排序和回答措辞控制。

### `state_reason`

- 类型：大写英文枚举字符串
- 含义：本次状态的主要依据。

示例：

```text
VISIBLE_DETECTION_MATCHED
COVER_MOVED_OVER_LAST_POSITION
MISSING_TIMEOUT_WITHOUT_COVER
REAPPEARED_AFTER_OCCLUSION
```

该字段主要用于调试和答辩展示，C 不需要原样读给用户。

## 5. find_object 请求

请求示例：

```json
{
  "class_name": "key"
}
```

`class_name` 必须使用英文规范名。如果用户说“钥匙”，C 应先将其映射为 `key`，再调用 MCP 工具。

## 6. find_object 响应

### 当前可见

```json
{
  "object": {
    "object_id": "key_01",
    "class_name": "key",
    "state": "VISIBLE",
    "position": "CENTER_RIGHT",
    "last_position": "CENTER_RIGHT",
    "last_seen": 1760000000.2,
    "occluded_by": null,
    "confidence": 0.89,
    "state_reason": "VISIBLE_DETECTION_MATCHED"
  }
}
```

C 可以回答：

```text
钥匙目前在桌面右侧。
```

### 可能被遮挡

```json
{
  "object": {
    "object_id": "key_01",
    "class_name": "key",
    "state": "OCCLUDED",
    "position": null,
    "last_position": "CENTER_RIGHT",
    "last_seen": 1760000000.2,
    "occluded_by": {
      "object_id": "book_01",
      "class_name": "book"
    },
    "confidence": 0.82,
    "state_reason": "COVER_MOVED_OVER_LAST_POSITION"
  }
}
```

C 应使用不确定性措辞：

```text
钥匙最后出现在桌面右侧，目前可能在书下面。
```

不能回答“钥匙就在书下面”，因为当前摄像头没有直接看见钥匙。

### 已丢失

```json
{
  "object": {
    "object_id": "key_01",
    "class_name": "key",
    "state": "LOST",
    "position": null,
    "last_position": "CENTER_RIGHT",
    "last_seen": 1760000000.2,
    "occluded_by": null,
    "confidence": 0.35,
    "state_reason": "MISSING_TIMEOUT_WITHOUT_COVER"
  }
}
```

C 可以回答：

```text
钥匙最后出现在桌面右侧，目前无法确认它的位置。
```

### 从未记录过

```json
{
  "object": null
}
```

`object: null` 只表示系统没有该类别的历史记录。它不能用于代替 `LOST`。

C 可以回答：

```text
系统目前没有记录到钥匙。
```

## 7. list_objects 请求

默认查询桌面可见及可能被遮挡的对象（2026-10-12 更新），排除无法确认仍在桌面上的 LOST：

```json
{
  "include_non_visible": true,
  "include_lost": false
}
```

用户明确只问直接可见对象时：

```json
{
  "include_non_visible": false,
  "include_lost": false
}
```

查询所有已记录对象，包括 OCCLUDED 和 LOST：

```json
{
  "include_non_visible": true,
  "include_lost": true
}
```

省略参数时，`include_non_visible` 默认为 `true`，`include_lost` 默认为 `false`。两者独立控制 OCCLUDED 和 LOST；VISIBLE 始终包含。回答桌面物品列表时必须区分直接可见与可能被遮挡，不能把 LOST 记录说成仍在桌面上。

## 8. list_objects 响应

```json
{
  "objects": [
    {
      "object_id": "book_01",
      "class_name": "book",
      "state": "VISIBLE",
      "position": "CENTER_RIGHT",
      "last_position": "CENTER",
      "last_seen": 1760000001.4,
      "occluded_by": null,
      "confidence": 0.94,
      "state_reason": "VISIBLE_DETECTION_MATCHED"
    }
  ]
}
```

没有符合查询条件的对象时返回：

```json
{
  "objects": []
}
```

列表查询不能返回 `null`。

## 9. 空值语义

| 情况 | 返回方式 |
|---|---|
| `find_object` 从未记录过目标 | `"object": null` |
| `find_object` 曾见过但当前丢失 | 返回 ObjectState，`state` 为 `LOST` |
| `list_objects` 没有符合条件的对象 | `"objects": []` |
| 对象当前不可见 | `"position": null` |
| 没有遮挡证据 | `"occluded_by": null` |
| 最后位置也无法确认 | `"last_position": null` |

调用方不能把 `null`、空数组和 `LOST` 当作相同情况。

## 10. C 的回答规则

### VISIBLE

使用当前的 `position`：

```text
钥匙目前在桌面右侧。
```

### OCCLUDED

使用 `last_position` 和 `occluded_by`，并保留不确定性：

```text
钥匙最后出现在桌面右侧，目前可能在书下面。
```

### LOST

使用 `last_position`，不能声称当前位置：

```text
钥匙最后出现在桌面右侧，目前无法确认它的位置。
```

### object 为 null

```text
系统目前没有记录到钥匙。
```

## 11. 多实例限制

第一版 `find_object` 返回一个主要对象。如果同一类别存在多个实例，例如 `pen_01` 和 `pen_02`，B 和 C 需要预先约定选择规则。当前建议返回最近一次可见的实例。

这不是通用多实例查询方案。后续如确实需要区分多个同类对象，应新增：

```text
find_objects(class_name)
```

不要直接改变 `find_object` 的返回类型，否则会破坏现有调用方。

## 12. 联调检查清单

- B 与 C 使用相同版本的接口文件。
- C 使用英文规范名调用 B。
- `find_object` 未找到时返回 `object: null`。
- `list_objects` 无结果时返回空数组。
- OCCLUDED 和 LOST 的 `position` 为 `null`。
- `last_position` 保留最后确认的位置。
- `last_seen` 表示最后一次视觉可见时间。
- C 不把状态可信度直接表达成概率。
- C 对 OCCLUDED 使用“可能”“最后看到”等措辞。
- C 不将内部 `state_reason` 原样播报给用户。

