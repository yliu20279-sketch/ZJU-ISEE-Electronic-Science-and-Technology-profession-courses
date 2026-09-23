% problem 1 a-c
clear; clc; close all;

%% ===== Part (a) =====
h_a = [2, 0, -2];
nx_h_a = -1:1;

x_a = [1, 0, 1];
nx_a = 0:2;

y_a = conv(h_a, x_a);

ny_a = (min(nx_h_a) + min(nx_a)) : (max(nx_h_a) + max(nx_a));

% 绘图
figure('Position', [100, 100, 800, 600]);
subplot(2,1,1);
stem(ny_a, y_a, 'filled', 'LineWidth', 1.5);
title('Part (a): Convolution y[n] = h[n] * x[n]');
xlabel('n'); ylabel('y[n]');
grid on;

%% ===== Part (c) =====
nx_c = 0:24;
x_c = ((1/2).^(nx_c - 2)) .* (nx_c >= 2); % 仅在 n>=2 时非零

nh_c = 0:14;
h_c = ones(1, length(nh_c)); % u[n+2] 在 0到14 范围内全为1

y_c = conv(h_c, x_c);

a = 0; b = 24;
c = 0; d = 14;
ny_c = (a+c) : (b+d);

valid_idx = ny_c <= 16;
invalid_idx = ny_c > 16;

% 绘图
subplot(2,1,2);
hold on;
% 用蓝色圆点画有效部分
stem(ny_c(valid_idx), y_c(valid_idx), 'b', 'filled', 'LineWidth', 1.5, 'DisplayName', 'Valid Values');
% 用红色叉号画无效部分
stem(ny_c(invalid_idx), y_c(invalid_idx), 'rx', 'LineWidth', 1.5, 'DisplayName', 'Invalid Values');

title('Part (c): Truncated Convolution y[n]');
xlabel('n'); ylabel('y[n]');
legend('Location', 'best');
grid on;
hold off;