# LED Chaser Circuit Using 555 Timer IC + 4017 IC

Ten LEDs light up one after another. An NE555 timer gives the clock, a CD4017 decade counter moves the light one LED further at every clock pulse, and a potentiometer sets the speed.

![The circuit on the breadboard with a 9 V battery, the two ICs, the potentiometer and the row of LEDs](Photo%20of%20the%20circuit.jpg)

**About these files:** the project was simulated in Proteus and built on a breadboard. The files here were drawn later from the report. Unlike the Proteus picture in the report, they include the LED resistor and the grounded reset pin.

## Files

| File type | What it is |
|---|---|
| `.kicad_sch` | The circuit for [KiCad](https://www.kicad.org) 7 or newer, which is free. |
| `.cir` | The same circuit as a netlist for [ngspice](https://ngspice.sourceforge.io), which is also free. `ngspice -b "LED Chaser Circuit Using 555 Timer IC + 4017 IC.cir"` runs it and prints the clock frequency, the time for one run and the LED current. |

## Circuit

![Schematic: NE555 as clock generator, CD4017 as counter, ten LEDs with one shared resistor](Circuit%20diagram.png)

- **Clock:** C1 charges through R1 and RV1 and discharges through RV1, always between one third and two thirds of the supply voltage.
- **Counter:** at every rising edge of the clock, the CD4017 switches to its next output. Pin 13 (clock inhibit) and pin 15 (reset) are at ground, so it never stops and starts again with D1 after D10.
- **LEDs:** only one output is high at a time, so one resistor is enough for all ten LEDs. With 1 kΩ, about 5 to 6 mA flow, depending on the LED color.

All parts together cost 275 TK, including the breadboard and the battery.

## Speed

```math
f = \frac{1.44}{(R_1 + 2\,R_{V1})\,C_1}
```

| Potentiometer RV1 | Clock frequency | Time per LED | One run through ten LEDs |
|---:|---:|---:|---:|
| 10 kΩ | 4.8 Hz | 0.21 s | 2.1 s |
| 5 kΩ | 7.2 Hz | 0.14 s | 1.4 s |
| 1 kΩ | 12 Hz | 0.08 s | 0.8 s |

The simulation gives the same values. This is the slowest setting, 10 kΩ:

![Clock and the ten LEDs over 2.5 seconds: one LED after the other is on, then it starts again](Timing%20diagram.png)

## If you build it

With the shared resistor, the LEDs that are off get up to 6 V in the reverse direction, and many LEDs are only rated for 5 V. One 1 kΩ resistor for each LED instead of R2 avoids this.

## More

- Full report: [PDF, 10 pages](https://talukderfahim.github.io/LED%20Chaser%20Circuit%20Using%20555%20Timer%20IC%20%2B%204017%20IC.pdf)
- Group project by three students. Their names are in the report.
- The circuit files may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
