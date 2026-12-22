import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erfc

N = int(1e5)

EbN0_dB = np.arange(0, 14, 2)
simBer = np.zeros(len(EbN0_dB))
data = np.random.randint(0, 2, N)
tx = 2 * data - 1

for i, db_val in enumerate(EbN0_dB):
    EbN0 = 10**(db_val / 10.0)
    N0 = 1.0 / EbN0
    noise = np.random.normal(0, np.sqrt(N0 / 2.0), N)
    rx = tx + noise
    dataHat = rx > 0
    simBer[i] = np.mean(data != dataHat)
theoryBer = 0.5 * erfc(np.sqrt(10**(EbN0_dB / 10.0)))

print("Results Summary:")
print(f"{'Eb/N0 (dB)':<12}{'Simulated BER':<16}{'Theoretical BER':<16}")
print("-" * 45)
for db, sim, th in zip(EbN0_dB, simBer, theoryBer):
    print(f"{db:<12}{sim:<16.5f}{th:<16.5f}")

plt.figure(figsize=(8, 6))
plt.semilogy(EbN0_dB, theoryBer, 'b-', linewidth=2, label='Theoretical Curve')
plt.semilogy(EbN0_dB, simBer, 'ro--', markersize=6, label='Simulated Data Points')
plt.xlabel('$E_b/N_0$ (dB)', fontsize=11)
plt.ylabel('Bit Error Rate (BER)', fontsize=11)
plt.title('BER vs $E_b/N_0$ Performance for BPSK', fontsize=12)
plt.legend(loc='upper right')
plt.grid(True, which="both", linestyle=":", alpha=0.7)
plt.show()
