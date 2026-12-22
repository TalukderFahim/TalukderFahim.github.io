# Personal portfolio website

Source code of my portfolio: **https://talukderfahim.github.io/**

I am Md. Nazmul Hossan Talukder Fahim, an Electrical and Electronic Engineering (EEE) undergraduate at International Islamic University Chittagong (IIUC).

## What the page shows

- Overview, approach, education, skills, projects, leadership and contact on one page
- Every project with its key data and the full report as a PDF
- A 3D landscape behind the page: from a hydro power station along a 132 kV line to a substation and the city. It is drawn in the browser with WebGL 2, without any library
- Small moving drawings: phasor and sine wave, bridge rectifier, pulse-width modulation, transformer

## Project code

| Project | Language | Folder |
|---|---|---|
| Design of an Integrated Circuit (IC) for Comparison of Two Binary Digits | LTspice | [`cmos-comparator`](cmos-comparator) |
| DC Gear Motor Position Control Using a PID Controller | MATLAB | [`dc-motor-pid`](dc-motor-pid) |
| Noise Removal and Pulse Rate Estimation from an ECG Signal | Python | [`ecg-pulse-rate`](ecg-pulse-rate) |
| Speech Enhancement Using Spectral Subtraction with FIR and IIR Filters | Python | [`speech-enhancement`](speech-enhancement) |
| End-to-End Digital Communication System Using Python | Python | [`bpsk-ber-simulation`](bpsk-ber-simulation) |
| Load Flow Analysis Using Any Suitable Load Flow Method | MATLAB | [`ieee-5-bus-load-flow`](ieee-5-bus-load-flow) |
| Hybrid Analog Circuit Analysis Using Circuit-Simulation Techniques | LTspice | [`rlc-resonance`](rlc-resonance) |
| Automatic Fire Extinguisher System | KiCad | [`fire-extinguisher`](fire-extinguisher) |
| LED Chaser Circuit Using 555 Timer IC + 4017 IC | KiCad | [`led-chaser`](led-chaser) |
| Tone Burst Generator | KiCad | [`tone-burst-generator`](tone-burst-generator) |
| Budget for Completing the Six-Story Building | AutoCAD | [`building-design`](building-design) |

## Files

| File | What it is |
|---|---|
| `index.html` | The whole website: content, styles and scripts in one file |
| `Picsart_26-04-09_15-19-53-458.jpg` | Portrait |
| `*.pdf` | Project reports, named like the projects and linked from the project cards |
| `cmos-comparator/`, `dc-motor-pid/`, `ecg-pulse-rate/`, `speech-enhancement/`, `bpsk-ber-simulation/`, `ieee-5-bus-load-flow/`, `rlc-resonance/`, `fire-extinguisher/`, `led-chaser/`, `tone-burst-generator/`, `building-design/` | Code, figures and descriptions of these projects |

## How to change it

- **Add a skill:** copy one `<li>` in the Skills section and change the text. Numbers and counts update themselves.
- **Add a project:** copy one `<article class="pc">` in the Projects section and set its group in `data-g`. The filter buttons count by themselves.
- **Publish:** upload the changed `index.html`. GitHub Pages shows it after a minute or two. Upload the file instead of copying its text, because long texts can be cut off.

## Contact

- **LinkedIn:** https://www.linkedin.com/in/fahimtalukder06
- **Facebook:** https://www.facebook.com/share/19kDg2MuKD/
- **Instagram:** https://www.instagram.com/fahimtalukder06
