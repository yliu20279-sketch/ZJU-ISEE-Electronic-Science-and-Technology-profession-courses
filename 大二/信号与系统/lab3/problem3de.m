%problem 3 d & e
clear;
clc;

t = -5:0.01:5;

%% part d
a = [1,2];
b = [1];

h_pos = impulse(b,a,t(t>=0));
h_d = zeros(size(t));
h_d(t>=0) = h_pos;

%% part e
b_rev = [-1];
a_rev = [1, -2];

w_pos = impulse(b_rev,a_rev,t(t>=0));
h_e = zeros(size(t));
h_e(t>=0) = w_pos;
h_e = flip(h_e);

%% --- 绘图对比 ---
h_c_analytical = exp(-2*t) .* (t>=0);       % (d) 因果系统解析解
h_ac_analytical = -exp(-2*t) .* (t<=0);
figure('Name', 'Impulse Responses', 'Position', [100, 100, 800, 400]);

% 绘制因果系统 (Part d)
subplot(1, 2, 1);
plot(t, h_c_analytical, 'Color', [0.6 0.8 1], 'LineWidth', 4); hold on;
plot(t, h_d, 'r--', 'LineWidth', 1.5);
grid on;
title('Part (d): Causal h_c(t) = e^{-2t}u(t)');
xlabel('Time t'); ylabel('Amplitude');
axis([-5 5 -0.5 1.5]);

% 绘制反因果系统 (Part e)
subplot(1, 2, 2);
plot(t, h_ac_analytical, 'Color', [0.6 0.8 1], 'LineWidth', 4); hold on;
plot(t, h_e, 'r--', 'LineWidth', 1.5);
grid on;
title('Part (e): Anticausal h_{ac}(t) = -e^{-2t}u(-t)');
xlabel('Time t'); ylabel('Amplitude');
axis([-5 5 -1.5 0.5]);