% problem 1 d-e
clear; clc; close all;

%% 参数定义
n = 0:99;                     % 题目要求的区间 0 <= n <= 99
x = cos(n.^2) .* sin(2*pi*n/5); % 输入序列 x[n]

n_h = 0:9;                    % h[n] 仅在 0 <= n <= 9 不为 0
h = (0.9).^n_h;               % 冲激响应 h[n]

%% Part (d): 直接使用 conv 计算
y_d_full = conv(h, x);        % 全长卷积结果，长度为 10 + 100 - 1 = 109
y_d = y_d_full(1:100);

% 绘制 Part (d) 结果
figure;
subplot(2,1,1);
stem(n, y_d, 'filled');
title('Part (d): Direct Convolution y[n]');
xlabel('n'); ylabel('y[n]');
xlim([0 99]); grid on;

%% Part (e): 重叠相加法 (Block Convolution / Overlap-Add)
L = 50;                       % 块长度
P = length(h);                % h[n] 的长度 (10)

x0 = x(1:L);                  % 对应 0 <= n <= 49
x1 = x(L+1:2*L);              % 对应 50 <= n <= 99

y0 = conv(h, x0);             
y1 = conv(h, x1);             

k = L;                        % k = 50，因为 x1 相对于 x0 延迟了 50 个样本
y_e_full = zeros(1, 2*L + P - 1); % 初始化总长度 109 的零向量
y_e_full(1:length(y0)) = y_e_full(1:length(y0)) + y0; 
y_e_full(k+1 : k+length(y1)) = y_e_full(k+1 : k+length(y1)) + y1;

% 截取 0 <= n <= 99 的部分
y_e = y_e_full(1:100);

% 绘制 Part (e) 结果
subplot(2,1,2);
stem(n, y_e, 'filled');
title('Part (e): Block Convolution (Overlap-Add) y[n]');
xlabel('n'); ylabel('y[n]');
xlim([0 99]); grid on;

%% 验证结果
error = max(abs(y_d - y_e));
disp(['(d) 和 (e) 结果的最大误差为: ', num2str(error)]);
if error < 1e-10
    disp('结论：Part (e) 的重叠相加法结果与 Part (d) 的直接卷积结果完全一致。');
end