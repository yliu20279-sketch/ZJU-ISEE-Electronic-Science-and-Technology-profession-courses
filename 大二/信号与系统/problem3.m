%problem3
clear;
clc;

n = [0:31];
figure(1);
x1=sin(pi*n/4).*cos(pi*n/4);
stem(n,x1);
title("x1");
figure(2);
x2=cos(pi*n/4).*cos(pi*n/4);
stem(n,x2);
title("x2");