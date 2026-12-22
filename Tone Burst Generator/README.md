# Tone Burst Generator

Press the button, and a short tone comes out of the speaker. An NE555 timer makes the tone, a 2N2222 transistor drives the speaker, and a capacitor keeps the tone going for a moment after the button is released.

![The finished circuit on a perforated board with a 9 V battery and a small speaker](Photo%20of%20the%20circuit.jpg)

[Video of the circuit](https://youtube.com/shorts/0nkjljsExag)

**About these files:** the circuit was built on a perforated board. The files here were drawn later from the report, with the values of its parts list.

## Files

| File type | What it is |
|---|---|
| `.kicad_sch` | The circuit for [KiCad](https://www.kicad.org) 7 or newer, which is free. |
| `.cir` | The same circuit as a netlist for [ngspice](https://ngspice.sourceforge.io), which is also free. `ngspice -b "Tone Burst Generator.cir"` runs it and prints the frequency, the start and end of the tone and the speaker current. |

## Circuit

![Schematic: push button and hold circuit, NE555, transistor and speaker](Circuit%20diagram.png)

- **Button:** as long as the reset pin of the NE555 (pin 4) is at ground, there is no tone. Pressing the button connects it to 9 V, and the timer starts to oscillate.
- **Burst:** the button also charges C2 through R3. After it is released, C2 keeps the reset pin high until it has discharged through R4 to about 0.7 V. With 10 kΩ this takes up to about 2 seconds. With 100 kΩ it would take about 10 times as long.
- **Tone:** R1, R2 and C1 set the frequency. C3 keeps the control voltage of the timer steady.
- **Speaker:** the output of the timer switches the transistor through R5, and R6 limits the current.

All parts together cost 187 TK, including the battery and the board.

## Tone

```math
f = \frac{1.44}{(R_1 + 2\,R_2)\,C_1}
```

| R2 | C1 | Tone |
|---:|---:|---:|
| 47 kΩ | 0.01 µF | 1.5 kHz |
| 22 kΩ | 0.01 µF | 3.2 kHz |
| 47 kΩ | 0.1 µF | 150 Hz |

The first line is this circuit. In the simulation the button is pressed for 0.3 seconds, and the tone stops 1.7 seconds after it is released:

![Button, reset voltage and tone over 2.5 seconds, and the speaker current over 3 milliseconds](Tone%20and%20speaker%20current.png)

## If you build it

- **Louder:** a smaller R5 gives the transistor more current. With 10 kΩ instead of 100 kΩ, about six times the current flows through the speaker. R6 should then be a 0.5 W resistor.
- **Burst length:** the reset pin of a real NE555 takes a small current itself, so the tone may last a little shorter or longer than calculated.

## More

- Full report: [PDF, 4 pages](https://talukderfahim.github.io/Tone%20Burst%20Generator.pdf)
- The circuit files may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
