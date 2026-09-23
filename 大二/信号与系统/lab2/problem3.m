%problem3
clear;
clc;

N = 1000;
alpha = 0.5;
n = 0:1000;

he = zeros(1,length(n));
he(1) = 1;           
he(N+1) = alpha;

d = [1,zeros(1,4000)];

b = 1;
a = zeros(1,N+1);
a(1) = 1;
a(N+1) = alpha; 

figure('Name', 'Part (a): Impulse Response of Echo System');
stem(n, he, 'filled', 'MarkerSize', 3);
title('Impulse Response h_e[n] of the Echo System');
xlabel('Time index n');
ylabel('Amplitude');
grid on;

her = filter(b,a,d);

load lineup.mat;
z = filter(1,a,y);
sound(z,8192);

figure('Name', 'Part (d): Echo Removed Audio Signal');
plot(z);
title('Waveform of the Echo-Removed Speech Signal z[n]');
xlabel('Sample index n');
ylabel('Amplitude');
grid on;