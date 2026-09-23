%problem1
clear;
clc;

n = 0:5;
x1 = double(n==0);
x2 = double(n==1);
x3 = x1+2*x2;

%sys1
a = 1;
b = [1,-1,-1];
w1 = filter(b,a,x1);
w2 = filter(b,a,x2);
w3 = filter(b,a,x3);

figure('Name', 'System 1');
subplot(2,2,1); stem(n, w1, 'filled'); title('w_1[n]');
subplot(2,2,2); stem(n, w2, 'filled'); title('w_2[n]');
subplot(2,2,3); stem(n, w3, 'filled'); title('w_3[n]');
subplot(2,2,4); stem(n, w1 + 2*w2, 'filled'); title('w_1[n] + 2w_2[n]');

%sys2
y1 = cos(x1);
y2 = cos(x2);
y3 = cos(x3);

figure('Name', 'System 2');
subplot(2,2,1); stem(n, y1, 'filled'); title('y_1[n]');
subplot(2,2,2); stem(n, y2, 'filled'); title('y_2[n]');
subplot(2,2,3); stem(n, y3, 'filled'); title('y_3[n]');
subplot(2,2,4); stem(n, y1 + 2*y2, 'filled'); title('y_1[n] + 2y_2[n]');

%sys3
z1 = n.*x1;
z2 = n.*x2;
z3 = n.*x3;

figure('Name', 'System 3');
subplot(2,2,1); stem(n, z1, 'filled'); title('z_1[n]');
subplot(2,2,2); stem(n, z2, 'filled'); title('z_2[n]');
subplot(2,2,3); stem(n, z3, 'filled'); title('z_3[n]');
subplot(2,2,4); stem(n, z1 + 2*z2, 'filled'); title('z_1[n] + 2z_2[n]');

