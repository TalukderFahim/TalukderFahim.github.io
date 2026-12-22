# Spectrograms before and after the whole pipeline.
# The import runs the speech enhancement first.
import numpy as np
import matplotlib.pyplot as plt
from Speech_Enhancement_Using_Spectral_Subtraction_with_FIR_and_IIR_Filters import data, iir_output, sample_rate

def spec_db(x, n=1024, hop=512):
    w = np.hamming(n)
    frames = [x[i:i+n] * w for i in range(0, len(x) - n + 1, hop)]
    return 20 * np.log10(np.abs(np.fft.rfft(frames, axis=1)).T + 1e-6)

sample_title = "Audio Sample -2, Environment: Beside Highway"
out_png = 'Spectrogram before and after.png'

orig = data.astype(float)
ref = spec_db(orig).max()

fig, ax = plt.subplots(2, 1, figsize=(12, 7), sharex=True)
fig.suptitle(sample_title, fontsize=16)
for a, x, title in zip(ax, [orig, iir_output], ['Before', 'After (Full Pipeline)']):
    im = a.imshow(spec_db(x) - ref, origin='lower', aspect='auto', cmap='magma', extent=[0, len(x)/sample_rate, 0, sample_rate/2], vmin=-70, vmax=0)
    a.set_ylim(0, 5000)
    a.set_ylabel('Frequency (Hz)')
    a.set_title(title)
ax[1].set_xlabel('Time (s)')
fig.colorbar(im, ax=ax, label='dB')
plt.savefig(out_png, dpi=200)
plt.show()
