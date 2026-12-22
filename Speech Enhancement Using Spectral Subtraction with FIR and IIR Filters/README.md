# Speech Enhancement Using Spectral Subtraction with FIR and IIR Filters

Reduces steady background noise in a recorded voice, in Python. All filters are written from their equations, without ready-made filter functions.

![Spectrogram of the recording beside a highway, before and after the three stages](Spectrogram%20before%20and%20after.png)

## How it works

| Stage | What it does | Settings |
|---|---|---|
| 1. FIR bandpass | Keeps the speech band | 401 taps, Hamming window, 100 to 4000 Hz |
| 2. Spectral subtraction | Takes the noise spectrum from the first 12 frames and subtracts it from every frame. The phase stays unchanged. | Frames of 1024 samples with half overlap, `alpha = 2`, `beta = 0.08` |
| 3. IIR low-pass | Smooths what is left | First order, designed for 3500 Hz |

`alpha` is how many times the noise is subtracted. `beta` is the share of the signal that always stays. It reduces the leftover tones known as musical noise.

## Run it

1. Download `0. Sample_2_Highway.wav` from the folder `Sample_2` in the [project files on Google Drive](https://drive.google.com/drive/folders/10HAkdlMMUKrnHnbJ0ZmSqCppioVBR_jR). Save it beside the script as `Sample_2_Highway.wav`.
2. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the script:

   ```bash
   python Speech_Enhancement_Using_Spectral_Subtraction_with_FIR_and_IIR_Filters.py
   ```

It saves a WAV file after each stage and shows the four signals. `Spectrogram_before_and_after.py` does the same and then draws the picture above. For another recording, change `file_path` and the title of the figure.

## Result

![Recording beside a highway: the original signal and the signal after each stage](Waveforms%20after%20each%20stage.png)

Tested with three recordings: at home, beside a highway and in a busy street. The clearest result is beside the highway, where the noise is steady. The saved result for the busy street was made with `alpha = 4`, the other two with `alpha = 2`.

**Limits:** the first 12 frames, about 0.15 seconds, must contain only background noise. If a recording starts with silence, the noise estimate is too small. Noise that changes quickly, like street traffic, is hardly reduced.

## More

- Full report: [PDF, 20 pages](https://talukderfahim.github.io/Speech%20Enhancement%20Using%20Spectral%20Subtraction%20with%20FIR%20and%20IIR%20Filters.pdf)
- Group project by three students. Their names are in the report. The code belongs to the whole group, so please ask before you use it.
- All my projects: https://talukderfahim.github.io/
