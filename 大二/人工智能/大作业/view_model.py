import joblib

def print_model_weights(pkl_path):
    try:
        model = joblib.load(pkl_path)
        print(f"\n=== {pkl_path} 内部特征权重 ===")
        
        # 1. 如果模型被 Pipeline 包裹（比如 Polynomial Regression），提取最后一步的实际估算器
        if hasattr(model, 'steps'):
            estimator = model.steps[-1][1]  # 获取 Pipeline 的最后一个 step (通常是回归器)
            print(f"检测到 Pipeline 包裹，实际模型类型: {type(estimator).__name__}")
        else:
            estimator = model
            print(f"实际模型类型: {type(estimator).__name__}")

        # 2. 根据不同的模型类型，打印对应的权重属性
        if hasattr(estimator, 'feature_importances_'):
            # 针对树模型 (Random Forest 等)
            importances = estimator.feature_importances_
            print("特征重要性 (Feature Importances):")
            for i, weight in enumerate(importances):
                print(f"  特征 {i}: {weight:.6e}")
                  
        elif hasattr(estimator, 'coef_'):
            # 针对线性模型 (Linear Regression 等)
            coefs = estimator.coef_
            print("线性系数 (Coefficients):")
            for i, weight in enumerate(coefs):
                print(f"  项 {i}: {weight:.4f}")
            if hasattr(estimator, 'intercept_'):
                print(f"  截距 (Intercept): {estimator.intercept_:.6e}")
        else:
            print("[提示] 该模型类型不支持直接提取特征权重或系数。")
            
    except Exception as e:
        print(f"[错误] 加载或解析模型时发生异常：{e}")

# 调用示例
print_model_weights('surrogate_model_time.pkl')
print_model_weights('surrogate_model_power.pkl')