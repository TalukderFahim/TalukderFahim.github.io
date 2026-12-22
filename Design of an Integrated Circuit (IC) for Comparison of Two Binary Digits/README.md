# Design of an Integrated Circuit (IC) for Comparison of Two Binary Digits

Compares two bits, A and B, and switches on exactly one of three outputs: A>B, A=B or A<B. Designed at transistor level in 180 nm CMOS with 16 transistors and simulated in LTspice.

![Gate-level diagram with two inverters and three NOR gates](Logic%20diagram.png)

## How it works

- Two inverters make the opposites of A and B.
- One NOR gate detects A>B, a second one detects A<B.
- A third NOR gate detects A=B: it switches on when neither of the other two outputs is on. This saves a separate XNOR gate.

| A | B | A>B | A=B | A<B |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

<img src="Transistor%20circuit.png" width="560" alt="Transistor-level circuit of the two inverters and the three NOR gates with all transistor widths">

In the inverters, the PMOS transistor is twice as wide as the NMOS transistor. In the NOR gates it is four times as wide, because two PMOS transistors are in series there. So every gate pulls up as strongly as it pulls down.

## Result

![LTspice waveforms of both inputs and the three outputs over 80 ns](Input%20and%20output%20waveforms.png)

From top to bottom: A, B, A>B, A<B and A=B. The inputs step through 00, 01, 11 and 10, so only one of them changes at a time.

| Supply 1.8 V, load of 10 fF on every output | |
|---|---:|
| Slowest path (B rises, A=B falls) | 184.5 ps |
| Fastest path (B falls, A>B rises) | 67.1 ps |
| Average power | 3.65 µW |
| Total gate area | 2.59 µm² |

Exactly one output is on for every input combination, and there are no glitches when a single input changes.

**Limits:** the simulation uses simple Level 1 transistor models and no wiring from a layout. The exact delays are therefore estimates; the order of the paths is the reliable result.

## Open it

1. Install [LTspice](https://www.analog.com/ltspice). It is free.
2. Open the `.asc` file and run the simulation.
3. The eight delays and the average power are in the SPICE output log.

## More

- Full report: [PDF, 13 pages](https://talukderfahim.github.io/Design%20of%20an%20Integrated%20Circuit%20%28IC%29%20for%20Comparison%20of%20Two%20Binary%20Digits.pdf)
- Group project by two students. Their names are in the report. The circuit file belongs to the whole group, so please ask before you use it.
- All my projects: https://talukderfahim.github.io/
