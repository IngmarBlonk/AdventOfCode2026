import aoc
import collections
import math

counts = collections.Counter(aoc.lines(example=False))

most_common = [int(i) for i, _ in counts.most_common(3)]
p1 = math.prod(most_common)
print(p1)

least_common = [int(i) for i, _ in counts.most_common()[-3:]]
p2 = math.prod(least_common)
print(p2)
