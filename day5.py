import aoc

buttons = aoc.input(example=False).split()

def btn_press(oldvalue, btn):
    """Perform single button press"""
    btn = btn.strip("[]")

    if btn == 'bksp':
        newvalue = oldvalue // 10
    elif btn == 'oct':
        newvalue = int(oct(oldvalue)[2:])
    elif '->' in btn:
        newvalue = int(str(oldvalue).replace(btn[0], btn[3]))
    elif btn[0] == '*':
        newvalue = oldvalue * int(btn[1:])
    elif btn[0] == '/':
        newvalue = oldvalue // int(btn[1:])
    else:  # number value
        newvalue = oldvalue * 10 + int(btn)

    if newvalue > 9999:
        newvalue = oldvalue

    #print(f"PRESS [{btn:^4}]  {oldvalue} > {newvalue}")
    return newvalue


def reachable_numbers(depth, display_value=0, values=None):
    values.add(display_value)

    if depth == 0:
        return

    for btn in buttons:
        btn_value = btn_press(display_value, btn)
        reachable_numbers(depth - 1, btn_value, values)


# p1 - search for every reachable number by 3 button presses
values = set()
reachable_numbers(3, values=values)
print(sum(values))

# p2 - search for every reachable number using any number of button presses
values = set()
todo = [0]
while todo:
    value = todo.pop()
    values.add(value)

    for btn in buttons:
        newvalue = btn_press(value, btn)
        if newvalue not in values:
            todo.append(newvalue)
print(sum(values))
