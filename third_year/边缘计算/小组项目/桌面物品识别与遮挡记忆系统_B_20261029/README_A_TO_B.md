# A → B 数据接口说明

对应文件：`a_to_b_interface.json`

## 1. 接口用途

该接口用于成员 A 的视觉检测模块向成员 B 的状态、记忆与遮挡模块传递单帧检测结果。

数据流为：

```text
摄像头图像
→ A：目标检测
→ FrameResult JSON
→ B：目标关联、状态机、历史记忆和遮挡判断
```

该接口只描述当前帧中检测到了什么，不包含 Object ID、历史位置、遮挡状态或丢失状态。这些信息由 B 生成和维护。

## 2. 文件性质

`a_to_b_interface.json` 使用 JSON Schema Draft 2020-12 描述字段约束，并在 `examples` 中提供了有目标和无目标两种示例。

接口版本当前固定为：

```json
"schema_version": "1.0"
```

修改字段名称、字段类型或空值语义时，应同时修改版本号并通知 B。仅调整检测阈值或模型权重不需要修改接口版本。

## 3. 顶层结构

一条消息代表一帧完整的检测结果：

```json
{
  "schema_version": "1.0",
  "frame_id": 1024,
  "timestamp": 1760000000.2,
  "image": {
    "width": 1280,
    "height": 720
  },
  "detections": []
}
```

顶层不允许出现未约定字段。

## 4. 字段说明

### `schema_version`

- 类型：字符串
- 必填：是
- 当前值：`"1.0"`
- 含义：接口结构版本，不是模型版本。

### `frame_id`

- 类型：非负整数
- 必填：是
- 含义：帧编号。
- 要求：在同一次运行中应单调递增，但允许因丢帧而不连续。

B 不应仅依靠 `frame_id` 计算经过时间，应优先使用 `timestamp`。

### `timestamp`

- 类型：非负数值
- 必填：是
- 单位：秒
- 格式：Unix 时间戳
- 含义：该帧图像被采集或形成检测结果的时间。

A 和 B 必须统一时间戳来源。不能一部分使用毫秒、一部分使用秒。

### `image.width`

- 类型：正整数
- 必填：是
- 含义：输入检测模型的图像宽度，单位为像素。

### `image.height`

- 类型：正整数
- 必填：是
- 含义：输入检测模型的图像高度，单位为像素。

B 使用图像尺寸计算归一化距离和九宫格位置。因此，宽高必须与 `bbox` 所使用的坐标系一致。

### `detections`

- 类型：数组
- 必填：是
- 含义：当前帧中所有通过 A 模块筛选的检测结果。

当前帧没有检测到目标时，必须返回：

```json
"detections": []
```

不能写成 `null`，也不能省略该字段。

## 5. Detection 字段说明

### `class_name`

- 类型：字符串
- 必填：是
- 格式：小写英文；多单词使用下划线。

正确示例：

```text
key
book
usb_drive
earphone_case
remote_control
```

错误示例：

```text
Key
USB Drive
钥匙
keys
```

类别名必须来自团队共同维护的固定类别表。A 不应在运行过程中临时更换同一类别的名称。

### `confidence`

- 类型：数值
- 必填：是
- 范围：`0` 到 `1`
- 含义：A 模块对当前检测结果的置信度。

该值是检测置信度，不等同于 B 对 `VISIBLE`、`OCCLUDED` 或 `LOST` 状态的可信度。

### `bbox`

- 类型：长度固定为 4 的数值数组
- 必填：是
- 格式：`[x1, y1, x2, y2]`
- 单位：像素
- 坐标原点：图像左上角
- x 轴方向：向右增大
- y 轴方向：向下增大

业务校验还必须满足：

```text
x1 < x2
y1 < y2
0 <= x1 < image.width
0 < x2 <= image.width
0 <= y1 < image.height
0 < y2 <= image.height
```

JSON Schema 能检查数组长度和非负数，但 `x1 < x2`、`y1 < y2` 以及坐标不越界需要由程序额外校验。

## 6. 有目标的完整示例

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

## 7. 无目标的完整示例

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

该结果只说明 A 在当前帧没有输出有效检测。它不直接表示桌面为空，也不表示所有历史物体都应立即变为 `LOST`。B 需要结合连续帧和历史状态处理短暂漏检。

## 8. B 对输入的处理原则

B 接收一帧数据后，应按以下顺序处理：

1. 检查接口版本和必填字段。
2. 检查图像尺寸、置信度和 bbox。
3. 过滤不满足最低置信度要求的检测。
4. 根据类别、中心距离和 bbox 关系关联已有 Object ID。
5. 新类别实例先进入待确认轨迹，连续检测至少 2 帧后才分配正式 Object ID。
6. 更新成功匹配对象的当前状态和历史记录。
7. 增加未匹配历史对象的缺失计数或缺失时间。
8. 结合其他物体的运动判断遮挡可能性；历史可见观测不足 2 次时禁止进入 OCCLUDED。
9. 输出新的 ObjectState 快照。

A 不需要自行过滤只出现一帧的候选，也不需要把同一 Detection 重复发送。A 应逐帧发送真实结果，由 B 判断连续帧确认。首帧候选不会进入正式 ObjectMemory 或 SQLite `objects` 表。

## 9. 接口不包含的内容

下列字段不应由 A 提供：

```text
object_id
state
last_position
last_seen
missing_frames
occluded_by
state_reason
```

这些字段都依赖历史信息，属于 B 的职责。

`position` 也不由 A 提供。B 根据 bbox 中心和图像尺寸统一计算九宫格位置，避免 A、B 使用不同的区域划分规则。

## 10. 联调检查清单

- A 与 B 使用相同版本的接口文件。
- 图像宽高与 bbox 坐标系一致。
- 时间戳统一使用秒。
- 类别名统一为小写英文规范名。
- 空检测使用 `[]`。
- bbox 顺序始终为 `[x1, y1, x2, y2]`。
- A 不生成 Object ID 和遮挡状态。
- A 的检测频率、最低置信度和可能的跳帧行为已告知 B。

