"""Material quantities of the six-story building, estimated from the floor plan.

Lengths are in feet, areas in square feet and volumes in cubic feet. The report has no
structural drawing, so the sizes of slab, beams, columns and footings are usual values.
Run with: python Material_quantities.py
"""
INCH = 1 / 12

# ---- from the floor plan (one floor)
FLOORS = 6
OUTSIDE = 32 * 32                                   # outside measures of the house
ROOMS = 900                                         # all rooms without the walls, as in the report
OUTER_WALLS = 126                                   # length of the walls, openings included
INNER_WALLS = 124
WINDOWS = [(3 + 4 * INCH, 4), (5, 4), (4, 4), (4, 4), (4, 4), (4, 4), (5 + 4 * INCH, 4), (1, 2), (1, 2), (1, 2)]    # width, height
DOORS = [2.5] * 4 + [2] * 3 + [5]                   # widths, the main door is 5 ft wide
GLASS_DOORS = [3 + 8 * INCH, 4]                     # to the kitchen and to the balcony

# ---- usual sizes
HEIGHT = 10                                         # from floor to floor
SLAB = 5 * INCH
BEAM = 10 * INCH, 18 * INCH                         # width, depth with the slab
BEAMS = 4 * 32 + 3 * 32 + 32                        # length on the main walls
COLUMN = 12 * INCH * 15 * INCH
COLUMNS = 12
STAIRS, LINTELS = 55, 30                            # concrete per floor; lintels with sunshades
FOOTING = 6.25 * 6.25 * 1.5
BRICK_WALL = 5 * INCH                               # 6-inch walls with plaster on both sides
DOOR_HEIGHT = 7
BRICKS = 11.5                                       # per cubic foot of brickwork, with mortar joints
CEMENT_BAG = 1.25                                   # one bag of 50 kg
STEEL = 222                                         # kg per cubic foot

cement = sand = stone = 0.0


def mix(dry_volume, c, s, a=0):
    """Adds cement, sand and stone of a mix c : s : a."""
    global cement, sand, stone
    part = dry_volume / (c + s + a)
    cement, sand, stone = cement + c * part / CEMENT_BAG, sand + s * part, stone + a * part


# ---- concrete
beams = BEAMS * BEAM[0] * (BEAM[1] - SLAB)
columns = COLUMNS * COLUMN * (HEIGHT - BEAM[1])
floor = OUTSIDE * SLAB + beams + columns + STAIRS + LINTELS
foundation = COLUMNS * (FOOTING + COLUMN * 6) + 224 * 10 * INCH * 15 * INCH             # footings, column feet, grade beams
concrete = FLOORS * floor + foundation
mix(1.54 * concrete, 1, 1.5, 3)
mix(1.54 * (COLUMNS * 7.25 ** 2 + ROOMS) * 3 * INCH, 1, 3, 6)                           # lean concrete under footings and ground floor

# ---- steel, as share of the concrete
steel = STEEL * (FLOORS * (0.010 * OUTSIDE * SLAB + 0.018 * beams + 0.025 * columns + 0.010 * STAIRS + 0.008 * LINTELS) + 0.008 * foundation)

# ---- brickwork: between the columns, under the beams, without the openings
wall_height = HEIGHT - BEAM[1]
openings = sum(w for w, h in WINDOWS) + sum(DOORS + GLASS_DOORS)
face = (OUTER_WALLS + INNER_WALLS - openings - COLUMNS * 15 * INCH) * wall_height
face += sum(w * (wall_height - h) for w, h in WINDOWS) + sum(DOORS + GLASS_DOORS) * (wall_height - DOOR_HEIGHT)
parapet = OUTER_WALLS * 3
brickwork = FLOORS * (face * BRICK_WALL - 16) + parapet * BRICK_WALL + (OUTER_WALLS + INNER_WALLS) * 2 * 10 * INCH     # 16: lintels; last: walls below the ground floor
mix(0.35 * brickwork, 1, 5)

# ---- plaster and floor
walls = FLOORS * 2 * face * 1.1 + 2 * parapet                                           # both sides, 10 % for beams, columns and reveals
mix(1.5 * walls * 0.5 * INCH, 1, 5)
mix(1.5 * FLOORS * ROOMS * 0.25 * INCH, 1, 4)                                           # ceilings
mix(1.5 * FLOORS * ROOMS * 1 * INCH, 1, 4)                                              # bed of the floor tiles

# ---- paint: walls and ceilings, two coats, without the tiled walls in kitchen and toilets
painted = FLOORS * (2 * face + ROOMS - 350) + 2 * parapet

print(f'Concrete {concrete:,.0f} cu ft, brickwork {brickwork:,.0f} cu ft, plaster on walls {walls:,.0f} sq ft\n')
print('Material for the whole building, with waste, rounded to three digits')
for name, value, waste, unit in (('Cement', cement, 0.03, 'bags'), ('Sand', sand, 0.05, 'cu ft'), ('Aggregate', stone, 0.05, 'cu ft'), ('Steel', steel, 0.05, 'kg'), ('Paint', painted / 70, 0, 'liters'),
                                 ('Bricks', brickwork * BRICKS, 0.05, ''), ('Flooring', FLOORS * ROOMS, 0, 'sq ft'), ('Windows', FLOORS * len(WINDOWS), 0, ''), ('Doors', FLOORS * len(DOORS + GLASS_DOORS), 0, ''), ('Tiles, 1 x 1 ft', FLOORS * ROOMS, 0.10, '')):
    print(f'  {name:16s}{float(format(value * (1 + waste), ".3g")):8,.0f} {unit}')
