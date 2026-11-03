# 小智 ESP32-S3 纯语音对话

## 范围与当前状态

目标：面包板 ESP32-S3 通过网络接入小智官方云端，完成语音对话。没有数据库、物品检测、寻物 MCP 工具或电脑音频转发服务。电脑用于下载、烧录、查看日志，正常聊天不需要持续运行本目录的 Python 程序。

语音主程序使用 firmware-source 中的小智官方 C++ 固件，不把 Python 辅助工具当作硬件语音程序。官方固件自身可能包含设备控制 MCP，这不等于需要部署额外 MCP 服务器。

已检查参考目录 DeskFinder-MCP-20261020：它是数据库工具与 MCP 转发程序，未包含 ESP32 固件或接线说明，所以不能据此确认你的实际接线。板卡暂按官方 bread-compact-wifi 定义，接线、OLED 类型、Flash/PSRAM 容量仍需要现场确认。尚未完成实物烧录、配网、账号绑定或语音验收。

## 1. 硬件核对

除 ESP32-S3 外还需要兼容的数字麦克风、I2S 功放和扬声器。普通裸开发板本身通常不包含完整音频输入输出。以下是官方 bread-compact-wifi/config.h 的信号配置，不是对你手头接线的测量结果。电源、模块工作电压和功放扬声器规格请以实际模块资料为准，断电后接线并共地。

| 信号 | ESP32-S3 GPIO |
| --- | --- |
| I2S 麦克风 WS | 4 |
| I2S 麦克风 SCK | 5 |
| I2S 麦克风数据输出接到主控 DIN | 6 |
| 主控音频 DOUT 接到功放 DIN | 7 |
| 功放 BCLK | 15 |
| 功放 LRCK/LRC | 16 |
| OLED SDA | 41 |
| OLED SCL | 42 |
| BOOT 按键 | 0 |

麦克风 L/R 声道选择、功放 SD/增益端的接法需要核对具体模块，不能悬空照搬不明接线图。官方此板卡配置要求选择 OLED 类型；不能把无屏设备直接当作相同硬件。128×32 SSD1306 与 128×64 SSD1306 使用不同发布变体，SH1106 不应冒充 SSD1306。

## 2. 安装电脑辅助环境

PowerShell 进入本目录，执行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\setup.ps1
.\.venv\Scripts\python.exe voice.py ports
```

使用 Python 3.10 或以上版本。安装脚本只创建本目录虚拟环境，不修改系统脚本策略。使用 USB 数据线连接板子；若没有 COM 端口，检查线缆、板子 USB 插口和对应 USB 转串口驱动。

## 3. 下载与硬件匹配的官方发布固件

```powershell
.\.venv\Scripts\python.exe voice.py fetch
```

命令查询官方最新 Release 并列出 bread-compact-wifi 相关资源。先核对屏幕与接线，再把输出的真实版本和完整资源名填入下列命令；VERSION、EXACT_ASSET_NAME.zip 都是占位符，不可直接照抄。

```powershell
.\.venv\Scripts\python.exe voice.py fetch --tag VERSION --asset EXACT_ASSET_NAME.zip
```

下载保存在 firmware/版本/ 下，并记录来源与 SHA256。如果 GitHub 提供摘要则校验；否则本地 SHA256 仅供记录，不能视为独立来源校验。脚本列出 ZIP 内容但不自动解压或烧录。

使用系统解压功能打开下载包。优先按对应 Release 的说明烧录。只有发布说明明确为合并固件、从 0x0 写入时，才能用下面的辅助命令；不能把单独应用程序 xiaozhi.bin 或任意 .bin 当作合并镜像。

```powershell
.\.venv\Scripts\python.exe voice.py flash --port COM5 --image '实际路径\merged-binary.bin' --merged
```

上面只预览。核对 COM 端口和镜像后，在末尾增加 --execute 才实际写入。写入会覆盖设备相应区域，现有固件可能被替换。本次创建项目没有执行烧录。若无法进入下载模式，按开发板说明使用 BOOT/RESET；不要在串口监视器占用端口时烧录。失败可尝试 --baud 115200。

多文件固件必须使用包内给出的地址表和官方工具，不能用本脚本逐个猜地址写入。也可以按官方新手教程使用网页/图形烧录方式，不必安装 ESP-IDF。

## 4. 配网和云端绑定

1. 烧录完成后复位或重新上电，按该版本设备语音/屏幕提示进入配网。
2. 通过设备提示的热点网页或 BluFi 流程填写网络。热点名称、页面地址以设备显示为准，不固定猜测。ESP32-S3 的 Wi-Fi 使用 2.4 GHz，校园网网页认证可能无法直接使用，可先用兼容的手机热点排查。
3. 登录 https://xiaozhi.me/ ，创建或选择智能体，按控制台和设备提示完成验证码绑定。验证码和账号操作需要本人完成，不要把密码写入代码。
4. 在控制台配置当前可用的语音/模型选项，把 XIAOZHI_ROLE_PROMPT.txt 的内容作为角色提示词。可用模型、额度及界面以控制台实时显示为准。
5. 使用固件配置的唤醒词或对话按键开始对话；具体按键行为以该固件版本为准。

无需填写 MCP_ENDPOINT，也无需启动 desk_mcp.py 或 mcp_pipe.py。ASR/LLM/TTS 或实时语音模型由云端链路提供，本地不放云端 API 密钥。如果以后需要指定官方平台未提供的第三方模型，再另行考虑兼容服务端。

## 5. 串口排查和验收

```powershell
.\.venv\Scripts\python.exe voice.py monitor --port COM5
```

默认 115200 波特率，Ctrl+C 退出。输出只显示在本机终端，不自动保存日志；分享前检查是否含网络或账号信息。

验收必须在硬件上执行，Python 脚本通过不代表语音链路通过：

- 能连网并完成设备绑定。
- 说“你好，请用一句话介绍自己”，能听到对应回答。
- 继续问“把刚才的回答再简短一点”，能验证同一轮会话的上下文。
- 断开电脑辅助脚本后仍能对话，确认设备直接连接云端。
- 重新上电后可恢复网络与对话。

无声音先核对功放供电、静音脚、扬声器及三条 I2S 输出信号；听不见用户先核对麦克风供电、声道选择和三条输入信号；能联网但不能聊则核对绑定、智能体设置和云端报错。不要把这些问题归因于数据库或 MCP。

## 6. 修改和编译固件

firmware-source 是上游源码，SOURCE_REVISION.txt 记录实际下载提交；其许可证保留在源码目录。当前 main 的官方文档要求 ESP-IDF >=6.0.1，推荐 release/v6.1 分支。固定旧 Release 时须遵循该版本自己的 SDK 要求，不混用最新版说明。

在已安装并启用匹配版本 SDK 的 ESP-IDF PowerShell 中进入 firmware-source：

```powershell
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p COM5 flash monitor
```

在 menuconfig 的板卡选项中选择 bread-compact-wifi，并按实际 OLED、Flash/PSRAM 规格核对所有选项。接线常量位于 main/boards/bread-compact-wifi/config.h。未确认硬件前不预设 Flash/PSRAM 参数。编译流程在本次交付中未运行，不能宣称产出了适配实物的二进制。

若未附源码，先选定官方 Release/tag 或提交，再执行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\get-source.ps1 -Revision '实际tag或提交'
```

## 来源（核对日期：2026-10-26）

- 官方项目、语音能力、接入和 SDK 要求：https://github.com/78/xiaozhi-esp32/blob/main/README_zh.md
- 面包板 GPIO 定义：https://github.com/78/xiaozhi-esp32/blob/main/main/boards/bread-compact-wifi/config.h
- 两种 OLED 发布配置：https://github.com/78/xiaozhi-esp32/blob/main/main/boards/bread-compact-wifi/config.json
- 官方发布固件：https://github.com/78/xiaozhi-esp32/releases
- 官方 README 链接的新手烧录教程：https://ccnphfhqs21z.feishu.cn/wiki/Zpz4wXBtdimBrLk25WdcXzxcnNS
- 控制台：https://xiaozhi.me/

本地参考：../DeskFinder-MCP-20261020/DeskFinder-MCP/README_组员运行说明.md 与 mcp_pipe.py（只用于核对职责边界，未复制数据库及接入令牌）。
