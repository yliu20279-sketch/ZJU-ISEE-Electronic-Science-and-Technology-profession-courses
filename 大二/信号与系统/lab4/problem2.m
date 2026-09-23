% problem 2
clear; clc; close all;

%% 载入原图矩阵 x
% 确保 'plus.mat' 文件与本脚本位于同一工作目录下
load('plus.mat');

% 验证变量 x 是否成功加载
if ~exist('x', 'var')
    error('未在 plus.mat 中找到变量 x。请检查文件内容。');
end

%% (a) 创建三个 1D 低通滤波器
wc = 0.4;
n1 = 10; n2 = 4; n3 = 12;

[b1, a1] = butter(n1, wc);
% 现代 MATLAB 中 remez 已被替换为 firpm
a2 = 1; b2 = firpm(n2, [0, wc-0.04, wc+0.04, 1], [1, 1, 0, 0]);
a3 = 1; b3 = firpm(n3, [0, wc-0.04, wc+0.04, 1], [1, 1, 0, 0]);

%% (b) 绘制幅频和相频响应 (使用 freqz)
figure('Name', 'Part (b): Frequency Responses');
subplot(3,1,1); freqz(b1, a1); title('Filter 1: Butterworth (n=10)');
subplot(3,1,2); freqz(b2, a2); title('Filter 2: Remez/FIRPM (n=4)');
subplot(3,1,3); freqz(b3, a3); title('Filter 3: Remez/FIRPM (n=12)');

%% (c) 计算并绘制阶跃响应
n_step = 0:20;
step_in = ones(size(n_step)); % 阶跃输入

s1 = filter(b1, a1, step_in);
s2 = filter(b2, a2, step_in);
s3 = filter(b3, a3, step_in);

figure('Name', 'Part (c): Step Responses');
plot(n_step, s1, '-o', n_step, s2, '-x', n_step, s3, '-s', 'LineWidth', 1.5);
title('Step Response of the Three Filters');
xlabel('n'); ylabel('Amplitude');
legend('Butterworth', 'Remez (n=4)', 'Remez (n=12)', 'Location', 'best');
grid on;

%% (d) & (e) 1D 非因果滤波 (对 x 的第 16 列进行滤波)
x16 = x(:, 16); 
len_x = length(x16);

% 计算提前量 d = n/2
d1 = n1 / 2;
d2 = n2 / 2;
d3 = n3 / 2;

% Filter 1
y_temp1 = filter(b1, a1, [x16; zeros(d1, 1)]);
y16_1 = y_temp1(d1+1:end);

% Filter 2
y_temp2 = filter(b2, a2, [x16; zeros(d2, 1)]);
y16_2 = y_temp2(d2+1:end);

% Filter 3
y_temp3 = filter(b3, a3, [x16; zeros(d3, 1)]);
y16_3 = y_temp3(d3+1:end);

figure('Name', 'Part (d) & (e): 1D Noncausal Filtering');
subplot(3,1,1); plot(1:len_x, x16, 'k', 1:len_x, y16_1, 'r', 'LineWidth', 1.5); title('Filter 1 (Butterworth)'); legend('x16', 'y16');
subplot(3,1,2); plot(1:len_x, x16, 'k', 1:len_x, y16_2, 'g', 'LineWidth', 1.5); title('Filter 2 (Remez n=4)');
subplot(3,1,3); plot(1:len_x, x16, 'k', 1:len_x, y16_3, 'b', 'LineWidth', 1.5); title('Filter 3 (Remez n=12)');

%% (g) 应用 2D 滤波并显示结果
y1_img = filt2d(b1, a1, d1, x);
y2_img = filt2d(b2, a2, d2, x);
y3_img = filt2d(b3, a3, d3, x);

figure('Name', 'Part (g): 2D Filtered Images');
colormap(gray(64));
subplot(2,2,1); image(x * 64); title('Original Image'); axis image;
subplot(2,2,2); image(y1_img * 64); title('Filter 1 (Butterworth)'); axis image;
subplot(2,2,3); image(y2_img * 64); title('Filter 2 (Remez n=4)'); axis image;
subplot(2,2,4); image(y3_img * 64); title('Filter 3 (Remez n=12)'); axis image;