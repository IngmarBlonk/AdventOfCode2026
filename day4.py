import aoc

barcodes = aoc.lines(example=False)

def count_minimal_instructions(barcodes):
    instruction_count = 0
    for code in barcodes:
        for l in range(1, len(code) + 1):
            parts = [code[i*l:(i+1)*l] for i in range(0, len(code) // l + 1) if i*l < len(code)]

            for i in range(len(parts[0])):
                letters = {part[i] for part in parts if len(part) > i and part[i] != '?'}
                if len(letters) > 1:
                    break
            else:
                instruction_count += l
                break
        else:
            assert False
    return instruction_count

print(count_minimal_instructions(barcodes))  # p1
print(count_minimal_instructions([''.join(barcodes)]))  # p2
