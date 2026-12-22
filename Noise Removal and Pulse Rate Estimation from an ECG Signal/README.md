# Noise Removal and Pulse Rate Estimation from an ECG Signal

Removes the noise from a real ECG recording in two ways, then measures the heart rate in two ways, in Python.

## How it works

1. **Recording:** 65,536 samples at 128 samples per second, about 8.5 minutes.
2. **Butterworth filter:** band-pass of order 4 from 0.5 to 45 Hz. It runs forwards and backwards, so the peaks stay in place.
3. **Wavelet denoising:** `sym4` wavelet, four levels, soft thresholds.
4. **Heart rate from the beats:** the R peaks are located in the signal. 60 divided by the mean interval between them (RR interval) gives the beats per minute.
5. **Heart rate from the spectrum:** the strongest frequency between 0.5 and 3 Hz in the Welch spectrum, times 60.

## Result

| | Butterworth | Wavelet |
|---|---:|---:|
| Mean RR interval | 0.790 s | 0.790 s |
| Heart rate from the beats | 75.95 BPM | 75.95 BPM |
| Heart rate from the spectrum | 75.00 BPM | 75.00 BPM |

- The wavelet signal is smoother between the beats.
- Only the Butterworth filter removes the slow drift of the baseline. The wavelet method leaves the lowest frequencies as they are.
- The spectrum gives the heart rate only in steps of 3.75 BPM, which explains the small difference between the two values.

![Raw signal, both filtered signals with the detected R peaks, both histograms of the RR intervals and the spectra](ECG%20result.png)

## Run it

1. Download `ECGData.zip` from the repository [physionet_ECG_data](https://github.com/mathworks/physionet_ECG_data) by MathWorks. Unpack it and put `ECGData.mat` beside the script.
2. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the script:

   ```bash
   python Noise_Removal_and_Pulse_Rate_Estimation_from_an_ECG_Signal.py
   ```

It prints the four heart rates and shows the figure.

## Data

The file holds 162 recordings: 96 with arrhythmia, 30 with congestive heart failure and 36 with normal rhythm. The script uses the first one. It comes from the [MIT-BIH Arrhythmia Database](https://www.physionet.org/content/mitdb/) on PhysioNet and was prepared by MathWorks. The data are not part of this repository, because they have their own license.

- Moody GB, Mark RG. The impact of the MIT-BIH Arrhythmia Database. IEEE Eng in Med and Biol 20(3):45-50, 2001.
- Goldberger AL et al. PhysioBank, PhysioToolkit, and PhysioNet. Circulation 101(23):e215-e220, 2000.

## More

- Full report: [PDF, 11 pages](https://talukderfahim.github.io/Noise%20Removal%20and%20Pulse%20Rate%20Estimation%20from%20an%20ECG%20Signal.pdf)
- The code may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
