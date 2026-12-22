# Load Flow Analysis Using Any Suitable Load Flow Method

Calculates the voltages, power flows and losses in a 138 kV network with two generators, four loads and seven lines.

**About these files:** the project was done in PowerWorld, but its original files are lost. The script and the case file here were rebuilt later from the data in the report. They give the same results.

![Single-line diagram of the five buses with the calculated voltages and power flows](Single-line%20diagram.png)

The arrows show the direction of the active power. Every value is given where the power enters the line.

## Files

| File type | What it is |
|---|---|
| `.m` | Load flow with the Newton-Raphson method, written out step by step. Runs in MATLAB and in the free [GNU Octave](https://octave.org), without any toolbox. |
| `.raw` | The same network as a PSS/E case, version 33. PowerWorld and other power system programs can open this format. It was tested with MATPOWER and ANDES. It contains no drawing. |

## Data

Base 100 MVA, line limit 100 MVA. The network has the layout of the well-known 5-bus example; the loads and line values were chosen for this project.

| Bus | Type | Generation | Load |
|:-:|---|---:|---:|
| 1 | Slack, 1.06 pu | result | |
| 2 | Generator | 80 MW, 110 Mvar | 12 MW, 10 Mvar |
| 3 | Load | | 6 MW, 50 Mvar |
| 4 | Load | | 56 MW, 60 Mvar |
| 5 | Load | | 56 MW, 70 Mvar |

| Line | R (pu) | X (pu) | B (pu) |
|:-:|---:|---:|---:|
| 1-2 | 0.04 | 0.08 | 0.06 |
| 1-3 | 0.02 | 0.04 | 0.05 |
| 2-3 | 0.05 | 0.10 | 0.04 |
| 2-4 | 0.03 | 0.18 | 0.04 |
| 2-5 | 0.06 | 0.12 | 0.03 |
| 3-4 | 0.07 | 0.14 | 0.02 |
| 4-5 | 0.02 | 0.04 | 0.05 |

## Result

| | Report (PowerWorld) | Script |
|---|---:|---:|
| Voltage at bus 1 | 1.06000 pu | 1.06000 pu |
| Voltage at bus 2 | 1.04596 pu | 1.04596 pu |
| Voltage at bus 3 | 1.02844 pu | 1.02844 pu |
| Voltage at bus 4 | 0.95828 pu | 0.95828 pu |
| Voltage at bus 5 | 0.95029 pu | 0.95028 pu |
| Slack generator | 57.18 MW, 67.51 Mvar | 57.18 MW, 67.51 Mvar |
| Losses | 7.18 MW, -12.49 Mvar | 7.18 MW, -12.49 Mvar |

- Bus 5 has the lowest voltage. Its line from bus 2 carries the highest load, 77% of the limit.
- The reactive losses are negative, because the line capacitances supply 30.0 Mvar and the line reactances use only 17.5 Mvar.

## Fixed reactive power at bus 2

As in the PowerWorld run, the generator at bus 2 delivers a fixed 110 Mvar. The voltage there is therefore a result, 1.046 pu. To hold it at 1.0 pu like at a normal PV bus, set `pv = 2` in the script. The generator then delivers only 13.1 Mvar, and the voltage at bus 5 drops to 0.908 pu.

## More

- Full report: [PDF, 6 pages](https://talukderfahim.github.io/Load%20Flow%20Analysis%20Using%20Any%20Suitable%20Load%20Flow%20Method.pdf)
- Group project by four students. Their names are in the report.
- The script and the case file may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
