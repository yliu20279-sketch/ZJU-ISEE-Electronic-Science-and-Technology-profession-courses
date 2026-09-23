%problem2
clear;
clc;

n=6;
nx=[0:24];
figure(1);
%x1=cos

x2=2*cos(2*nx/n)+cos(3*nx/n);
stem(nx,x2);
title("x2");

