% problem 3
clear; clc; close all;

%% Part (b): Determine the values of a0 through a4
% 周期 N = 5. DTFS 系数满足周期性: a_k = a_{k+N}
a0 = 1;
a1 = 2 * exp(-1j * pi / 3);
a2 = exp(1j * pi / 4);
a3 = exp(-1j * pi / 4);
a4 = 2 * exp(1j * pi / 3);

% 构建系数向量 a
a = [a0, a1, a2, a3, a4];

%% Part (c): Synthesize x[n] using DTFS coefficients
N = 5;
n = 0:4;
x = zeros(1, N);

for i = 1:length(n)
    k = 0:4;
    x(i) = sum(a .* exp(1j * k * (2*pi/N) * n(i)));
end

% 消除浮点误差保留实部
x = real(x);

figure('Name', 'Part C');
stem(n, x, 'filled');
title('Part (c): Synthesized signal x[n]');
xlabel('n');
ylabel('x[n]');
grid on;

%% Part (d): Define and plot x1, x2, x3 over 0 <= n <= 63
N1 = 8;
x1_base = ones(1, 8); 
        
N2 = 16;
x2_base = [ones(1, 8), zeros(1, 8)]; 
        
N3 = 32;
x3_base = [ones(1, 8), zeros(1, 24)]; 

n_long = 0:63;
x1_long = repmat(x1_base, 1, ceil(64/N1));
x2_long = repmat(x2_base, 1, ceil(64/N2));
x3_long = repmat(x3_base, 1, ceil(64/N3));

x1_long = x1_long(1:64);
x2_long = x2_long(1:64);
x3_long = x3_long(1:64);

figure('Name', 'Part D');
subplot(3,1,1); stem(n_long, x1_long, 'filled'); title('x_1[n] (N=8)'); ylabel('Amplitude');
subplot(3,1,2); stem(n_long, x2_long, 'filled'); title('x_2[n] (N=16)'); ylabel('Amplitude');
subplot(3,1,3); stem(n_long, x3_long, 'filled'); title('x_3[n] (N=32)'); xlabel('n'); ylabel('Amplitude');

%% Part (e): Compute DTFS using provided dtfs.m function
a1 = dtfs(x1_base, 0);
a2 = dtfs(x2_base, 0);
a3 = dtfs(x3_base, 0);

figure('Name', 'Part E');
subplot(3,1,1); stem(0:N1-1, abs(a1), 'filled'); title('Magnitude of DTFS coefficients for x_1[n]');
subplot(3,1,2); stem(0:N2-1, abs(a2), 'filled'); title('Magnitude of DTFS coefficients for x_2[n]');
subplot(3,1,3); stem(0:N3-1, abs(a3), 'filled'); title('Magnitude of DTFS coefficients for x_3[n]'); xlabel('k');

% 输出并比对预测的直流分量
disp('--- Part (e) DC Components Analysis ---');
fprintf('a1(1): Predicted = 1.00, MATLAB = %.2f\n', a1(1));
fprintf('a2(1): Predicted = 0.50, MATLAB = %.2f\n', a2(1));
fprintf('a3(1): Predicted = 0.25, MATLAB = %.2f\n', a3(1));

%% Part (f) & (h): Synthesize x3[n] a few coefficients at a time
n3 = 0:31;
x3_2 = zeros(1, N3);
x3_8 = zeros(1, N3);
x3_12 = zeros(1, N3);
x3_all = zeros(1, N3);

for i = 1:length(n3)
    % k = -2 到 2
    k2 = -2:2;
    idx2 = mod(k2, N3) + 1; 
    x3_2(i) = sum(a3(idx2) .* exp(1j * k2 * (2*pi/N3) * n3(i)));
    
    % k = -8 到 8
    k8 = -8:8;
    idx8 = mod(k8, N3) + 1;
    x3_8(i) = sum(a3(idx8) .* exp(1j * k8 * (2*pi/N3) * n3(i)));
    
    % k = -12 到 12
    k12 = -12:12;
    idx12 = mod(k12, N3) + 1;
    x3_12(i) = sum(a3(idx12) .* exp(1j * k12 * (2*pi/N3) * n3(i)));
    
    % k = -15 到 16
    kAll = -15:16;
    idxAll = mod(kAll, N3) + 1;
    x3_all(i) = sum(a3(idxAll) .* exp(1j * kAll * (2*pi/N3) * n3(i)));
end

% 消除浮点截断误差
x3_2 = real(x3_2);
x3_8 = real(x3_8);
x3_12 = real(x3_12);
x3_all = real(x3_all);

figure('Name', 'Part F & H');
subplot(2,2,1); stem(n3, x3_2, 'filled'); title('x_{3\_2}[n] (k=-2 to 2)'); ylim([-0.2 1.3]);
subplot(2,2,2); stem(n3, x3_8, 'filled'); title('x_{3\_8}[n] (k=-8 to 8)'); ylim([-0.2 1.3]);
subplot(2,2,3); stem(n3, x3_12, 'filled'); title('x_{3\_12}[n] (k=-12 to 12)'); ylim([-0.2 1.3]);
subplot(2,2,4); stem(n3, x3_all, 'filled'); title('x_{3\_all}[n] (k=-15 to 16)'); ylim([-0.2 1.3]);
sgtitle('Part (h): Convergence of DTFS synthesis (Gibbs Phenomenon)');