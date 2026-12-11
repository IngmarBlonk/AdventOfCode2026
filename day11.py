import aoc


def p1(lines):
    """Calculate accumulator value after running the input instructions"""

    acc = 2026  # init accumulator value

    for line in lines:
        # split line into instruction and condition
        if 'if' in line:
            instr, cond = line.split(' if acc ')
        else:
            instr, cond = line, None
        instr = instr.split(' = ')[1]

        # evaluate condition expression
        if not cond:
            cond = True  # no condition equals a valid condition
        else:
            cond_value = int(cond.split()[-1])
            if '>' in cond:
                cond = acc > cond_value
            elif '<' in cond:
                cond = acc < cond_value
            else:
                assert False

        if not cond:
            continue  # invalid condition skips instruction processing and continues to next instruction

        # run instruction
        if 'acc +' in instr:
            acc = acc + int(instr.split()[-1])
        elif '- acc' in instr:
            acc = int(instr.split()[0]) - acc

    return acc  # final accumulator value


def p2(lines):
    """Backtrace all possible input values which after running the instructions would result in value 2026"""

    # track id's using ranges
    ids = [(2026, 2026)]

    # reverse iterate to backtrace from result value to possible input values
    for i, line in enumerate(reversed(lines)):

        # id_cnt = sum(max-min+1 for min, max in ids)
        # print(f"{i:>4} {line:<50} {id_cnt=}")

        # split line into instruction and condition
        if 'if' in line:
            instr, cond = line.split(' if acc ')
        else:
            instr, cond = line, None
        instr = instr.split(' = ')[1]

        # parse instruction into lambda
        if 'acc +' in instr:
            instr_value = int(instr.split()[-1])
            instr = lambda acc: acc - instr_value
        elif '- acc' in instr:
            instr_value = int(instr.split()[0])
            instr = lambda acc: instr_value - acc
        else:
            assert False

        # search for values following instructions while matching conditions
        todo, ids = ids, []
        while todo:
            acc = todo.pop()
            calc = sorted(instr(n) for n in acc)

            if not cond:
                # without condition values will simply be converted according instruction
                ids.append(calc)
            else:
                # parse condition cutoff value, ranges might need to be cut at this value
                cond_value = int(cond.split()[-1])

                # values not matching will skip the instruction and will pass down
                if '>' in cond and min(acc) <= cond_value:
                    new = (min(acc), min(max(acc), cond_value))
                    ids.append(new)
                elif '<' in cond and max(acc) >= cond_value:
                    new = (max(min(acc), cond_value), max(acc))
                    ids.append(new)

                # values matching the condition will convert according instruction
                if '>' in cond and max(calc) > cond_value:
                    new = (max(min(calc), cond_value+1), max(calc))
                    ids.append(new)
                elif '<' in cond and min(calc) < cond_value:
                    new = (min(calc), min(max(calc), cond_value-1))
                    ids.append(new)

        # join connecting ranges
        todo, ids = sorted(ids), []
        prev = None
        for acc in todo:
            if prev:
                if max(prev) + 1 == min(acc):
                    acc = (min(prev), max(acc))
                else:
                    ids.append(prev)
            prev = acc
        ids.append(prev)

    id_cnt = sum(max-min+1 for min, max in ids)
    return id_cnt


lines = aoc.lines(example=False)
print(p1(lines))
print(p2(lines))
