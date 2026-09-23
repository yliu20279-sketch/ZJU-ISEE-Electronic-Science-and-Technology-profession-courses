%problem6
clear;
clc;

a = 1;
yn1 = 0;
n = 0:30;

x1 = [1, zeros(1, 30)]; 
x2 = ones(1, 31);
y1 = diffeqn(a, x1, yn1);
y2 = diffeqn(a, x2, yn1);

figure;
stem(n, y1, 'filled');
title('Impulse Response due to \delta[n]');
xlabel('n');
ylabel('y_1[n]');
grid on;

figure; 
stem(n, y2, 'filled');
title('Step Response due to u[n]');
xlabel('n');
ylabel('y_2[n]');
grid on;
