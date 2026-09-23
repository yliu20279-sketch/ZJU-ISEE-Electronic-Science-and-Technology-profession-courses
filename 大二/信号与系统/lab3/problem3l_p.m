% problem3l_p
clear; clc; close all;

% 1. 定义时间向量和输入信号 x(t)
t = -10:0.01:10;
x = double(t >= -3 & t <= 2); 

%% --- 计算因果响应 y1(t) ---
% H1(s) = 5 / (s^2 + 2s + 26)
b1 = [5];
a1 = [1, 2, 26];
y1 = lsim(b1, a1, x, t);

%% --- 计算反因果响应 y2(t) ---
% 翻转后的系统 H_2rev(s) = -1 / (s + 1)
b2_rev = [-1];
a2_rev = [1, 1];

r = flipud(x(:)); 
w = lsim(b2_rev, a2_rev, r, t);
y2 = flipud(w(:));

%% --- 计算总响应 y(t) ---
y = y1 + y2;

%% --- 绘图 ---
figure('Name', 'Parallel Realization of Noncausal Stable System', 'Position', [100, 100, 800, 800]);

subplot(3, 1, 1);
plot(t, y1, 'b', 'LineWidth', 1.5);
title('Causal Component y_1(t)');
xlabel('Time t'); ylabel('y_1(t)');
grid on; axis([-10 10 -0.5 0.5]);

subplot(3, 1, 2);
plot(t, y2, 'r', 'LineWidth', 1.5);
title('Anticausal Component y_2(t)');
xlabel('Time t'); ylabel('y_2(t)');
grid on; axis([-10 10 -1.2 0.2]);

subplot(3, 1, 3);
plot(t, y, 'k', 'LineWidth', 2);
hold on;
% 在图上用淡色虚线标出输入 x(t) 以作参考
plot(t, x*max(y)*0.5, 'g--', 'LineWidth', 1); 
title('Total Stable System Response y(t) = y_1(t) + y_2(t)');
xlabel('Time t'); ylabel('y(t)');
legend('System Output y(t)', 'Input x(t) (Scaled)', 'Location', 'best');
grid on; axis([-10 10 -1.2 0.5]);