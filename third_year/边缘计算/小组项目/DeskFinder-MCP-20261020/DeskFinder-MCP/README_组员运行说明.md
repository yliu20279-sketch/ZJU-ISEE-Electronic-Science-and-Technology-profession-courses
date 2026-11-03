# 桌面寻物助手 MCP：组员电脑运行说明

本包包含两个工具：`find_object` 查询指定物品，`list_objects` 列出桌面物品。启动一次即可同时使用。

默认桌面列表包含 VISIBLE（直接可见）与 OCCLUDED（可能被遮挡），回答时区分两者；LOST（已无法确认位置）默认排除。查询全部记忆时可传 `include_lost=true`。

## 1. 环境和解压位置

- 面向 Windows 10/11、Windows PowerShell 5.1 或 PowerShell 7，已在 Windows 64 位、Python 3.12.4 下验证。使用 Python **3.12.x 64 位**，首次安装需要联网下载依赖。
- Python 下载入口：https://www.python.org/downloads/windows/ 。安装 Python 3.12，并保留 Python Launcher；若没有添加到 PATH，可在安装命令中指定 Python 的完整路径。
- 将整个 `DeskFinder-MCP` 文件夹解压到一个自己有写入权限的位置。例如 `D:\桌面寻物助手\DeskFinder-MCP`。不要放在 Program Files 等受保护目录，不要直接在压缩包里运行。
- 不需要复制别人电脑的虚拟环境、不需要 Git，也不需要安装 SQLite 软件。包内会创建自己的 `.venv`。
- 下方命令都在 PowerShell 中执行。所有 `.ps1` 都通过 `powershell -NoProfile -ExecutionPolicy Bypass -File ...` 启动，避免普通脚本执行策略阻止运行。这只对本次进程有效，不修改整台电脑的执行策略。
- 若学校/公司使用组策略强制禁止脚本，普通 Bypass 也不能覆盖；这属于管理员管理限制。

先进入实际解压目录（请替换路径）：

```powershell
Set-Location 'D:\桌面寻物助手\DeskFinder-MCP'
```

后续操作都在这个目录下运行。

## 2. 首次安装依赖（只需一次）

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\setup.ps1'
```

如果没有自动找到 Python 3.12，指定真实路径：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\setup.ps1' -PythonExe 'C:\Users\你的用户名\AppData\Local\Programs\Python\Python312\python.exe'
```

看到 `Environment ready` 表示虚拟环境创建、固定版本依赖安装和 `pip check` 已完成。接下来仍需要配置数据库和小智接入点。

不要直接运行不带版本固定的 `pip install -U fastmcp`，当前程序使用 FastMCP 3 的 ToolResult API。包内 `requirements.txt` 固定了验证过的直接与间接依赖，包含缺失时会导致启动失败的 `jsonschema`。Windows 专用依赖不适用于 Linux/macOS。

## 3. 配置实时数据库路径

推荐使用命令写入，路径可包含中文和空格：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\configure-database.ps1' -DatabasePath 'D:\你们的B模块项目\data\object_memory.db'
```

这里填写组员电脑上 **B 正在持续更新的那个实际数据库**，不必将数据库搬入本包。脚本只修改本包的 `desk_config.json`，不会修改数据库。

也可用记事本打开配置：

```powershell
notepad '.\desk_config.json'
```

将 `database_path` 填写为实际路径。手动编辑 JSON 时，建议使用正斜杠，例如：

```json
"database_path": "D:/你们的B模块项目/data/object_memory.db"
```

包内默认路径为空，防止误把演示库当成真实桌面。`demo_object_memory.db` 只用于测试。如果想先演示，显式将路径配置为该演示文件即可。

如果之前设置过 `DESK_DB_PATH` 环境变量，它会优先于 JSON 配置。检查程序会提示。希望使用配置文件时，在启动服务之前清除当前窗口中的覆盖值：

```powershell
Remove-Item Env:DESK_DB_PATH -ErrorAction SilentlyContinue
```

配置每次查询重新读取；在表结构相同的情况下修改数据库路径后无需重启。环境变量、接入点或程序代码改动后需停止并重新启动。

## 4. 配置小智接入点

安装脚本会自动把 `.env.example` 复制为 `.env`（已有 `.env` 时保留原配置）。编辑：

```powershell
notepad '.\.env'
```

将占位内容替换为 **目标小智智能体** 官网提供的完整接入链接：

```text
MCP_ENDPOINT=wss://api.xiaozhi.me/mcp/?token=这里粘贴完整令牌
```

保留整条链接，不要加 Markdown 的反斜杠，不要把 `wss://` 写成 `wss\://`。每个智能体的链接不同：若要继续让原来的小智设备调用组员电脑的数据库，应使用该设备绑定的那个智能体的接入点；若组员使用自己的设备和智能体，则填他自己的接入点。不要把配置好的 `.env` 上传公共仓库。

如果当前窗口已有 `MCP_ENDPOINT` 环境变量，它会优先于 `.env`，可先清除再启动：

```powershell
Remove-Item Env:MCP_ENDPOINT -ErrorAction SilentlyContinue
```

迁移到组员电脑时，建议先停止原电脑上同一智能体的寻物服务，防止云端存在同名工具却分别查询不同数据库。不要把原电脑的进程记录、日志或 `.venv` 复制进来。

## 5. 先检查兼容性

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\check.ps1'
```

检查内容：Python 和固定依赖版本、实际使用的 MCP API、数据库只读访问、`objects` 表及九个查询字段、当前记录状态、遮挡 JSON、同类重复记录、默认列表及完整记忆列表大小、接入链接语法。通过时显示 `READY`。

该检查不会连接云端，链接格式通过不等于令牌有效；真正连通需看启动后的新日志。

数据库兼容条件：

- `objects` 表包含 `object_id, class_name, state, position, last_position, last_seen, occluded_by, confidence, state_reason`；B 额外维护的框坐标、计数器不影响查询。
- 状态使用大写 `VISIBLE / OCCLUDED / LOST`，位置使用原接口枚举，如 `CENTER_RIGHT`。不要直接存 Python 的 `ObjectStatus.OCCLUDED` 表达式。
- `occluded_by` 为 SQL NULL 或可解析的 JSON 文本，例如 `{"object_id":"book_01","class_name":"book"}`。
- OCCLUDED、LOST 的 `position` 为 SQL NULL；LOST 的 `occluded_by` 为 SQL NULL。每个类别只有一条当前记录。
- 查询读取 B 已提交的最新状态。B 必须提交事务；若写锁长期占用，会报数据库读取错误。
- WAL 模式下直接指向 B 的原库，保持其 `.db-wal`、`.db-shm` 文件在原处。不要只复制活跃的 `.db` 文件形成过期或不一致快照。当前用户需拥有库及其目录的相应访问权限，SQLite 可能需要访问 WAL/SHM；本工具不执行数据写入 SQL。
- 新的英文类别无需改程序；想接受更多中文类别输入时，可在 `class_aliases` 中追加映射，右侧必须使用 B 实际输出的规范英文名称。
- 程序原样保留 `last_seen`，不会把示例的相对时间换算为现实日期。

若实际实时库与此前样例结构不同，检查会报错，需要对照 B/C 接口调整；仅修改文件后缀或路径无法转换表结构。

## 6. 后台启动（推荐）

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\start-desk.ps1' -Background
```

启动前会自动执行相同的兼容性检查。看到 `Desk MCP started` 表示进程已启动；连接情况看下面的日志。后台运行后可关闭这个命令窗口，但电脑关机、休眠、断网会影响服务。此包不设置开机自启动。

## 7. 实时查看日志

```powershell
Get-Content -LiteralPath '.\.runtime\desk.stderr.log' -Tail 40 -Wait -Encoding utf8
```

按 Ctrl+C 仅退出日志查看，不停止后台服务。去掉 `-Wait` 则只查看最近 40 行。

- `Successfully connected to WebSocket server`：本次连接成功。
- `ListToolsRequest`：云端发现工具。
- `PingRequest`：收到云端心跳。
- `CallToolRequest`，随后出现 `find_object` 或 `list_objects`：实际触发工具，后面可看到查询参数与结果。
- 只有 `Connecting` 或反复重试不能认为连接成功。若重现 `recv_messages` 异常，应结合它前面的网络异常判断，检查代理、防火墙、网络和令牌，不要认为更换数据库路径能够解决连接问题。

每次后台启动会重新生成当前日志；若需保留旧日志，请先停止服务并自行备份 `.runtime` 中的日志文件。前台运行方式不向这份后台日志写入。

## 8. 查看状态、停止、重启

查看后台进程及最近日志：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\status.ps1'
```

`RUNNING` 代表受管理的后台进程存在，仍需结合日志确认云端连接。前台手动启动的服务不计入此状态。

停止后台服务：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\stop-desk.ps1'
```

成功停止后，再运行第 6 步启动命令即为重启。不要在服务运行中移动整个文件夹；需要移动时先停止，在新目录重新运行 setup 创建环境。

如果想在窗口中直接运行并看输出，确保后台服务已停止，然后执行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File '.\start-desk.ps1'
```

前台模式需要保持窗口打开；Ctrl+C 会结束这次前台服务。

## 9. 语音验收

结束旧语音会话，重新开始并询问：

1. “我的钥匙在哪里？”——调用 `find_object`。
2. “桌面上有哪些东西？”——调用默认 `list_objects`，区分直接可见与可能被遮挡。
3. “直接能看见哪些东西？”——只报 VISIBLE。

小智官网角色设置可使用包内 `XIAOZHI_ROLE_PROMPT.md`。若旧角色明确要求“桌面列表默认只返回可见物品”，应替换该旧规则。

原先官方教程提到的工具返回长度通常为 1024 字节。检查脚本会报告当前返回大小；真实库物品较多时可能超过该参考值，需要实测小智云端能否完整接收。当前程序不静默丢弃记录或截断列表。

## 10. 可选本地回归测试

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

共 23 项测试：17 项原有查询/MCP 行为测试，加上 6 项部署预检测试。它们使用演示库的临时副本，不会修改配置中指向的实时数据库。测试会故意构造数据库不可读等情况；最后 `OK` 表示验证通过。网络受限时首次依赖安装可能失败，修复网络后可重复执行 setup；不要复制别人的虚拟环境替代安装。
