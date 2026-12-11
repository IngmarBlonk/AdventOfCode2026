import aoc

example = False

# acc = 2026
# for line in aoc.lines(example=example):
#     if 'if' in line:
#         instr, cond = line.split(' if acc ')
#     else:
#         instr, cond = line, None
#
#     if not cond:
#         cond = True
#     else:
#         cond_value = int(cond.split()[-1])
#         if '>' in cond:
#             cond = acc > cond_value
#         elif '<' in cond:
#             cond = acc < cond_value
#         else:
#             assert False
#
#     if not cond:
#         continue
#
#     instr = instr.split(' = ')[1]
#     if 'acc +' in instr:
#         acc = acc + int(instr.split()[-1])
#     elif '- acc' in instr:
#         acc = int(instr.split()[0]) - acc
#
# print(acc)



# ids = [2026]
ids = [(2026, 2026)]
for i, line in enumerate(reversed(aoc.lines(example=example))):
    # print(f"{i:>4} {line:<50} len={len(ids)}")
    print(f"{i:>4} {line:<50} len={sum(max-min+1 for min, max in ids)}")
    # print(sorted(ids))
    # if len(ids) > 20:
    #     break

    # split line into instruction and condition
    if 'if' in line:
        instr, cond = line.split(' if acc ')
    else:
        instr, cond = line, None
    instr = instr.split(' = ')[1]

    # parse instruction into lambda
    if 'acc +' in instr:
        # calc = acc - int(instr.split()[-1])
        instr_value = int(instr.split()[-1])
        instr = lambda acc: acc - instr_value
    elif '- acc' in instr:
        # calc = int(instr.split()[0]) - acc
        instr_value = int(instr.split()[0])
        instr = lambda acc: instr_value - acc
    else:
        assert False

    # parse condition into lambda
    if cond:
        cond_value = int(cond.split()[-1])
        # if '>' in cond:
        #     cond = lambda val: val > cond_value
        # elif '<' in cond:
        #     cond = lambda val: val < cond_value
        # else:
        #     assert False

    # search for values following instructions while matching conditions
    todo, ids = ids, []
    while todo:
        acc = todo.pop()
        calc = sorted(instr(n) for n in acc)

        if not cond:
            ids.append(calc)
        else:
            if '>' in cond and min(acc) <= cond_value:
                new = (min(acc), min(max(acc), cond_value))
                ids.append(new)
            if '<' in cond and max(acc) >= cond_value:
                new = (max(min(acc), cond_value), max(acc))
                ids.append(new)

            if '>' in cond and max(calc) > cond_value:
                new = (max(min(calc), cond_value+1), max(calc))
                ids.append(new)
            if '<' in cond and min(calc) < cond_value:
                new = (min(calc), min(max(calc), cond_value-1))
                ids.append(new)

    # join ranges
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





print(sum(max-min+1 for min, max in ids))
