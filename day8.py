import itertools
import aoc

def parse():
    values = []
    for line in aoc.lines(example=False):
        _, value = line.split(': ')
        values.append(value)

    seed, start, length = values
    start = int(start) - 1  # change 1-indexed to 0-indexed
    length = int(length)
    return seed, start, length


def determine_password(seed, start, length):
    password = []
    for char in range(start, start+length):
        while char >= len(seed):
            # determine offset (i.e. index in the seed extension)
            offset = char - len(seed)

            # determine seed extension repeat level
            for level in itertools.count():
                if (level * (level+1) // 2) > offset:
                    break

            # determine seed extension level details
            level_length = level
            level_start = (level - 1) * level // 2
            level_offset = offset - level_start
            # calculate originating character index
            char = level-1 + (level_length - level_offset - 1)

        # add originating seed character to password
        password.append(seed[char])

    return ''.join(password)


seed, start, length = parse()

# p1 - determine password based on input details
print(determine_password(seed, start, length))
# p2 - add 100000000000000 to start and determine password again
print(determine_password(seed, start + 100000000000000, length))
