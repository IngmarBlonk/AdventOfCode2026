import aoc

acc = 2026
for line in aoc.lines(example=False):
    if 'if' in line:
        instr, cond = line.split(' if ')
    else:
        instr, cond = line, None

    if not cond:
        cond = True
    else:
        cond_value = int(cond.split()[2])
        if 'acc >' in cond:
            cond = acc > cond_value
        elif 'acc <' in cond:
            cond = acc < cond_value
        else:
            assert False

    if not cond:
        continue

    instr = instr.split(' = ')[1]
    if 'acc +' in instr:
        acc = acc + int(instr.split()[-1])
    elif '- acc' in instr:
        acc = int(instr.split()[0]) - acc

print(acc)
