# Budget for Completing the Six-Story Building

A piece of land is measured and divided, a floor with four bedrooms and its wiring is drawn in AutoCAD, and the cost of all six floors is calculated.

| Floor plan | Wiring plan |
|---|---|
| ![Floor plan with four bedrooms, dining area, kitchen, three toilets, balcony and stairs](Floor%20plan.png) | ![The same floor with lights, fans, switches and wires](Wiring%20plan.png) |

**About these files:** the plans were made in AutoCAD. The files here were drawn later from the report, in real size, with the plot at exactly 44 × 50 ft.

## Files

| File | What it is |
|---|---|
| `Floor plan.dxf` | Plot, floor plan and wiring on separate layers. Lights, fans and switches are blocks, so a drawing program can count them. |
| `Land plot.dxf` | The land with its four sides, divided into five equal parts. |
| `Material_quantities.py` | Calculates the materials from the floor plan. It needs only [Python](https://www.python.org): `python Material_quantities.py`. |

DXF files open in AutoCAD and in free programs such as [LibreCAD](https://librecad.org). One unit is one inch.

## Plot and land

| Plot and road | Land |
|---|---|
| ![The house in the middle of the plot, with the 24 ft road on the north side](Site%20plan.png) | ![The land with four sides and five parts of 5,172 sq ft each](Land%20plot.png) |

- The plot has 44 × 50 ft and a 24 ft road on the north side. The house measures 32 × 32 ft outside, with walls 6 inches thick.
- One floor has four bedrooms, a dining area, a kitchen, three toilets and a balcony. Without the walls, this is about 900 sq ft.
- The wiring plan has 6 lights, 5 fans and 12 switches: a light and a fan in every bedroom and in the dining area, and a light in the kitchen. One switch in the dining area is still free.
- The land has 25,860 sq ft (59.4 decimals). Each of the five parts gets 5,172 sq ft.

## Budget

| Item | TK |
|---|---:|
| Construction of six floors, 1,626,060 TK each | 9,756,360 |
| Foundation | 1,214,500 |
| Excavation | 477,900 |
| Labor | 440,260 |
| Design and engineering | 300,550 |
| **Whole building** | **12,189,570** |

This is 2,031,595 TK per floor. The construction alone costs about 1,807 TK per sq ft. The prices are from 2024.

## Materials

For the whole building with foundation and waste, calculated from the floor plan:

| Material | Quantity |
|---|---:|
| Cement | 2,050 bags |
| Sand | 6,320 cu ft |
| Aggregate | 5,880 cu ft |
| Steel | 19,300 kg |
| Bricks | 56,300 |
| Paint | 345 liters |
| Flooring | 5,400 sq ft |
| Tiles, 1 × 1 ft | 5,940 |
| Doors | 60 |
| Windows | 60 |

Wall lengths, doors, windows and areas come from the plan. There is no structural drawing, so usual sizes are assumed:

- 10 ft from floor to floor, 5-inch slab, beams 10 × 18 inches, 12 columns of 12 × 15 inches with footings of 6.25 × 6.25 ft
- concrete 1 : 1.5 : 3, brickwork 5 inches thick with mortar 1 : 5, half an inch of plaster on both sides
- the openings to the kitchen and to the balcony count as doors

## If you use it

- **Structure:** the plan shows the rooms, not the structure. Columns, beams, foundation and earthquake safety of a six-story building have to be designed by a structural engineer.
- **Stairs:** they are only indicated. Real stairs for six floors need much more space, about 7 × 14 ft.
- **Wiring:** the plan shows lights, fans and switches. A real installation also needs sockets, a distribution board with circuit breakers, earthing, and lights in the toilets and at the stairs.

## More

- Full report: [PDF, 8 pages](https://talukderfahim.github.io/Budget%20for%20Completing%20the%20Six-Story%20Building.pdf)
- Group project by five students. Their names are in the report.
- The drawings and the program may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
