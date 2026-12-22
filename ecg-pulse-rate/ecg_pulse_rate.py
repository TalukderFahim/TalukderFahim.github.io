import numpy as np
import scipy.io as sio
from scipy.signal import butter, filtfilt, find_peaks, welch
import pywt
import matplotlib.pyplot as plt

mat_data = sio.loadmat('ECGData.mat')
ecg_matrix = mat_data['ECGData']['Data'][0, 0]
raw_ecg = ecg_matrix[0, :]
fs = 128

def apply_butterworth(signal,
                      fs,
                      lowcut=0.5,
                      highcut=45.0,
                      order=4):
    nyq = 0.5 * fs

    b, a = butter(
        order,
        [lowcut / nyq,
         highcut / nyq],
        btype='band'
    )
    return filtfilt(b, a, signal)

def apply_wavelet(signal,
                  wavelet='sym4',
                  level=4):
    coeffs = pywt.wavedec(
        signal,
        wavelet,
        level=level
    )
    sigma = np.median(np.abs(coeffs[-1])) / 0.6745

    uthresh = sigma * np.sqrt(
        2 * np.log(len(signal))
    )
    coeffs_thresh = [coeffs[0]]
    coeffs_thresh += [
        pywt.threshold(
            c,
            value=uthresh,
            mode='soft'
        )
        for c in coeffs[1:]
    ]
    return pywt.waverec(
        coeffs_thresh,
        wavelet
    )

butter_ecg = apply_butterworth(
    raw_ecg,
    fs
)
wavelet_ecg = apply_wavelet(
    raw_ecg
)
peaks_butter, _ = find_peaks(
    butter_ecg,
    distance=fs * 0.5,
    prominence=0.4
)
peaks_wavelet, _ = find_peaks(
    wavelet_ecg,
    distance=fs * 0.5,
    prominence=0.4
)
rr_butter = np.diff(
    peaks_butter
) / fs
rr_wavelet = np.diff(
    peaks_wavelet
) / fs
heart_rate_rr_butter = (
    60 / np.mean(rr_butter)
)
heart_rate_rr_wavelet = (
    60 / np.mean(rr_wavelet)
)
print(
    f"Heart Rate (RR Method - Butterworth): "
    f"{heart_rate_rr_butter:.2f} BPM"
)
print(
    f"Heart Rate (RR Method - Wavelet): "
    f"{heart_rate_rr_wavelet:.2f} BPM"
)
freq_butter, psd_butter = welch(
    butter_ecg,
    fs=fs,
    nperseg=2048
)
freq_wavelet, psd_wavelet = welch(
    wavelet_ecg,
    fs=fs,
    nperseg=2048
)
mask_butter = (
    (freq_butter >= 0.5) &
    (freq_butter <= 3.0)
)
mask_wavelet = (
    (freq_wavelet >= 0.5) &
    (freq_wavelet <= 3.0)
)
dominant_freq_butter = (
    freq_butter[mask_butter]
    [
        np.argmax(
            psd_butter[mask_butter]
        )
    ]
)
dominant_freq_wavelet = (
    freq_wavelet[mask_wavelet]
    [
        np.argmax(
            psd_wavelet[mask_wavelet]
        )
    ]
)
heart_rate_psd_butter = (
    dominant_freq_butter * 60
)
heart_rate_psd_wavelet = (
    dominant_freq_wavelet * 60
)
print(
    f"Heart Rate (PSD Method - Butterworth): "
    f"{heart_rate_psd_butter:.2f} BPM"
)
print(
    f"Heart Rate (PSD Method - Wavelet): "
    f"{heart_rate_psd_wavelet:.2f} BPM"
)

zoom = 1000
plt.figure(figsize=(12, 18))
plt.subplot(6, 1, 1)
plt.plot(
    raw_ecg[:zoom],
    color='gray'
)
plt.title(
    "1. Raw Unfiltered Arrhythmia ECG Signal",
    fontsize=11,
    weight='bold'
)
plt.ylabel("Amplitude (mV)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.subplot(6, 1, 2)
plt.plot(
    butter_ecg[:zoom],
    color='blue'
)
b_visible = peaks_butter[
    peaks_butter < zoom
]
plt.scatter(
    b_visible,
    butter_ecg[b_visible],
    color='red',
    s=35
)
plt.title(
    "2. Filtered Signal: IIR Butterworth Bandpass",
    fontsize=11,
    weight='bold'
)
plt.ylabel("Amplitude (mV)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.subplot(6, 1, 3)
plt.hist(
    rr_butter,
    bins=25,
    color='royalblue',
    edgecolor='black',
    alpha=0.85
)
plt.axvline(
    np.mean(rr_butter),
    color='red',
    linestyle='--',
    linewidth=1.5,
    label=f'Mean RR: {np.mean(rr_butter):.2f}s'
)
plt.title(
    "3. RR Intervals for IIR Butterworth",
    fontsize=11,
    weight='bold'
)
plt.xlabel("Interval Duration (Seconds)")
plt.ylabel("Frequency (Count)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.3)
plt.subplot(6, 1, 4)
plt.plot(
    wavelet_ecg[:zoom],
    color='green'
)
w_visible = peaks_wavelet[
    peaks_wavelet < zoom
]
plt.scatter(
    w_visible,
    wavelet_ecg[w_visible],
    color='red',
    s=35
)
plt.title(
    "4. Filtered Signal: Wavelet Denoising",
    fontsize=11,
    weight='bold'
)

plt.ylabel("Amplitude (mV)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.subplot(6, 1, 5)
plt.hist(
    rr_wavelet,
    bins=25,
    color='seagreen',
    edgecolor='black',
    alpha=0.85
)
plt.axvline(
    np.mean(rr_wavelet),
    color='red',
    linestyle='--',
    linewidth=1.5,
    label=f'Mean RR: {np.mean(rr_wavelet):.2f}s'
)
plt.title(
    "5. RR Intervals for Wavelet Denoising",
    fontsize=11,
    weight='bold'
)
plt.xlabel("Interval Duration (Seconds)")
plt.ylabel("Frequency (Count)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.3)
plt.subplot(6, 1, 6)
plt.semilogy(
    freq_butter,
    psd_butter,
    label='Butterworth PSD'
)
plt.semilogy(
    freq_wavelet,
    psd_wavelet,
    label='Wavelet PSD'
)
plt.xlim(0, 5)
plt.title(
    "6. Welch Power Spectral Density Analysis",
    fontsize=11,
    weight='bold'
)
plt.xlabel("Frequency (Hz)")
plt.ylabel("PSD")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
