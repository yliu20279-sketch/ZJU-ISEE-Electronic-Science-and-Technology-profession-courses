%problem5a
clear;
clc;

x = [1 zeros(1,10)];
x1= x;
x2= 2*x;
x3= x1+x2;

y1=sin(pi*x1/2);
y2=sin(pi*x2/2);
y3=sin(pi*x3/2);
y4=y1+y2;

figure(1);

subplot(2,1,1);
stem(y3);
subplot(2,1,2);
stem(y4);
