%problem2
clear;
clc;

%% Part (a)
b_a = [1, -1];
a_a = [1, 3, 2];

figure('Name', 'Part (a) Pole-Zero Plot', 'Position', [100, 100, 500, 500]);

dpzplot(b_a, a_a);
title('Part (a): H(z) = (z^2 - z) / (z^2 + 3z + 2)');
grid on;

%% b&c
figure('Name', 'Discrete-Time Pole-Zero Plots', 'Position', [100, 100, 900, 450]);

%% Part (b)
b_b = [1];
a_b = [1, 1, 0.5];

subplot(1, 2, 1);
title('Part (b) Pole-Zero Plot');
hold on; 
dpzplot(b_b, a_b);
title('Part (b): y[n]+y[n-1]+0.5y[n-2]=x[n]');
grid on;


%% 解决 Part (c)
b_c = [1, 0.5];
a_c = [1, -1.25, 0.75, -0.125];

subplot(1, 2, 2);
% 调用 dpzplot
hold on;
dpzplot(b_c, a_c);
title('Part (c) Pole-Zero Plot');
grid on;
