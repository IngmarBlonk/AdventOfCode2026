import aoc
from aoc import Point

map = aoc.lines(example=False)
X, Y = len(map[0]), len(map)

trees = set()
for y in range(Y):
    for x in range(X):
        if map[y][x] == '#':
            trees.add(Point(x, y))

def find_rectangles(trees, rotated=False):
    """Find rectangular patterns in the tree map"""
    rects = 0
    for y in range(Y):
        for x in range(X):
            for s in range(1, X - x):  # rect size
                rot_range = s if rotated else 1
                for r in range(0, rot_range):  # rotation
                    if Point(x + 0 + r, y + 0 + 0) in trees and \
                       Point(x + s + 0, y + 0 + r) in trees and \
                       Point(x + 0 + 0, y + s - r) in trees and \
                       Point(x + s - r, y + s + 0) in trees:
                        rects += 1
    return rects
                
print(find_rectangles(trees, rotated=False))  # p1
print(find_rectangles(trees, rotated=True))   # p2
