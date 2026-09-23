% 1. 定义数据 (来自用户提取的数据)
distance_R_cm = [60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120];
linear_amplitude = [0.166160, 0.141520, 0.119280, 0.103040, 0.086320, 0.076080, ...
                   0.071760, 0.063440, 0.057360, 0.052640, 0.051440, 0.046040, 0.044160];

% 2. 计算拟合模型 (计算 $A/R^n$ 的系数 $A$)
% 为了进行比较，我们需要计算每个模型的比例系数，使其最拟合数据。
% 这里我们使用第一个数据点 (60, 0.166160) 来计算系数。
A_1r = linear_amplitude(1) * distance_R_cm(1)^1;  % $A_{1/R} = R \cdot Amplitude$
A_1r2 = linear_amplitude(1) * distance_R_cm(1)^2; % $A_{1/R^2} = R^2 \cdot Amplitude$
A_1r3 = linear_amplitude(1) * distance_R_cm(1)^3; % $A_{1/R^3} = R^3 \cdot Amplitude$

% 3. 定义理论模型的 R 范围
R_theo = linspace(60, 120, 100);

% 4. 计算理论模型的幅度
model_1r = A_1r ./ R_theo.^1;
model_1r2 = A_1r2 ./ R_theo.^2;
model_1r3 = A_1r3 ./ R_theo.^3;

% 5. 创建图表
figure;
hold on; % 允许在同一图表上叠加多条曲线

% 绘制实验数据
plot(distance_R_cm, linear_amplitude, '-o', 'LineWidth', 2, 'MarkerSize', 8, ...
     'MarkerFaceColor', 'b', 'DisplayName', '实验数据');

% 绘制理论曲线
plot(R_theo, model_1r, '--', 'LineWidth', 1.5, 'Color', 'r', 'DisplayName', '1/R');
plot(R_theo, model_1r2, '-', 'LineWidth', 1.5, 'Color', 'g', 'DisplayName', '1/R^2');
plot(R_theo, model_1r3, '-.', 'LineWidth', 1.5, 'Color', 'k', 'DisplayName', '1/R^3');

% 6. 添加标签、标题和图例
title('电磁波振幅随距离传播损耗比较');
xlabel('距离 R (cm)');
ylabel('线性幅度');
legend('show'); % 显示图例
grid on;

% 7. 设置坐标轴范围 (使其更清晰)
axis([60 120 0.04 0.18]);
hold off;