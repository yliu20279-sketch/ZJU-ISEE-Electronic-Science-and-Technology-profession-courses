% problem1
clear;
clc;

%% part a
% sys1
b1 = [1,5];
a1 = [1,2,3];
zs1= roots(b1);
ps1= roots(a1);

disp('--- System (i) ---');
disp('Zeros:'), disp(zs1);
disp('Poles:'), disp(ps1);

% sys2
b2 = [2,5,12];
a2 = [1,2,10];
zs2= roots(b2);
ps2= roots(a2);

disp('--- System (ii) ---');
disp('Zeros:'), disp(zs2);
disp('Poles:'), disp(ps2);

% sys3
b3 = [2,5,12];
a3 = conv([1,2,10],[1,2]); 
zs3= roots(b3);
ps3= roots(a3);

disp('--- System (iii) ---');
disp('Zeros:'), disp(zs3);
disp('Poles:'), disp(ps3);

% 绘制零极点图
figure('Name', 'Pole-Zero Diagrams', 'Position', [100, 100, 1200, 400]);

% Plot for (i)
subplot(1, 3, 1);
plot(real(zs1), imag(zs1), 'bo', 'MarkerSize', 8, 'LineWidth', 1.5); hold on;
plot(real(ps1), imag(ps1), 'rx', 'MarkerSize', 8, 'LineWidth', 1.5);
grid on;
title('System (i)');
xlabel('Real Axis'); ylabel('Imaginary Axis');
legend('Zeros', 'Poles', 'Location', 'best');
axis([-6 2 -4 4]); 
xline(0, 'k--'); yline(0, 'k--');

% Plot for (ii)
subplot(1, 3, 2);
plot(real(zs2), imag(zs2), 'bo', 'MarkerSize', 8, 'LineWidth', 1.5); hold on;
plot(real(ps2), imag(ps2), 'rx', 'MarkerSize', 8, 'LineWidth', 1.5);
grid on;
title('System (ii)');
xlabel('Real Axis'); ylabel('Imaginary Axis');
legend('Zeros', 'Poles', 'Location', 'best');
axis([-4 2 -4 4]);
xline(0, 'k--'); yline(0, 'k--');

% Plot for (iii)
subplot(1, 3, 3);
plot(real(zs3), imag(zs3), 'bo', 'MarkerSize', 8, 'LineWidth', 1.5); hold on;
plot(real(ps3), imag(ps3), 'rx', 'MarkerSize', 8, 'LineWidth', 1.5);
grid on;
title('System (iii)');
xlabel('Real Axis'); ylabel('Imaginary Axis');
legend('Zeros', 'Poles', 'Location', 'best');
axis([-4 2 -4 4]);
xline(0, 'k--'); yline(0, 'k--');

