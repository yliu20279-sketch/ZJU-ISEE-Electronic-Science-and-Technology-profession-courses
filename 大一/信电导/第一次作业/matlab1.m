Fs = 1000;       % 采样频率
T = 1/Fs;        % 采样周期
N = 1500;        % 信号长度
t = (0:N-1)*T;   % 时间轴，从t=0至1.5，步长为0.001，共N个采样点

S = 0.7*sin(2*pi*50*t) + 1.2*sin(2*pi*200*t)


Y = fft(S);      % 变换后的频谱输出包含同样数量的采样点
P2 = abs(Y/N);   % 计算谱密度
P1 = P2(1:N/2+1);% 计算单侧频谱
P1(2:end-1) = 2*P1(2:end-1); % 双侧频谱是对称的，变单侧后，除两端外幅值加倍

Y(1:150)=0;      % 频谱中去掉小于100Hz的部分
Y(1350:1500)=0;% 由于Y是对称的，两端都要去掉
W = ifft(Y);% Inverse Fast Fourier transform
W = real(W);% 取实部
plot(t(1:250),W(1:250))% 绘图，横轴t、纵轴W
xlabel('Time (s)')% 添加横轴标签
ylabel('W(t)')% 添加纵轴标签
title('After Signal Processing') % 添加标题


