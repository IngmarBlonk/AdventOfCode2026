import aoc
from aoc import Point

# Parse location instructions
instructions = {}
for line in aoc.lines(example=False):
    if 'at' in line:
        loc, _, _, coord = line.split()
        coord = Point(*(int(x) for x in coord.split(',')))
        instructions[loc] = ('at', coord)
    elif 'from' in line:
        loc, _, offset, _, offset_loc = line.split()
        offset = Point(*(int(x) for x in offset.split(',')))
        instructions[loc] = ('from', offset_loc, offset)
    elif 'between' in line:
        loc, _, _, left, _ , right = line.split()
        instructions[loc] = ('between', left, right)

def determine_location(loc):
    location_instruction = instructions[loc]
    instr_type = location_instruction[0]
    if instr_type == 'at':
        _, coord = location_instruction
        return coord
    elif instr_type == 'from':
        _, offset_loc, offset = location_instruction
        return determine_location(offset_loc) + offset
    elif instr_type == 'between':
        _, left, right = location_instruction
        left = determine_location(left)
        right = determine_location(right)
        return Point((left.x + right.x) // 2, (left.y + right.y) // 2)

    assert False

# p1 - determine coordinates of SHOVEL
shovel = determine_location('SHOVEL')
print(f"{shovel.x},{shovel.y}")
