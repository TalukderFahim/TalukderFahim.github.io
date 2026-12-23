# Design of an SCR-Based Fastest Finger First Quiz System with a Custom AC-DC Linear Power Supply

A quiz circuit for two players. The first press lights up that player's LED and blocks the other button until the reset. There is no microcontroller: two SCRs remember the press, and two transistors do the blocking. The power supply from 220 V AC to 9 V DC is part of the project.

![The finished circuit on a perforated board: buttons and LEDs of the two players on the left, regulator and capacitor on the right, transformer and mains plug below](Photo%20of%20the%20circuit.jpg)

**About these files:** the project was simulated in Proteus and soldered on a perforated board. The files here were drawn later from the report and show the whole circuit on one sheet.

## Files

| File type | What it is |
|---|---|
| `.kicad_sch` | The circuit for [KiCad](https://www.kicad.org) 7 or newer, which is free. |
| `.cir` | The same circuit as a netlist for [ngspice](https://ngspice.sourceforge.io), which is also free. `ngspice -b "SCR-Based Fastest Finger First Quiz System.cir"` runs it and prints the voltages, the load current and the LED currents. |

## Circuit

![Schematic: transformer, bridge rectifier, capacitor and regulator above; below, one SCR with button and LED for each player and two transistors that block the other side](Circuit%20diagram.png)

- **Power supply:** the transformer turns the mains voltage into about 12 V AC. Four diodes rectify it, C1 smooths it to about 16 V, and the LM7809 holds the output at 9 V.
- **First press:** the button sends a small current into the gate of the SCR. The SCR switches on, stays on after the button is released, and its LED lights up.
- **Lockout:** the same SCR switches on a transistor, Q1 or Q2, that holds the gate of the other SCR at about 0.1 V. That is far below the 0.7 V or so that it needs, so the second press does nothing.
- **Reset:** this button is normally closed and sits in the 9 V line. Pressing it interrupts the current, and the SCR switches off.

All parts together cost about 401 TK, including the transformer and the board.

## A quiz round

![Player 1 presses first and the red LED stays on until the reset, although player 2 presses as well. After the reset it is the other way round with the green LED](Timing%20diagram.png)

The two simulations agree:

| | Proteus | ngspice |
|---|---:|---:|
| Transformer, one winding | 12.8 V AC | 12.8 V AC |
| Filter capacitor | 16.3 V | 16.4 V |
| Load current with one LED on | 7.67 mA | 7.66 to 7.86 mA |

In the ngspice file, the SCR is as weak as its data sheet allows: it needs 0.2 mA to fire and 5 mA to stay on. The lockout still works, even if the second player presses only 0.01 ms later.

## If you build it

- **Mains voltage:** everything on the left of the transformer carries 220 V. Insulate it well, add a fuse, and never connect it to the 9 V side. The ground sign on that side in the Proteus picture of the report is only there for the simulation.
- **Transformer:** use one of the two 12 V windings, as drawn. Both in series would give more than 30 V after the rectifier, too much for a 25 V capacitor.
- **LED resistors:** keep R6 and R8 at 1 kΩ. The current through the LED also keeps the SCR on. In the simulation, 1.5 kΩ is already too much for the weakest SCR.
- **Button resistors:** R1 or R4 gets about 0.3 W while a blocked player holds the button. Use 0.5 W types, or 1 kΩ, which still fires the SCR safely.

## More

- Full report: [PDF, 8 pages](https://talukderfahim.github.io/Design%20of%20an%20SCR-Based%20Fastest%20Finger%20First%20Quiz%20System%20with%20a%20Custom%20AC-DC%20Linear%20Power%20Supply.pdf)
- Group project by two students. Their names are in the report.
- The circuit files may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
