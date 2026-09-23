% 1. 定义数据 (来自眼中提取的近似数据，请用您自己的数据替换)
% angle_raw_deg: 极化角度 (度)，假设每10度一个测量点，从0度到90度
angle_raw_deg = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90];
% amplitude_raw: 线性幅度 (归一化到最大值附近)，从眼中近似提取
amplitude_raw = [0.97, 0.93, 0.85, 0.72, 0.56, 0.39, 0.23, 0.09, 0.02, 0.00];

% 2. 定义比较用的理论模型
% 创建更平滑的角度范围用于理论曲线绘图
angle_theo_deg = linspace(0, 90, 100);
angle_theo_rad = deg2rad(angle_theo_deg); % 将度转换为弧度

% 计算用于比较的 $\cos\theta$ 和 $\cos^2\theta$ 理论幅度 (假设简单的归一化)
amplitude_cos_theo = cos(angle_theo_rad);
amplitude_cos2_theo = cos(angle_theo_rad).^2;

% 3. 创建极化特性绘图
figure; % 打开一个新的图形窗口
hold on; % 允许在同一图表上叠加多条曲线

% 绘制实验数据 (散点和连线)，使用蓝色圆圈和实线
plot(angle_raw_deg, amplitude_raw, 'bo-', 'LineWidth', 1.5, 'MarkerSize', 8, ...
     'MarkerFaceColor', 'b', 'DisplayName', '实验数据 (近似值)');

% 绘制用于比较的理想 $\cos\theta$ 曲线 (红色虚线)
plot(angle_theo_deg, amplitude_cos_theo, 'r--', 'LineWidth', 1.5, 'DisplayName', '理想 $\cos\theta$ 振幅');

% 绘制用于比较的理想 $\cos^2\theta$ 曲线 (绿色虚线)
plot(angle_theo_deg, amplitude_cos2_theo, 'g--', 'LineWidth', 1.5, 'DisplayName', '理想 $\cos^2\theta$ 振幅');

% 4. 添加标签、标题和图例
title('喇叭天线极化特性曲线与理想模型比较');
xlabel('极化角度 $\theta$ (度)', 'Interpreter', 'latex'); % x 轴标签
ylabel('线性幅度 (归一化)', 'Interpreter', 'latex'); % y 轴标签
legend('show', 'Location', 'northeast', 'Interpreter', 'latex'); % 显示图例
grid on; % 开启网格线

% 5. 设置坐标轴范围 (使其更清晰)
axis([0 90 0 1.1]);
hold off; % 结束叠加