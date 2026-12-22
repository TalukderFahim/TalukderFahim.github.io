% Load flow of a 5-bus network with the Newton-Raphson method
% Rebuilt from the data in the project report. Runs in MATLAB and in GNU Octave without any toolbox.
clear; clc;

%% Data (base 100 MVA, nominal voltage 138 kV)
Sbase = 100;  Vbase = 138;  limit = 100;          % MVA, kV, MVA limit of every line

%        bus   V (pu)   Pgen   Qgen   Pload   Qload      (MW and Mvar)
bus = [   1     1.06      0      0      0       0        % slack bus: its power is a result
          2     1.00     80    110     12      10
          3     1.00      0      0      6      50
          4     1.00      0      0     56      60
          5     1.00      0      0     56      70 ];

%          from   to     R      X      B  (pu, B is the charging of the whole line)
branch = [   1     2    0.04   0.08   0.06
             1     3    0.02   0.04   0.05
             2     3    0.05   0.10   0.04
             2     4    0.03   0.18   0.04
             2     5    0.06   0.12   0.03
             3     4    0.07   0.14   0.02
             4     5    0.02   0.04   0.05 ];

slack = 1;
pv = [];        % buses whose voltage is held. Empty: the generator at bus 2 delivers a fixed 110 Mvar.
                % With pv = 2 it holds bus 2 at 1.00 pu instead.

%% Bus admittance matrix
n = size(bus, 1);  m = size(branch, 1);  Y = zeros(n);
for k = 1:m
    i = branch(k, 1);  j = branch(k, 2);
    y = 1 / complex(branch(k, 3), branch(k, 4));  b = complex(0, branch(k, 5) / 2);
    Y(i, i) = Y(i, i) + y + b;   Y(j, j) = Y(j, j) + y + b;
    Y(i, j) = Y(i, j) - y;       Y(j, i) = Y(j, i) - y;
end
G = real(Y);  B = imag(Y);

%% Newton-Raphson
Pset = (bus(:, 3) - bus(:, 5)) / Sbase;           % known power into the network at every bus
Qset = (bus(:, 4) - bus(:, 6)) / Sbase;
V = bus(:, 2);  d = zeros(n, 1);                  % start: voltages from the table, all angles zero
ang = setdiff(1:n, slack);                        % buses with unknown angle
mag = setdiff(ang, pv);                           % buses with unknown voltage

for iter = 0:20
    % power that the present voltages would give
    P = zeros(n, 1);  Q = zeros(n, 1);
    for i = 1:n
        for j = 1:n
            t = d(i) - d(j);
            P(i) = P(i) + V(i) * V(j) * (G(i, j) * cos(t) + B(i, j) * sin(t));
            Q(i) = Q(i) + V(i) * V(j) * (G(i, j) * sin(t) - B(i, j) * cos(t));
        end
    end
    mismatch = [Pset(ang) - P(ang); Qset(mag) - Q(mag)];
    if max(abs(mismatch)) < 1e-8, break; end

    % Jacobian matrix: how P and Q change with the angles and voltages
    J1 = zeros(n);  J2 = zeros(n);  J3 = zeros(n);  J4 = zeros(n);
    for i = 1:n
        for j = 1:n
            if i == j
                J1(i, i) = -Q(i) - B(i, i) * V(i)^2;        % dP/dangle
                J2(i, i) = P(i) / V(i) + G(i, i) * V(i);    % dP/dV
                J3(i, i) = P(i) - G(i, i) * V(i)^2;         % dQ/dangle
                J4(i, i) = Q(i) / V(i) - B(i, i) * V(i);    % dQ/dV
            else
                t = d(i) - d(j);
                J1(i, j) = V(i) * V(j) * (G(i, j) * sin(t) - B(i, j) * cos(t));
                J2(i, j) = V(i) * (G(i, j) * cos(t) + B(i, j) * sin(t));
                J3(i, j) = -V(i) * V(j) * (G(i, j) * cos(t) + B(i, j) * sin(t));
                J4(i, j) = V(i) * (G(i, j) * sin(t) - B(i, j) * cos(t));
            end
        end
    end
    J = [J1(ang, ang), J2(ang, mag); J3(mag, ang), J4(mag, mag)];
    x = J \ mismatch;                             % correction of angles and voltages
    d(ang) = d(ang) + x(1:numel(ang));
    V(mag) = V(mag) + x(numel(ang) + 1:end);
end
if max(abs(mismatch)) >= 1e-8, error('No solution found.'); end

%% Results
Pgen = P * Sbase + bus(:, 5);  Pgen(abs(Pgen) < 1e-4) = 0;
Qgen = Q * Sbase + bus(:, 6);  Qgen(abs(Qgen) < 1e-4) = 0;
fprintf('Solution after %d steps\n\n', iter);
fprintf('Bus   Voltage            Angle      Generation             Load\n');
for i = 1:n
    fprintf('%2d   %.5f pu %7.2f kV %7.2f deg %7.2f MW %7.2f Mvar %5.0f MW %4.0f Mvar\n', ...
        i, V(i), V(i) * Vbase, d(i) * 180 / pi, Pgen(i), Qgen(i), bus(i, 5), bus(i, 6));
end

U = V .* exp(complex(0, d));
fprintf('\nLine   Power into the line        Loss      Loading\n');
for k = 1:m
    i = branch(k, 1);  j = branch(k, 2);
    y = 1 / complex(branch(k, 3), branch(k, 4));  b = complex(0, branch(k, 5) / 2);
    Sij = U(i) * conj((U(i) - U(j)) * y + U(i) * b) * Sbase;
    Sji = U(j) * conj((U(j) - U(i)) * y + U(j) * b) * Sbase;
    fprintf('%d-%d   %6.2f MW %6.2f Mvar   %5.2f MW   %4.0f %%\n', i, j, real(Sij), imag(Sij), real(Sij + Sji), 100 * abs(Sij) / limit);
end

fprintf('\nGeneration %7.2f MW %7.2f Mvar\n', sum(Pgen), sum(Qgen));
fprintf('Load       %7.2f MW %7.2f Mvar\n', sum(bus(:, 5)), sum(bus(:, 6)));
fprintf('Losses     %7.2f MW %7.2f Mvar\n', sum(Pgen) - sum(bus(:, 5)), sum(Qgen) - sum(bus(:, 6)));

if isempty(pv)
    report = [1.06; 1.04596; 1.02844; 0.95828; 0.95029];    % PowerWorld results in the report
    fprintf('\nLargest difference to the voltages in the report: %.5f pu\n', max(abs(V - report)));
end
