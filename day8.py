import itertools
import aoc

values = []
for line in aoc.lines(example=False):
    _, value = line.split(': ')
    values.append(value)

seed, start, length = values
start = int(start) - 1  # change 1-indexed to 0-indexed
length = int(length)

# Extend seed until long enough
for i in itertools.count(0):
    if len(seed) >= start + length:
        break

    seed = seed + seed[i:i+i+1][::-1]

print(seed[start:start+length])
