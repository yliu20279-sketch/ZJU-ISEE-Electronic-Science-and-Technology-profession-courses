%problem8
clear;
clc;

syms t;
x = exp(1i*2*pi*t/16) + exp(1i*2*pi*t/8);

xr = sreal(x);
xi = simag(x);

figure;

subplot(2, 1, 1);
fplot(xr, [0, 32], 'b', 'LineWidth', 1.5);
title('Real Component of x(t)');
xlabel('t');
ylabel('Amplitude');
grid on;

subplot(2, 1, 2);
fplot(xi, [0, 32], 'r', 'LineWidth', 1.5);
title('Imaginary Component of x(t)');
xlabel('t');
ylabel('Amplitude');
grid on;