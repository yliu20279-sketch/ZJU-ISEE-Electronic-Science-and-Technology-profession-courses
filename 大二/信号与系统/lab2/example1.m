%example
clear;
clc;

t = 0:0.5:10;
x = double(t >= 2);

num = 1;
den = [1,2];
sys = tf(num,den);

y = lsim(sys,x,t);
figure;
plot(t, x, 'b--', 'LineWidth', 1.5);
hold on;
plot(t, y, 'r-', 'LineWidth', 2);
grid on;