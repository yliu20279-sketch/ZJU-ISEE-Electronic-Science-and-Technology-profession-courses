%problem7
clear;
clc;

syms t T;
x = sin(2*pi*t/T);  %新版matlab支持
x5= subs(x,5,'T');
ezplot(x5,[0:10]);
title("Continuous-Time Sinusoid");
grid on;

