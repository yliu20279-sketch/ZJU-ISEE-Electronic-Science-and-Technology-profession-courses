#!/bin/bash
# ================= 1. 清理环境 =================
echo "🚀 开始清理旧的仿真环境..."
rm -f agent_run.log
rm -f sim_data.csv
# 修改清理规则，匹配 Python 脚本实际生成的目录名
rm -rf run_agent_* echo "✅ 环境清理完毕。"

# ================= 2. 设置 GPGPU-Sim 环境变量 =================
echo "🛠️  正在加载 GPGPU-Sim 环境变量..."

# 假设 GPGPU-Sim 的根目录在用户的 home 目录下
GPGPU_SIM_ROOT="$HOME/gpgpusim/gpgpu-sim_distribution-dev"

if [ -f "$GPGPU_SIM_ROOT/setup_environment" ]; then
    source "$GPGPU_SIM_ROOT/setup_environment" > /dev/null 2>&1
    if [ -z "$LD_LIBRARY_PATH" ]; then
        echo "❌ 错误：环境变量 LD_LIBRARY_PATH 未被设置！"
        echo "   请检查 setup_environment 脚本是否能独立成功运行。"
        exit 1
    else
        echo "✅ GPGPU-Sim 环境变量加载成功。"
    fi
else
    echo "❌ 错误：在 $GPGPU_SIM_ROOT 中未找到 setup_environment 脚本！"
    echo "   请根据您的实际路径修改本脚本中的 GPGPU_SIM_ROOT 变量。"
    exit 1
fi

# ================= 3. 启动 Agent 仿真任务 =================
echo "🤖 正在启动 Agent DSE 仿真任务..."
echo "   所有纯文本输出将被重定向到 agent_run.log 文件中。"
echo "   加载动画将在屏幕实时显示。"

# 加入 -u 强制实时输出，并确保调用的是正确的 Python 脚本
python3 -u main.py | tee agent_run.log

echo "🏁 仿真任务已退出。"