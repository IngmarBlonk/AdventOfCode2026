import aoc

waypoints = 'roygbv'
position = 0

program = aoc.input(example=False)

p1dist = 0
for wp in program:
    n = waypoints * 2
    n = n[position + 1:]
    step = n.index(wp) + 1
    p1dist += step
    position = (position + step) % len(waypoints)

print(p1dist)
