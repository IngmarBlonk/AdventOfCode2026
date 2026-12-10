import math

import aoc
from aoc import Point

regions = [region.split('\n') for region in aoc.input(example=False).split('\n\n')]

region_steps = []

for region in regions:
    robots, shelters = [], []
    X, Y = len(region[0]), len(region)

    # find robots and shelters
    for y in range(Y):
        for x in range(X):
            if region[y][x] == '@':
                robots.append(Point(x, y))
            elif region[y][x] == 'S':
                shelters.append(Point(x, y))

    # calculate minimal distance for all paths
    dist = {}
    todo = [(robot, 0) for robot in robots]
    while todo:
        pos, d = todo.pop()

        if region[pos.y][pos.x] == '#':
            continue

        if d < dist.get(pos, 99999):
            dist[pos] = d
            for dir in ((1, 0), (0, -1), (-1, 0), (0, 1)):
                neighbour = pos + Point(*dir)
                todo.append((neighbour, d + 1))

    # determine minimal steps to a shelter for each robot summed
    steps = sum(dist[shelter] for shelter in shelters)
    region_steps.append(steps)

# p1 - print product of minimal steps in each region
print(math.prod(region_steps))
