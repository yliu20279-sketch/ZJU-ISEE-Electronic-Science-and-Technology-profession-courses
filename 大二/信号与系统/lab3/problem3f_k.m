% problem 3 f-k
clear;
clc;

%% Part f & g
t = -5:0.01:5;
y_ana = zeros(size(t));
y_ana(t<=0) = (2/9) * (exp(2.5 * t(t<=0)) - exp(-2 * t(t<=0)));

b_rev = [-1];
a_rev = [1, -2];
r = exp(-2.5 * t(t>=0));
w = lsim(b_rev, a_rev, r, t(t>=0));

y_sim = zeros(size(t));
y_sim(t<=0) = flip(w);

figure('Name', 'Part (g): Analytical vs Simulated Anticausal Output');
plot(t, y_ana, 'b-', 'LineWidth', 2); hold on;
plot(t, y_sim, 'r--', 'LineWidth', 2);
title('Part (g): Output of Anticausal System');
xlabel('Time t'); ylabel('y(t)');
legend('Analytical Solution', 'lsim Simulated Solution');
grid on; axis([-5 1 -0.25 0.05]);

%% Part i,j,k
b = [1, 7, 21];
a = [1, 1, 24, -26];

% i
disp('--- Part (i): Partial Fraction Expansion ---');
[R, P, K] = residue(b, a);
disp('Residues (留数 A, B, C):'); disp(R);
disp('Poles (极点 p1, p2, p3):'); disp(P);

% j
h_cau_pos = impulse(b, a, t(t>=0));
h_cau = zeros(size(t));
h_cau(t<=0) = h_cau_pos;

figure('Name', 'Eq 9.14 Impulse Responses', 'Position', [100, 100, 900, 400]);
subplot(1, 2, 1);
plot(t, h_cau, 'b', 'LineWidth', 1.5);
title('Part (j): Causal Impulse Response');
xlabel('Time t'); ylabel('h_c(t)');
grid on; xlim([-2 5]);

% k
b_rev_3rd = [-1, 7, -21];
a_rev_3rd = [1, -1, 24, 26];

w_3rd_pos = impulse(b_rev_3rd, a_rev_3rd, t(t>=0));

h_anti = zeros(size(t));
h_anti(t<=0) = flipud(w_3rd_pos);

subplot(1, 2, 2);
plot(t, h_anti, 'r', 'LineWidth', 1.5);
title('Part (k): Anticausal Impulse Response');
xlabel('Time t'); ylabel('h_{ac}(t)');
grid on; xlim([-5 2]);
