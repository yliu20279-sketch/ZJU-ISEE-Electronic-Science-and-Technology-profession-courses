%problem1
clear;
clc;

k = [1,2,4,6];
wk= 2*pi*k/5;
n = 0:9;
x = sin(wk'*n);%矩阵操作

%k=1
subplot(4,1,1);
stem(n,x(1,:));
title("x1");
%k=2
subplot(4,1,2);
stem(n,x(1,:));
title("x2");
%k=4
subplot(4,1,3);
stem(n,x(1,:));
title("x3");
%k=6
subplot(4,1,4);
stem(n,x(1,:));
title("x4");