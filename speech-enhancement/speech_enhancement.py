import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# 1. Input: Read the audio file
# Ensure 'Sample_2_Highway.wav' is in your current working directory
file_path = 'Sample_2_Highway.wav'
sample_rate, data = wavfile.read(file_path)

# If the audio is stereo (2 channels), convert it to mono/Removing one channel for easier DSP
if len(data.shape) > 1:
    print("Converting stereo to mono...")
    data = data[:, 0]

print(f"Sample Rate: {sample_rate} Hz")
print(f"Total Samples: {len(data)}")

# ---------------------------------------------------------
# STAGE 1: FIR Bandpass Filter
# ---------------------------------------------------------

def create_fir_bandpass(taps, f_low, f_high, fs):
    # Force the number of taps to be odd (Type I FIR filter requirement)
    if taps % 2 == 0:
        taps += 1

    M = taps - 1
    # Create an array of n values centered at 0: [-M/2, ..., 0, ..., M/2]
    n = np.arange(-M//2, M//2 + 1)

    # Convert analog frequencies (Hz) to normalized angular frequencies (radians/sample)
    w1 = 2 * np.pi * f_low / fs
    w2 = 2 * np.pi * f_high / fs

    # Initialize the impulse response array
    h = np.zeros(taps)

    # Calculate the ideal impulse response
    for i, idx in enumerate(n):
        if idx == 0:
            h[i] = (w2 - w1) / np.pi
        else:
            h[i] = (np.sin(w2 * idx) - np.sin(w1 * idx)) / (np.pi * idx)

    # Calculate the Hamming Window
    window = 0.54 + 0.46 * np.cos(2 * np.pi * n / M)

    # Multiply ideal response by the window
    h_windowed = h * window

    return h_windowed

print("Designing FIR Filter...")
# Parameters for Human Speech
num_taps = 401
low_cut = 100   # Hz
high_cut = 4000 # Hz

fir_coefficients = create_fir_bandpass(num_taps, low_cut, high_cut, sample_rate)

print("Applying FIR Filter to audio (Convolution)...")
# Apply the filter using numpy's fast convolution
filtered_data = np.convolve(data, fir_coefficients, mode='same')
filtered_data_int16 = np.int16(np.clip(filtered_data, -32768, 32767))

output_path_1 = 'output_audio_1_fir.wav'
wavfile.write(output_path_1, sample_rate, filtered_data_int16)
print(f"Stage 1 audio saved to {output_path_1}")


# ---------------------------------------------------------
# STAGE 2: Spectral Subtraction (From Scratch)
# ---------------------------------------------------------
print("Applying Spectral Subtraction...")

# 1. Initialize framing configurations for 48kHz audio (~21.3ms blocks)
frame_size = 1024
hop_size = 512  # Creates a clean 50% overlap framework
analysis_window = np.hamming(frame_size)

# 2. Algorithmic tuning knobs
alpha = 2  # Over-subtraction parameter to suppress noise fluctuations
beta = 0.08  # Spectral floor parameter to mask musical noise anomalies

# 3. Step A: Profile background noise using early unvoiced segments directly from Stage 1
num_noise_frames = 12
noise_magnitudes = []

for f in range(num_noise_frames):
    start = f * hop_size
    end = start + frame_size
    if end <= len(filtered_data):
        noise_frame = filtered_data[start:end] * analysis_window
        noise_fft = np.fft.fft(noise_frame)
        noise_magnitudes.append(np.abs(noise_fft))

# Average spectral profile of the environment noise
avg_noise_magnitude = np.mean(noise_magnitudes, axis=0)

# 4. Step B: Process the entire timeline via STFT and apply subtraction
spec_sub_output = np.zeros_like(filtered_data, dtype=float)
window_weight_sum = np.zeros_like(filtered_data, dtype=float)

for start_idx in range(0, len(filtered_data) - frame_size + 1, hop_size):
    end_idx = start_idx + frame_size

    # Extract current windowed chunk
    speech_frame = filtered_data[start_idx:end_idx] * analysis_window

    # Convert to frequency domain
    speech_fft = np.fft.fft(speech_frame)
    magnitude = np.abs(speech_fft)
    phase = np.angle(speech_fft)

    # Core mathematical subtraction: |Y| = |X| - alpha * |N|
    subtracted_magnitude = magnitude - (alpha * avg_noise_magnitude)

    # Enforce spectral floor boundary conditions to remove musical noise artifacts
    floor_mask = subtracted_magnitude < (beta * magnitude)
    subtracted_magnitude[floor_mask] = beta * magnitude[floor_mask]

    # Reassemble complex frequency data using clean magnitude and saved phase
    reconstructed_fft = subtracted_magnitude * np.exp(1j * phase)

    # Inverse FFT to pull the chunk back to time-domain representation
    clean_time_frame = np.real(np.fft.ifft(reconstructed_fft))

    # Step C: Overlap-Add reconstruction mapping
    spec_sub_output[start_idx:end_idx] += clean_time_frame * analysis_window
    window_weight_sum[start_idx:end_idx] += analysis_window ** 2

# Standardize OLA distribution map to prevent structural scaling variations
window_weight_sum[window_weight_sum == 0] = 1.0
spec_sub_output /= window_weight_sum

# Final safety check and integer normalization pass
spec_sub_output_int16 = np.int16(np.clip(spec_sub_output, -32768, 32767))

output_path_2 = 'output_audio_2_specsub.wav'
wavfile.write(output_path_2, sample_rate, spec_sub_output_int16)
print(f"Stage 2 audio saved to {output_path_2}")


# ---------------------------------------------------------
# STAGE 3: IIR Low-Pass Smoothing Filter (From Scratch)
# ---------------------------------------------------------
print("Applying IIR Low-Pass Filter...")

# 1. Setup smoothing parameters
fc_iir = 3500.0
dt = 1.0 / sample_rate
tau = 1.0 / (2 * np.pi * fc_iir)

# Compute the alpha coefficient for the single-pole difference equation
alpha_iir = dt / (tau + dt)

# 2. Process data sample-by-sample via recursive feedback loop
iir_output = np.zeros_like(spec_sub_output)
previous_y = 0.0  # Tracks y[n-1] initialization boundary

for n in range(len(spec_sub_output)):
    # Standard IIR single-pole difference equation
    current_y = (alpha_iir * spec_sub_output[n]) + ((1.0 - alpha_iir) * previous_y)
    iir_output[n] = current_y
    previous_y = current_y

# Normalize and scale directly into signed 16-bit space
final_smoothed_int16 = np.int16(np.clip(iir_output, -32768, 32767))

output_path_3 = 'output_audio_3_final.wav'
wavfile.write(output_path_3, sample_rate, final_smoothed_int16)
print(f"Final completely smoothed audio saved to {output_path_3}")


# ---------------------------------------------------------
# 4. Verification: Plot the complete pipeline output
# ---------------------------------------------------------
time = np.arange(len(data)) / sample_rate

plt.figure(figsize=(12, 10))
plt.suptitle("Audio Sample -2, Environment: Beside Highway", fontsize = 16)
# Plot 1: Original Audio
plt.subplot(4, 1, 1)
plt.plot(time, data, color='blue', alpha=0.7)
plt.title('Original Speech Signal')
plt.ylabel('Amplitude')
plt.grid(True)

# Plot 2: After FIR Bandpass Filter
plt.subplot(4, 1, 2)
plt.plot(time, filtered_data_int16, color='orange', alpha=0.7)
plt.title('Stage 1: After FIR Bandpass Filter (100Hz - 4000Hz)')
plt.ylabel('Amplitude')
plt.grid(True)

# Plot 3: After Spectral Subtraction
plt.subplot(4, 1, 3)
plt.plot(time, spec_sub_output_int16, color='purple', alpha=0.7)
plt.title('Stage 2: After Spectral Subtraction')
plt.ylabel('Amplitude')
plt.grid(True)

# Plot 4: After IIR Smoothing Low-Pass Filter
plt.subplot(4, 1, 4)
plt.plot(time, final_smoothed_int16, color='crimson', alpha=0.7)
plt.title('Stage 3: After IIR Low-Pass Smoothing Filter')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)

plt.tight_layout()
plt.show()
