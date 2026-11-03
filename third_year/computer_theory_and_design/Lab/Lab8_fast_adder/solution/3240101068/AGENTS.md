# Lab8 快速加法器实验 — Codex 项目上下文

## 1. 项目目标

使用 **Vivado 2017.4** 和 **ModelSim SE-64 2020.4（Windows）** 完成《Lab8 快速加法器的设计》：

1. **4 位先行进位加法器（CLA）**：Verilog HDL 设计及功能仿真。
2. **32 位进位选择加法器（CSLA）**：采用 8 个 4 位分块，最低分块使用 CLA，后面 7 个分块分别预计算输入进位 0/1 的结果，再使用 MUX 选择；完成功能仿真、综合、布局布线及布局布线后时序仿真。
3. **四级流水线 32 位加法器**：每级负责 8 位加法，保存部分和、进位及尚未计算的操作数；完成功能仿真与布局布线后时序仿真。

**最重要的实验约束：老师提供的所有 Testbench（TB）文件必须原样使用，不允许修改其内容。** 如 TB 与设计端口不一致，应修改/封装设计模块，而不是修改 TB。`full_adder_tb.v`、`complement_adder_tb.v` 也已提供，但当前 Lab8 指导书的必做项是上述三部分，不应自行扩大实验范围。

## 2. 本机环境和工程位置

- 操作系统：Windows。
- Vivado：`2017.4`；安装目录曾在日志中出现 `D:/xilinx/Vivado/2017.4`。
- ModelSim：`D:/tool/MODELSIM/win64`，版本 `SE-64 2020.4`。
- VS Code 命令：`C:/Users/21747/AppData/Local/Programs/Microsoft VS Code/bin/code.cmd`；GUI 程序通常位于上级目录的 `Code.exe`，使用前核实。
- Vivado 工程文件：`C:/Users/21747/.Xilinx/Lab8_fast_adder/Lab8_fast_adder.xpr`。
- Sources 根目录：`C:/Users/21747/.Xilinx/Lab8_fast_adder/Lab8_fast_adder.srcs`。
- 设计文件通常在：`sources_1/new/`。
- TB 文件通常在：`sim_1/new/`；以 Vivado 的 `get_files` 实际返回路径为准。
- FPGA 目标器件：`xc7k70tfbv676-1`（Kintex-7）。
- ModelSim 预编译基础库：`D:/tool/Xilinx_simlib/modelsim_fixed`。

**路径要求：** 之前 Vivado 引用老师位于 D 盘中文目录的 TB 文件时，路径传给 ModelSim 后发生乱码，`vlog-7` 无法打开文件，仿真启动等待超过 2 小时。已确认处理方式：将老师提供的 TB **原样复制**到工程内的纯英文/ASCII 路径，删除 Vivado 中旧的中文路径引用，重新添加新路径引用。不可修改 TB 文件内容。

## 3. 文件与模块结构

已使用或计划使用的设计模块：

| 设计文件 | 模块 | 作用 |
| --- | --- | --- |
| `cla_4bit.v` | `cla_4bit` | 最初已验证的 4 位先行进位逻辑；保留原名称与接口 |
| `adder_4bits.v` | `adder_4bits` | 给老师的 4 位 TB 提供接口适配，内部实例化 `cla_4bit` |
| `mux2.v` | `mux2` | 参数化二选一多路选择器；CSLA 中每组选择 5 位结果（4 位和 + 1 位进位） |
| `carry_select_32bit.v` | `carry_select_32bit` | 32 位 CSLA 原设计顶层，实例化 15 个 `cla_4bit` 和 7 个 5 位 MUX（RTL 描述实例数量） |
| `adder_32bits.v` | `adder_32bits` | 给老师的 32 位 TB 提供接口适配，内部实例化 `carry_select_32bit` |
| `pipeline_adder.v` | `pipeline_adder` | 第三部分四级流水线 32 位加法器，当前需重点完成/验证 |

老师提供的 TB：

- `adder_4bits_tb.v`：实例化 `adder_4bits`。
- `adder_32bits_tb.v`：实例化 `adder_32bits`。
- `pipeline_adder_tb.v`：实例化 `pipeline_adder`。
- `full_adder_tb.v`、`complement_adder_tb.v`：其他配套测试文件，暂不视为 Lab8 必做。

老师 TB 的典型接口（大小写必须严格一致）：

```verilog
module adder_4bits(input [3:0] a, b, input ci,
                   output [3:0] s, output co);
module adder_32bits(input [31:0] a, b, input ci,
                    output [31:0] s, output co);
module pipeline_adder(input clk, input [31:0] a, b, input ci,
                      output [31:0] s, output co);
```

这些仅是接口示意，不应机械替换现有完整代码。**以老师原始 TB 的真实实例化端口为最终依据**；如发现不一致，先阅读 TB 再修正设计源文件。`pipeline_adder_tb.v` 没有复位端口，当前设计不应额外依赖必须由 TB 驱动的复位。

## 4. 已完成工作和验证证据

### 第一部分：4 位 CLA

- `cla_4bit` 明确实现生成信号 `G=A&B`、传播信号 `P=A^B` 和展开的先行进位公式。
- 早期自编 TB：512 组穷举 RTL 功能仿真全部通过。
- **后来按用户要求改用老师提供的 `adder_4bits_tb.v` 重新仿真**：10 组输入的波形已逐项核对，功能正确。
- 老师 TB 功能仿真截图已保存于先前 ChatGPT 会话中；Codex 本地运行时应在文件系统中自行确认截图是否已保存。

### 第二部分：32 位 CSLA

- 结构要求：8 × 4 位分块；最低 4 位直接用 `cla_4bit`；其余 7 块分别计算假设输入进位 0 和 1 的结果，由 `mux2` 决定最终 4 位和及进位。
- 早期自编 TB：1013 组 RTL 功能测试通过；后来也曾用 100 ns 等待时间的自编 TB 完成 1013 组 SDF 时序测试。**这些旧 TB 不是最终交付用的老师 TB。**
- **用老师的 `adder_32bits_tb.v` 已重新完成 RTL 功能仿真**，显示的 10 组输入输出正确。
- Vivado 综合和 Implementation 已完成；使用器件 `xc7k70tfbv676-1`。
- **用老师的 `adder_32bits_tb.v` 已完成 Post-Implementation Timing Simulation**：日志含 `Loading work.adder_32bits_tb`、`Loading work.adder_32bits`、`SDF Backannotation Successfully Completed`；在 `1 us` 执行老师 TB 的 `$stop`，这属于正常暂停。
- 老师 TB 最后一组测试 `a=FFFFFFF0, b=0000000F, ci=1`，稳定输出 `s=00000000, co=1`，正确的 33 位和为 `100000000`（十六进制）。
- 本组输入在 `900000 ps` 变化；波形游标标在 `911319 ps`，相差 **11319 ps = 11.319 ns**。这是对该特定输入转换的**观察/游标估计**；只有确认游标精确吸附在最后一次输出跳变沿时才视为精确测量；**不能称为全电路最大传播延迟**。
- 已获得老师 TB 的完整时序波形、局部毛刺/延迟波形、游标测量截图；Codex 不应假设截图已位于某个特定本地路径。

### 当前进度

**第一、二部分的必做功能和时序仿真已完成，当前准备开始第三部分四级流水线加法器。**

## 5. 第三部分 `pipeline_adder.v` 的实现方向

老师的 TB 使用模块 `pipeline_adder`，接口为 `clk, a[31:0], b[31:0], ci, s[31:0], co`。不得修改老师的 TB。

已有讨论的四级实现思路（具体文件内容须先在工程中检查）：

- Stage 1：计算 `a[7:0]+b[7:0]+ci`，寄存低 8 位和、进位以及高 24 位输入。
- Stage 2：计算下一 8 位与 Stage 1 进位，寄存低 16 位和、新进位以及剩余高 16 位。
- Stage 3：计算再下一 8 位，寄存低 24 位和、新进位以及最高 8 位。
- Stage 4：计算最高 8 位，寄存完整的 `s[31:0]` 和 `co`。
- 在 `always @(posedge clk)` 中使用**非阻塞赋值 `<=`**，防止不同输入的数据在同一仿真沿被错误混合。
- 每个 8 位加法临时结果使用 9 位，保留进位。
- 不设置额外必需的 `rst` 输入（老师 TB 未连接）。前几拍输出可能为 `X`，待流水线填满后检查。
- 该实现是四级计算并在各级末尾寄存；指导书图 5.7 画出包含输入寄存器的 **5 个寄存器边界**。若课程要求框图逐级一致，应在保持老师 TB 不变的条件下先对比目标输出时刻，再决定是否必须调整输入寄存器组织，**不要擅自修改已经验证的 TB**。
- 老师的 TB 时钟周期据之前核对为 **100 ns**；之前讨论的第一组非零输入在约 45 ns 施加，若于 50 ns 上升沿采样，当前四级计算实现将于 350 ns 上升沿后给出相应结果。实际以源 TB 中时钟和激励时序为准。

## 6. 下一步执行顺序

1. 在本地读取老师的 **原始 `pipeline_adder_tb.v`**，核对模块实例名称、端口、位宽、时钟、激励时刻和 `$stop` 行为。
2. 检查现有 `pipeline_adder.v`；若尚未创建，则按第 5 节实现；不要改老师 TB。
3. 在 Vivado 中把 `pipeline_adder` 设为 Design Top、`pipeline_adder_tb` 设为 Simulation Top。
4. 在 ModelSim 中编译设计和老师 TB，完成功能仿真；通过波形按时钟沿核对输出数值与对齐关系。老师 TB 不一定输出 `PASS`，不可把 `$stop` 当成错误。
5. 在 Vivado 中添加针对 `clk` 的 XDC 时钟约束（若使用老师 TB 的 100 ns 时钟，可先以 100 ns 作为验证约束；欲分析最高频率需另行做时序收敛，不要把 TB 周期视为最高频率）。综合、Implementation，记录 LUT/FF、关键路径、WNS 等。
6. 使用已编译的 ModelSim Xilinx 基础库运行 Post-Implementation Timing Simulation，核对 SDF 反标注日志及波形，截图保存。
7. 实验报告比较流水线与 CSLA 的资源使用、吞吐率、延迟含义，并说明同步/组合电路直接比较时的条件差异。

## 7. 实用命令与踩坑记录

Vivado Tcl Console：

```tcl
get_files *pipeline_adder_tb.v
get_property top [get_filesets sources_1]
get_property top [get_filesets sim_1]
# 如需设置仿真顶层：
set_property top pipeline_adder_tb [get_filesets sim_1]
update_compile_order -fileset sim_1
```

ModelSim（根据 TB 实际路径调整）：

```tcl
cd C:/Users/21747/.Xilinx/Lab8_fast_adder/Lab8_fast_adder.srcs
quit -sim
vlog sources_1/new/pipeline_adder.v
vlog sim_1/new/pipeline_adder_tb.v
vsim -voptargs=+acc work.pipeline_adder_tb
add wave -r sim:/pipeline_adder_tb/*
run 800ns
wave zoom range 0ns 800ns
```

- 若 `vlog-7 Failed to open design unit file`：先查 TB 实际路径（`get_files`），尤其留意中文路径乱码。
- 若 `vopt-13130 Failed to find design unit`：通常是前面的 `vlog` 未成功编译该 TB。
- 若 ModelSim 在 `$stop` 处显示 Break：属于老师 TB 正常暂停。
- 旧版 Vivado 2017.4 编译 ModelSim 2020.4 仿真库时会因 `-novopt` 产生 `vlog-12110` / `vcom-12110`，已通过 `config_compile_simlib` 删除 UNISIM/SIMPRIM 的 `-novopt` 选项，基础库编译成功；SecureIP 因同类问题仍可能失败，当前普通加法器仿真未证实需要 SecureIP。
- ModelSim 曾提示 `vsim-12123`（旧 PLI 接口弃用），但 SDF 可以完成反标注。不要忽略新的致命错误。
- 老师 TB 可能没有自动断言：功能正确必须凭计算和波形核对。
- 时序仿真的传播延迟针对具体输入转换，不能直接称为最大传播延迟。

## 8. Codex 的工作规则

1. **先读取工程实际文件和老师 TB，再编辑任何源代码；不得凭此上下文文件假定磁盘内容完全一致。**
2. **不得修改老师提供的任何 `*_tb.v` 文件内容**。如需测试更全面，可建议额外的可选测试方法，但不要把自写 TB 冒充老师指定 TB 或替换最终截图。
3. 优先保持已经验证过的 `cla_4bit`、`carry_select_32bit`、`mux2` 原有逻辑；为适配老师接口优先使用包装模块。
4. 任何 Vivado 综合顶层/Simulation 顶层更换后，都要核对来源文件与仿真日志，不允许把旧顶层的截图作为新实验结果。
5. 修改 RTL 后，先进行编译和功能验证，再综合/Implementation，最后 SDF 时序仿真。
6. 不要宣称已运行测试、已截图、已验证最高频率或已修改本地文件，除非真实执行并取得证据。
7. 回答和实验说明使用中文，术语准确，解释公式、信号与时序对应关系，尤其注意延迟（latency）与吞吐率（throughput）的区分。
