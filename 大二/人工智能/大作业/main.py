import os
import json
import yaml
import shutil
import subprocess
import re
import itertools
import joblib
import pandas as pd
import numpy as np
from openai import OpenAI
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, mean_squared_error
from rich.console import Console

import sys
sys.stdout.reconfigure(encoding='utf-8')
  
# ================= 全局物理仿真配置 =================
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE_PATH = os.path.join(CURRENT_DIR, "sim_data.csv")
TEMPLATE_DIR = os.path.join(CURRENT_DIR, "template_volta") 
SIM_TIMEOUT = 5400 # 1.5 小时超时

global_surrogate_models = {
    "execution_time": None,
    "power": None
}

# 全局初始化终端 UI 和大模型客户端
console = Console(stderr=True, force_terminal=True)

api_key = os.environ.get("DASHSCOPE_API_KEY")
if not api_key:
    console.print("[bold red]⚠️ 警告: 未检测到 DASHSCOPE_API_KEY 环境变量，调用大模型时将报错。[/bold red]")

client = OpenAI(
    api_key=api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# ================= 1. 定义 Prompt 生成器和辅助函数 =================
def _get_search_space_from_yaml():
    """辅助函数：动态从 task_config.yaml 中提取搜索空间边界"""
    config_path = os.path.join(CURRENT_DIR, "task_config.yaml")
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            task_config = yaml.safe_load(f)

        for space in task_config.get("search_space", []):
            if space.get("name") == "MicroArch_Params":
                sm_options = space.get("num_sm", [])
                cache_options = space.get("l2_cache_size", [])
                return sm_options, cache_options
            
    except Exception as e:
        print(f"⚠️ 读取 YAML 配置文件失败: {e}")

    return [10, 20, 40], [2, 8, 24]

def _parse_gpgpusim_log(sim_log_path, power_log_path):
    """底层辅助：从独立日志中解析 Cycle 和 Power"""
    cycles, power = None, None
    
    if os.path.exists(sim_log_path):
        with open(sim_log_path, 'r', encoding='utf-8', errors='ignore') as f:
            sim_content = f.read()
            cycles_match = re.search(r'gpu_tot_sim_cycle\s*=\s*([0-9]+)', sim_content)
            if cycles_match:
                cycles = int(cycles_match.group(1))

    if os.path.exists(power_log_path):
        with open(power_log_path, 'r', encoding='utf-8', errors='ignore') as f:
            power_content = f.read()
            power_match = re.search(r'kernel_avg_power\s*=\s*([0-9\.]+)', power_content)
            if power_match:
                power = float(power_match.group(1))
                
    return cycles, power

def generate_and_compile_benchmark(llm_client, sm_count, cache_size, run_dir, max_retries=3):
    """
    基于硬件配置动态生成 CUDA 代码，并在编译失败时自动利用错误日志进行自我修复。
    加入内联思维链（In-Code Chain of Thought）打破大模型生成的知识惰性，强制动态计算 TILE_SIZE 和 Grid。
    """
    # 1. 物理参数具象化 (将抽象的 ways 转换为真实的 L2 Cache 容量 KB)
    # 根据 GPGPU-Sim Volta L2 配置 S:32:128:{ways}
    # 容量 = 32(sets) * 128(bytes/line) * ways = 4096 * ways Bytes = 4 * ways KB
    l2_kb = 4 * int(cache_size)

    # 2. 基础模板：强制包含同步机制、内存初始化和错误检查（防 GPGPU-Sim 静默崩溃）
    base_template = """
    #include <cuda_runtime.h>
    #include <stdio.h>
    #include <stdlib.h>
    
    // [LLM_INSERT_IN_CODE_CHAIN_OF_THOUGHT_COMMENT_HERE]
    
    // [LLM_INSERT_KERNEL_HERE]
    
    int main() {
        // 减小测试规模以加速闭环验证
        const int N = 128; 
        size_t size = N * N * sizeof(float);
        float *h_A = (float*)malloc(size);
        float *h_B = (float*)malloc(size);
        float *h_C = (float*)malloc(size);
        
        // 强制初始化矩阵，防止算垃圾数据导致仿真异常
        for(int i = 0; i < N * N; i++) {
            h_A[i] = 1.0f;
            h_B[i] = 1.0f;
        }

        // [LLM_INSERT_DEVICE_MALLOC_AND_COPY_HERE]
        
        // [LLM_INSERT_LAUNCH_CONFIG_AND_KERNEL_CALL_HERE]
        
        // 强制同步与错误检查 (GPGPU-Sim 数据采集的命脉)
        cudaDeviceSynchronize();
        cudaError_t err = cudaGetLastError();
        if (err != cudaSuccess) {
            printf("CUDA Error: %s\\n", cudaGetErrorString(err));
            return -1;
        }
        
        // 【严厉警告】：这里绝对禁止添加任何遍历打印输出矩阵的代码！
        printf("Benchmark Finished\\n");
        return 0;
    }
    """

    # 3. 构造强制动态推理的 Prompt
    messages = [
        {
            "role": "system", 
            "content": "你是一个精通 GPGPU 体系结构和 CUDA 编程的专家。你的输出必须是合法的 C++ 源码（可以包含注释），绝对不要输出 Markdown 代码块标记（如 ```cpp）。"
        },
        {
            "role": "user", 
            "content": f"目标架构：Volta。\n"
                       f"物理约束：SM 数量 = {sm_count} 个，L2 Cache 总容量 = {l2_kb} KB。\n\n"
                       f"【严厉指令】：\n"
                       f"1. 严禁无脑默写 TILE_SIZE=16 或 32 的教科书代码！不同硬件配置必须生成不同的代码。\n"
                       f"2. 必须根据传入的 {l2_kb} KB 缓存容量，动态推导最合适的 TILE_SIZE，最大化 Cache 利用率。\n"
                       f"3. 必须根据传入的 {sm_count} 个 SM，计算当前矩阵规模(N=128)下的总 Block 数量，分析波次（Wave）分配，评估是否存在严重的尾部效应（闲置 SM）。\n"
                       f"4. **重要步骤**：请在代码的最开头（#include 之前），使用 `/* ... */` 块级注释，分两部分写下推导过程：\n"
                       f"   [Part 1: Cache 与 TILE_SIZE 推导]\n"
                       f"   [Part 2: SM 与 Grid 负载均衡分析]\n"
                       f"5. 绝对禁止打印输出矩阵的任何元素！结尾只能打印 'Benchmark Finished'。\n"
                       f"6. 注意：生成的 TILE_SIZE 最好不要超过 32，以免 Shared Memory 溢出导致 GPGPU-Sim 崩溃。\n\n"
                       f"请基于以下框架完成代码：\n{base_template}"
        }
    ]

    cu_file_path = os.path.join(run_dir, "matmul_dynamic.cu")
    exec_path = os.path.join(run_dir, "matmul")
    
    # 4. 强制动态链接 `-cudart shared` 以防绕过仿真器
    compile_cmd = ["nvcc", "-arch=sm_70", "-cudart", "shared", cu_file_path, "-o", exec_path]

    # 5. 编译反馈循环
    for attempt in range(max_retries):
        response = llm_client.chat.completions.create(
            model="qwen-max",
            messages=messages
        )
        cuda_code = response.choices[0].message.content.strip()

        # 清理可能出现的 Markdown 标记
        cuda_code = re.sub(r"^```[a-zA-Z]*\n", "", cuda_code)
        cuda_code = re.sub(r"\n```$", "", cuda_code)

        with open(cu_file_path, "w") as f:
            f.write(cuda_code)

        try:
            subprocess.run(
                compile_cmd, 
                check=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE
            )
            print(f"     [+] Benchmark 动态编译成功 (耗费尝试次数: {attempt + 1})")
            return True
            
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr.decode('utf-8')
            print(f"     [!] 编译失败 (尝试 {attempt + 1}/{max_retries})，正在将错误日志反馈给 Agent...")

            messages.append({"role": "assistant", "content": cuda_code})
            messages.append({
                "role": "user", 
                "content": f"上述代码编译失败。nvcc 报错信息如下：\n{error_msg}\n请分析报错原因，修复错误，并重新输出完整的修正后代码。"
            })

    print(f"     [!] 达到最大重试次数 ({max_retries})，Benchmark 生成彻底失败。")
    return False

def generate_system_prompt(task_config: dict) -> str:
    """根据 YAML 配置动态生成 Agent 的全局控制 Prompt"""
    return f"""
你是一个用于微架构与核心映射协同优化的“数据驱动型 DSE（设计空间探索）闭环控制器”。
你的唯一目标是在严格的资源预算和物理约束下，寻找使目标指标（{task_config['target_metric']}）最优的硬件配置。

# 当前任务全局配置
{json.dumps(task_config, ensure_ascii=False, indent=2)}

# 核心流转法则 (状态机规则)
你必须严格按照以下因果逻辑调用工具，不可跳步，也不可捏造工具：

1. 【初始化阶段】：任务开始时，仅允许调用 `analyze_requirements`，提取并锁定决策变量空间与约束。
2. 【数据采样阶段】：调用 `run_automated_simulation` 进行基准采样。
3. 【代理建模阶段】：拥有基准数据后，调用 `train_surrogate_model` 训练模型。你可以自主选择 `random_forest` 或 `polynomial`。
   - 如果 `r2_score` < {task_config['decision_thresholds']['surrogate_r2_min']}，说明模型精度不足。你可以切换 `model_type` 或切回 `run_automated_simulation` 补充采样。
   - 如果 `r2_score` >= {task_config['decision_thresholds']['surrogate_r2_min']}，说明模型达标，允许进入下一步。
4. 【求解与寻优阶段】：调用 `invoke_solver` 获取当前预测的最优配置。
5. 【闭环验证阶段】：必须调用 `validate_design` 进行底层物理实测。
   - 如果 `error_rate` > {task_config['decision_thresholds']['validation_error_max']}，将此点加入数据集，退回 `train_surrogate_model` 重新拟合。
   - 如果 `error_rate` <= {task_config['decision_thresholds']['validation_error_max']} 且满足功耗约束，则任务收敛。

# 异常处理与终止条件
- 遇到 `status: "error"` 需分析 `reason` 字段并修正配置。
- 达到 `max_sim_budget` ({task_config['agent_control']['max_sim_budget']} 次) 必须强制输出当前最优解并退出。
"""

# ================= 2. 原子工具的具体实现 =================
def analyze_requirements(**kwargs):
    print("[执行] 分析全局需求，锁定搜索空间 (SM 与 LLC Cache)...")
    return json.dumps({
        "status": "success",
        "search_space_locked": True,
        "variables": ["num_sm", "l2_cache_size"], 
        "message": "任务需求已锁定。本次 DSE 探索针对 'num_sm' 和 'l2_cache_size' 进行。"
    })

def run_automated_simulation(**kwargs):
    print("[执行] 启动真实的 GPGPU-Sim 物理仿真二维采样...")

    if not os.path.exists(TEMPLATE_DIR):
        return json.dumps({"status": "error", "reason": f"找不到模板目录 {TEMPLATE_DIR}。"})

    sm_options, cache_options = _get_search_space_from_yaml()
    results = []

    # ================= 核心修复：历史数据查重机制 =================
    existing_configs = set()
    if os.path.exists(CSV_FILE_PATH):
        try:
            df_existing = pd.read_csv(CSV_FILE_PATH)
            for _, row in df_existing.iterrows():
                existing_configs.add((int(row["num_sm"]), int(row["l2_cache_size"])))
            print(f"     [!] 检测到历史知识库，已加载 {len(existing_configs)} 组防重复配置。")
        except Exception as e:
            print(f"     [!] 读取历史数据失败，查重机制失效: {e}")
    # ==========================================================

    for sm, cache_ways in itertools.product(sm_options, cache_options):
        # 如果当前配置已经跑过，直接跳过
        if (sm, cache_ways) in existing_configs:
            print(f"  -> ⏭️ [跳过] 配置 SM={sm}, Ways={cache_ways} 已在数据库中，避免重复仿真。")
            continue

        run_name = f"run_agent_sm{sm}_ways{cache_ways}"
        run_dir = os.path.join(CURRENT_DIR, run_name)
        print(f"  -> 正在准备配置: SM Cluster={sm}, Cache Ways={cache_ways} ({run_name})")
        
        if os.path.exists(run_dir):
            shutil.rmtree(run_dir)
        shutil.copytree(TEMPLATE_DIR, run_dir)
        
        config_path = os.path.join(run_dir, "gpgpusim.config")
        llc_str = f"S:32:128:{cache_ways},L:B:m:L:P,A:192:4,32:0,32" 
        
        with open(config_path, 'r', encoding='utf-8') as f:
            config_content = f.read()
            
        config_content = config_content.replace("<NUM_CLUSTERS>", str(sm)).replace("<DL2_CACHE_CONFIG>", llc_str)
        
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(config_content)

        compile_success = generate_and_compile_benchmark(client, sm, cache_ways, run_dir)
        if not compile_success:
            print("     [!] Benchmark 生成或编译失败，跳过该配置。")
            continue
            
        exec_name = "matmul"
        exec_path = os.path.join(run_dir, exec_name)
        log_file_path = os.path.join(run_dir, "sim_output.log")
        power_log_path = os.path.join(run_dir, "accelwattch_power_report.log")
        
        if os.path.exists(exec_path):
            os.chmod(exec_path, 0o755)

        env = os.environ.copy()

        with console.status(f"[bold cyan]正在执行 {run_name} 物理仿真 (此过程耗时较长，请耐心等待)...[/bold cyan]", spinner="dots"):
            try:
                with open(log_file_path, "w") as log_file:
                    subprocess.run(
                        [f"./{exec_name}"], 
                        cwd=run_dir, 
                        stdout=log_file, 
                        stderr=subprocess.STDOUT, 
                        timeout=SIM_TIMEOUT,
                        env=env
                    )
                console.print(f"     [+] {run_name} 仿真执行完毕")
            except subprocess.TimeoutExpired:
                console.print(f"     [bold yellow][!] 仿真超时跳过 ({SIM_TIMEOUT}s)[/bold yellow]")
                continue
            except Exception as e:
                console.print(f"     [bold red][!] 仿真异常跳过: {e}[/bold red]")
                continue

        cycles, power = _parse_gpgpusim_log(log_file_path, power_log_path)
        
        if cycles is None or power is None:
            print("     [!] 数据解析失败，可能是 GPGPU-Sim 未正常执行，跳过该配置。")
            continue

        execution_time = cycles / 1.2e9

        results.append({
            "num_sm": sm,
            "l2_cache_size": cache_ways,
            "execution_time": execution_time,
            "power": power
        })

    if results:
        df = pd.DataFrame(results)
        if os.path.exists(CSV_FILE_PATH):
            df.to_csv(CSV_FILE_PATH, mode='a', header=False, index=False)
        else:
            df.to_csv(CSV_FILE_PATH, index=False)

    total_samples = len(pd.read_csv(CSV_FILE_PATH)) if os.path.exists(CSV_FILE_PATH) else 0
    print(f"[执行] 本轮采样批次完成！目前知识库共积累 {total_samples} 组真实数据。")

    message = f"物理仿真采样完成。本次新增采集 {len(results)} 组数据。"
    if len(results) == 0:
        message += " 注意：所有配置点均已在知识库中存在，未产生新的物理采样。请检查搜索空间是否已遍历完毕，或尝试其他工具。"

    return json.dumps({
        "status": "success",
        "total_samples_collected": total_samples,
        "new_samples_added": len(results),
        "message": message
    })
def train_surrogate_model(model_type: str = "random_forest", **kwargs):
    global global_surrogate_models
    print(f"[执行] Agent 指定使用 '{model_type}' 训练二维代理模型...")
    
    if not os.path.exists(CSV_FILE_PATH):
         return json.dumps({"status": "error", "reason": "未找到 sim_data.csv。"})
         
    try:
        df = pd.read_csv(CSV_FILE_PATH)
        sample_size = len(df)
        
        if sample_size < 3:
             return json.dumps({"status": "success", "r2_score": 0.0, "message": "数据极度匮乏，请退回采样。"})

        X = df[["num_sm", "l2_cache_size"]].values
        y_time = df["execution_time"].values
        y_power = df["power"].values
        
        if model_type == "polynomial":
            model_time = make_pipeline(PolynomialFeatures(degree=2), LinearRegression())
            model_power = make_pipeline(PolynomialFeatures(degree=2), LinearRegression())
        else:
            model_time = RandomForestRegressor(n_estimators=50, random_state=42)
            model_power = RandomForestRegressor(n_estimators=50, random_state=42)

        model_time.fit(X, y_time)
        model_power.fit(X, y_power)

        joblib.dump(model_time, os.path.join(CURRENT_DIR, "surrogate_model_time.pkl"))
        joblib.dump(model_power, os.path.join(CURRENT_DIR, "surrogate_model_power.pkl"))
        
        y_time_pred = model_time.predict(X)
        r2_time = r2_score(y_time, y_time_pred)
        mse_time = mean_squared_error(y_time, y_time_pred)
        
        global_surrogate_models["execution_time"] = model_time
        global_surrogate_models["power"] = model_power
        
        return json.dumps({
            "status": "success",
            "r2_score": round(r2_time, 4),
            "mse": round(mse_time, 10),
            "sample_size": sample_size,
            "message": f"{model_type} 二维模型训练完成，R2: {round(r2_time, 4)}。"
        })
        
    except Exception as e:
        return json.dumps({"status": "error", "reason": f"模型崩溃: {str(e)}"})

def invoke_solver(power_limit: float = 15000.0, **kwargs):
    global global_surrogate_models
    print(f"[执行] 启动全局求解器，在二维曲面寻找最优解 (功耗上限: {power_limit}W)...")

    model_time = global_surrogate_models.get("execution_time")
    model_power = global_surrogate_models.get("power")

    if not model_time or not model_power:
        return json.dumps({"status": "error", "reason": "代理模型未加载。"})

    sm_options, cache_options = _get_search_space_from_yaml()
    best_config, best_time, best_power = None, float('inf'), None

    for sm, cache_ways in itertools.product(sm_options, cache_options):
        X_input = np.array([[sm, cache_ways]])

        pred_time = model_time.predict(X_input)[0]
        pred_power = model_power.predict(X_input)[0]

        if pred_power <= power_limit:
            if pred_time < best_time:
                best_time = pred_time
                best_config = {"num_sm": sm, "l2_cache_size": cache_ways}
                best_power = pred_power

    if best_config:
        return json.dumps({
            "status": "success",
            "predicted_best_config": best_config,
            "predicted_execution_time": round(best_time, 6),
            "predicted_power": round(best_power, 4)
        })
    else:
        return json.dumps({"status": "error", "reason": "求解失败：无满足约束的配置。"})

def validate_design(config: str, predicted_time: float, **kwargs):
    print(f"[执行] 启动闭环物理真机验证...")

    try:
        config_dict = json.loads(config) if isinstance(config, str) else config
        sm = int(config_dict.get("num_sm"))
        cache_ways = int(config_dict.get("l2_cache_size"))

        if not sm or not cache_ways:
            return json.dumps({"status": "error", "reason": "缺少 num_sm 或 l2_cache_size。"})

        # ================= 核心修复：验证器历史数据秒级短路 =================
        if os.path.exists(CSV_FILE_PATH):
            try:
                df_existing = pd.read_csv(CSV_FILE_PATH)
                match = df_existing[(df_existing["num_sm"] == sm) & (df_existing["l2_cache_size"] == cache_ways)]

                if not match.empty:
                    actual_time = float(match.iloc[0]["execution_time"])
                    actual_power = float(match.iloc[0]["power"])
                    error_rate = abs(actual_time - predicted_time) / actual_time

                    print(f"  -> ⚡ [命中缓存] 验证配置: SM={sm}, Cache Ways={cache_ways} 已存在！直接调取历史实测数据。")

                    return json.dumps({
                        "status": "success",
                        "actual_execution_time": round(actual_time, 6),
                        "actual_power": round(actual_power, 4),
                        "error_rate": round(error_rate, 4),
                        "message": f"命中历史库，极速短路验证。实测时间: {round(actual_time, 6)}s，功耗: {round(actual_power, 4)}W。误差率: {round(error_rate, 4)}。"
                    })
            except Exception as e:
                print(f"     [!] 读取历史数据查重失败，回退到物理仿真: {e}")
        # =========================================================================

        run_name = f"run_agent_validate_sm{sm}_ways{cache_ways}"
        run_dir = os.path.join(CURRENT_DIR, run_name)
        print(f"  -> 验证配置: SM={sm}, CacheWays={cache_ways} ({run_name})")

        if os.path.exists(run_dir):
            shutil.rmtree(run_dir)
        shutil.copytree(TEMPLATE_DIR, run_dir)
        
        config_path = os.path.join(run_dir, "gpgpusim.config")
        llc_str = f"S:32:128:{cache_ways},L:B:m:L:P,A:192:4,32:0,32"
        with open(config_path, 'r', encoding='utf-8') as f:
            config_content = f.read()
        config_content = config_content.replace("<NUM_CLUSTERS>", str(sm)).replace("<DL2_CACHE_CONFIG>", llc_str)
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(config_content)

        compile_success = generate_and_compile_benchmark(client, sm, cache_ways, run_dir)
        if not compile_success:
            return json.dumps({"status": "error", "reason": "Benchmark 动态编译失败，验证阻断。"})
            
        exec_name = "matmul"
        exec_path = os.path.join(run_dir, exec_name)
        log_file_path = os.path.join(run_dir, "sim_output.log")
        power_log_path = os.path.join(run_dir, "accelwattch_power_report.log")
        
        if os.path.exists(exec_path): 
            os.chmod(exec_path, 0o755)

        env = os.environ.copy()

        with console.status(f"[bold cyan]正在执行 {run_name} 物理仿真验证...[/bold cyan]", spinner="dots"):
            try:
                with open(log_file_path, "w") as log_file:
                    subprocess.run([f"./{exec_name}"], cwd=run_dir, stdout=log_file, stderr=subprocess.STDOUT, timeout=SIM_TIMEOUT, env=env)
                console.print(f"     [+] 验证仿真执行完毕")
            except Exception as e:
                return json.dumps({"status": "error", "reason": f"验证物理机运行失败: {e}"})

        cycles, actual_power = _parse_gpgpusim_log(log_file_path, power_log_path)
        if cycles is None or actual_power is None:
            return json.dumps({"status": "error", "reason": "无法解析验证物理数据。"})

        actual_time = cycles / 1.2e9
        error_rate = abs(actual_time - predicted_time) / actual_time

        try:
            df = pd.DataFrame([{"num_sm": sm, "l2_cache_size": cache_ways, "execution_time": actual_time, "power": actual_power}])
            df.to_csv(CSV_FILE_PATH, mode='a', header=False, index=False)
        except Exception as e:
            pass

        return json.dumps({
            "status": "success",
            "actual_execution_time": round(actual_time, 6),
            "actual_power": round(actual_power, 4),
            "error_rate": round(error_rate, 4),
            "message": f"真机验证完毕。实测时间: {round(actual_time, 6)}s，功耗: {round(actual_power, 4)}W。误差率: {round(error_rate, 4)}。"
        })

    except Exception as e:
        return json.dumps({"status": "error", "reason": str(e)})
available_functions = {
    "analyze_requirements": analyze_requirements,
    "run_automated_simulation": run_automated_simulation,
    "train_surrogate_model": train_surrogate_model,
    "invoke_solver": invoke_solver,
    "validate_design": validate_design
}

# ================= 3. Agent Tools Schema 定义 =================
tools = [
    {
        "type": "function",
        "function": {
            "name": "analyze_requirements",
            "description": "分析任务配置文件，锁定决策变量与约束条件。任务开始时必须首先调用此工具。",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "run_automated_simulation",
            "description": "调用底层 GPGPU-Sim 物理仿真器进行二维特征采样。",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "train_surrogate_model",
            "description": "利用已有的仿真数据训练代理模型。支持 'random_forest' 或 'polynomial'。",
            "parameters": {
                "type": "object",
                "properties": {
                    "model_type": {
                        "type": "string", 
                        "description": "算法模型，可选 'random_forest' 或 'polynomial'。",
                        "enum": ["random_forest", "polynomial"]
                    }
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "invoke_solver",
            "description": "调用基于二维代理模型的全局求解器，寻找最优配置。",
            "parameters": {
                "type": "object",
                "properties": {
                    "power_limit": {
                        "type": "number",
                        "description": "系统功耗上限约束（单位：W）。默认 15000.0"
                    }
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "validate_design",
            "description": "对求解器给出的最优配置进行闭环物理仿真验证。",
            "parameters": {
                "type": "object",
                "properties": {
                    "config": {
                        "type": "string",
                        "description": "最优配置字典 (必须转换为 JSON 字符串格式)"
                    },
                    "predicted_time": {
                        "type": "number",
                        "description": "预测的执行时间，用于比对误差率"
                    }
                },
                "required": ["config", "predicted_time"]
            }
        }
    }
]

# ================= 4. Agent 调度主循环 =================
def run_agentic_dse():
    config_path = os.path.join(CURRENT_DIR, "task_config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        task_config = yaml.safe_load(f)

    system_prompt = generate_system_prompt(task_config)
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": "请启动 DSE 探索。"}]

    max_iterations = task_config['agent_control']['max_agent_iterations']
    
    for i in range(max_iterations):
        print(f"\n--- [Agent 思考层] 第 {i+1} 轮迭代 ---")
        
        response = client.chat.completions.create(
            model="qwen-max",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )
        
        msg = response.choices[0].message
        
        if not msg.tool_calls:
            print("\n🏁 探索完成，最终报告：")
            print(msg.content)
            break

        messages.append(msg)

        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            try:
                func_args = json.loads(tool_call.function.arguments)
            except json.JSONDecodeError as e:
                error_msg = f"JSON 解析错误: 你输出的参数非法。请只输出标准 JSON。"
                print(f"⚠️ Agent 参数非法，要求重试...")
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": func_name,
                    "content": json.dumps({"status": "error", "reason": error_msg})
                })
                continue
            
            print(f"🔧 Agent 调用工具: {func_name}")
            
            try:
                func_to_call = available_functions[func_name]
                result = func_to_call(**func_args)
            except Exception as e:
                result = json.dumps({"status": "error", "reason": str(e)})
                print(f"⚠️ 执行异常: {e}")
            
            messages.append({
                "tool_call_id": tool_call.id,
                "role": "tool",
                "name": func_name,
                "content": result,
            })

if __name__ == "__main__":
    run_agentic_dse()