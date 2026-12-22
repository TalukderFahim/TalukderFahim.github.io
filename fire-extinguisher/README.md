# Automatic fire extinguisher

An infrared receiver sees the flame, a BC547 transistor switches on a small water pump, and a green LED lights up. Once the fire is out, the system goes back to standby by itself. It needs no microcontroller and no program.

| Fire detected | Fire out |
|---|---|
| ![The paper burns, the green LED is on and water runs from the tube](photo_fire.jpg) | ![The burnt paper after the fire, the LED is off](photo_after.jpg) |

**About these files:** the prototype was built and tested, and its circuit was drawn in Proteus. The files here were drawn later from the report. Only the direction of the LED differs from the circuit diagram in the report: here it is drawn so that it lights up.

## Files

| File | What it is |
|---|---|
| `fire_extinguisher.kicad_sch` | The circuit for [KiCad](https://www.kicad.org) 7 or newer, which is free. |
| `fire_extinguisher.cir` | The same circuit as a netlist for [ngspice](https://ngspice.sourceforge.io), which is also free. `ngspice -b fire_extinguisher.cir` runs it and prints the sensor current at which the pump starts and the LED lights up. |

## Circuit

![Schematic: battery, infrared receiver, three resistors, BC547, water pump and green LED](schematic.png)

- **No fire:** almost no current flows through the infrared receiver D1. R1 holds the base of Q1 at minus, so the transistor, the pump and the LED are off.
- **Fire:** the infrared light of the flame lets a current flow through D1. From about 70 µA, the voltage at R1 is high enough for the base of Q1 (about 0.65 V). The transistor switches on, the pump sprays water and the LED lights up.
- **Fire out:** the current through D1 stops, and everything switches off again.

R2 limits the base current and R3 the LED current. The pump, the battery, the LED, the infrared receiver, the resistors and the wire together cost 122 TK.

## Simulation

![Pump and LED current over the current of the infrared sensor: the pump starts at 0.07 mA and passes 100 mA at 0.75 mA](simulation.png)

The report has no measured currents, so the simulation uses typical values: a BC547B, a green LED and a pump that takes about 150 mA at 3.7 V.

- The more infrared light, the more current the pump gets, until the transistor is fully on.
- The LED is parallel to the pump and needs about 2 V. It therefore shows that the pump really gets power.

## If you build it

- **Pump current:** a BC547 may carry 100 mA at most, and many small pumps take more. A logic-level MOSFET such as the IRLZ44N in its place carries far more and switches the pump fully on with less light.
- **Voltage peaks:** a diode across the pump, for example a 1N4007 with its cathode at plus, protects the transistor.
- **False alarms:** sunlight and filament lamps contain infrared light too, so point the sensor away from them.
- **Safety:** this is a small model for burning paper. It does not replace a real fire extinguisher, and water must not be used on burning oil or live electrical parts.

## More

- Full report: [PDF, 6 pages](https://talukderfahim.github.io/Project%20Report%2C%20ET233053%2C%20ET233057.pdf)
- All my projects: https://talukderfahim.github.io/
