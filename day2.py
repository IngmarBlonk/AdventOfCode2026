import aoc

WAYPOINTS = 'roygbv'

program = aoc.input(example=False)

def travel_distance(program):
    position = 0
    dist = 0
    for wp in program:
        n = WAYPOINTS * 2
        n = n[position + 1:]
        step = n.index(wp) + 1
        dist += step
        position = (position + step) % len(WAYPOINTS)
    return dist

# p1 - calculate the travel distance for given program
print(travel_distance(program))

# p2 - calculate the longest possible travel distance
program = list(program)
nprogram = []
position = 0
while program:
    # Determine waypoint priorities to form the longest distance
    prio = WAYPOINTS * 2
    prio = prio[position + 6:position + 0:-1]
    for wp in prio:
        if wp in program:
            program.remove(wp)
            nprogram += wp
            break

print(travel_distance(nprogram))
