# Hybrid analog circuit and resonance analysis

Simulates a circuit with a DC source, an AC source, an inductor, a capacitor with a load resistor, and a diode: operating point, transient response and frequency response.

**About these files:** the project was done in NI Multisim, but the original file is lost. The files here were rebuilt later from the circuit in the report.

![The circuit in Multisim: V1 and V2 in series with R1 and L1, and C1, R2 and the diode D1 in parallel](circuit.png)

## Files

| File | What it is |
|---|---|
| `rlc_diode.asc` | The circuit for [LTspice](https://www.analog.com/ltspice), which is free. It shows the frequency response for five values of R1. |
| `rlc_diode.cir` | The same circuit as a netlist for [ngspice](https://ngspice.sourceforge.io), which is also free. `ngspice -b rlc_diode.cir` runs all analyses and prints the results. |

## Operating point and transient response

- At the operating point, the capacitor has 2.5 V and the inductor carries 2.5 mA. The diode is reverse-biased and carries no current.
- With the 1 kHz source, the capacitor voltage swings by ±0.15 V around 2.5 V and the inductor current by ±0.97 mA around 2.5 mA. The voltage never comes near 0 V, so the diode stays off.

![Capacitor voltage and inductor current over 5 ms](transient.png)

## Frequency response

![Frequency response for five values of R1. Only 10 ohm gives a resonance peak](frequency_response.png)

| R1 | Damping ratio | Resonance peak | -3 dB frequency |
|---:|---:|---|---:|
| 10 Ω | 0.17 | 2.9 times at 4.9 kHz | 7.69 kHz |
| 100 Ω | 1.52 | none | 1.94 kHz |
| 500 Ω | 6.47 | none | 480 Hz |
| 1 kΩ | 11.2 | none | 319 Hz |
| 2 kΩ | 18.3 | none | 239 Hz |

A larger R1 gives more damping and a narrower band. With 1 kΩ, as in the circuit, there is no resonance at all. A peak only appears when R1 is below about 45 Ω.

The load resistor R2 is parallel to the capacitor. This gives the natural frequency and the damping ratio:

```math
\omega_0 = \sqrt{\frac{1 + R_1/R_2}{L_1 C_1}} \qquad \zeta = \frac{1}{2\,\omega_0}\left(\frac{R_1}{L_1} + \frac{1}{R_2 C_1}\right)
```

## Differences from the report

The calculations were checked again when the circuit was rebuilt. Three points are corrected here:

1. The report calculates with L1 = 10 mH, but the circuit and its Multisim curves have 1 mH. L1 and C1 alone give 5.03 kHz, not 1.59 kHz.
2. The report adds R2 to R1 as if both were in series. R2 is parallel to the capacitor, so the damping ratios and the bandwidths are different.
3. A larger R1 makes the band narrower, not wider.

## More

- Full report: [PDF, 6 pages](https://talukderfahim.github.io/EEE-3508_CEP_ET233053.pdf)
- All my projects: https://talukderfahim.github.io/
