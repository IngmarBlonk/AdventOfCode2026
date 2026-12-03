import aoc
from aoc import Point

map = aoc.lines(example=False)
X, Y = len(map[0]), len(map)

trees = set()
for y in range(Y):
    for x in range(X):
        if map[y][x] == '#':
            trees.add(Point(x, y))

# p1 - find rectangular patterns in the tree map
rects = 0
for y in range(Y):
    for x in range(X):
        for s in range(1, X - x):
            if Point(x + 0, y + 0) in trees and \
               Point(x + s, y + 0) in trees and \
               Point(x + 0, y + s) in trees and \
               Point(x + s, y + s) in trees:
                rects += 1
                
print(rects)
