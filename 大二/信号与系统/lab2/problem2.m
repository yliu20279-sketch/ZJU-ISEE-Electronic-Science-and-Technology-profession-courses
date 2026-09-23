%problem2
clear;
clc;

%part a
t1 = -1:0.05:4;
x1 = double(t1 >= 0);

h = exp(-3*t1).*x1;
s = (1/3)*(1-exp(-3*t1)).*x1;

figure("Name","part a");
plot(t1,s,'b-','LineWidth',2);
hold on;
plot(t1,h,'r-','LineWidth',2);
grid on;

xlabel('Time t (seconds)');
ylabel('Amplitude');

%part b
t2 = 0:0.05:4;
b = 1;
a = [1,3];
[y_step, ~] = step(b,a,t2);
[y_impulse, ~] = impulse(b,a,t2);

figure("Name","part b");
plot(t2,y_step,'b-','LineWidth',2);
hold on;
plot(t2,y_impulse,'r-','LineWidth',2);
grid on;

xlabel('Time t (seconds)');
ylabel('Amplitude');

%part c
sys = tf(b,a);

d1 = (1/0.1) * double(t1 >= 0 & t1 < 0.1);
d2 = (1/0.2) * double(t1 >= 0 & t1 < 0.2);
d3 = (1/0.4) * double(t1 >= 0 & t1 < 0.4);

h1 = lsim(sys, d1, t1);
h2 = lsim(sys, d2, t1);
h3 = lsim(sys, d3, t1);

figure("Name","part c");
subplot(1,3,1);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, h1, 'r-', 'LineWidth', 1.5);
title('\Delta = 0.1'); xlabel('Time t'); ylabel('Amplitude');
grid on;

subplot(1,3,2);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, h2, 'b-', 'LineWidth', 1.5);
title('\Delta = 0.2'); xlabel('Time t');
grid on;

subplot(1,3,3);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, h3, 'g-', 'LineWidth', 1.5);
title('\Delta = 0.4'); xlabel('Time t');
grid on;

%part e
da1 = 4*exp(-4*t1).*x1;
da2 = 8*exp(-8*t1).*x1;
da3 = 16*exp(-16*t1).*x1;

ha1 = lsim(sys, da1, t1);
ha2 = lsim(sys, da2, t1);
ha3 = lsim(sys, da3, t1);

figure("Name","part e");
subplot(1,3,1);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, ha1, 'r-', 'LineWidth', 1.5);
title('a = 4'); xlabel('Time t'); ylabel('Amplitude');
grid on;

subplot(1,3,2);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, ha2, 'b-', 'LineWidth', 1.5);
title('a = 8'); xlabel('Time t');
grid on;

subplot(1,3,3);
plot(t1, h, 'k--', 'LineWidth', 1.5); hold on;
plot(t1, ha3, 'g-', 'LineWidth', 1.5);
title('a = 16'); xlabel('Time t');
grid on;
