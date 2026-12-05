""" Advent of Code 2026. Day 5: Rhytmic Factory """
import re

example ="[9] [*9] [/2] [1->9] [oct] [bksp]"

with open("input.txt") as f:
    example = f.read().strip()

def parse(buttons):
    return re.findall(r"\[([0-9*->octbksp]*)\]", buttons)

base_ops = {
    "num": lambda value, num: int(str(value) + str(num)),
    "mul": lambda value, num: int(value) * int(num),
    "div": lambda value, num: int(value) // int(num),
    "chg": lambda value, num, numto: int(str(value).replace(str(num),str(numto))),
    "oct": lambda value: int(oct(int(value))[2:]),
    "bksp": lambda value: int(value) // 10, 
}


buttons = parse(example)

ops = dict()

alter_zero = []

for button in buttons:
    if button[0] == "*":
        # Multiplication
        mulnum = int(button[1:])
        ops[button] = lambda value, mulnum=mulnum: base_ops["mul"](value, mulnum)
    elif button[0] == "/":
        # Division
        divnum = int(button[1:])
        ops[button] = lambda value, divnum=divnum: base_ops["div"](value, divnum)
    elif button in ["oct", "bksp"]:
        ops[button] = base_ops[button]
    elif "->" in button:
        # Replacing
        numfrom, numto = button.split("->")
        if numfrom == "0":
            alter_zero.append(button)
        ops[button] = lambda value, numfrom=numfrom, numto=numto: base_ops["chg"](value, numfrom, numto)
    else:
        # Add number
        num = int(button)
        alter_zero.append(button)
        ops[button] = lambda value, num=num: base_ops["num"](value, num)


# PART 1
# Testing combos
from itertools import product

memo = dict()

numbers = set()
for r in range(3):
    for presses in product(buttons, repeat=r+1):
        n = 0
        for press in presses:
            n = ops[press](n)
        memo[presses] = n
        numbers.add(n)

print("Part 1:\t", sum(numbers))

# PART 2
# Starting where we left off in part 1
r = 3
stack = list(product(buttons, repeat=r+1))

while stack:
    presses = stack.pop()

    n = memo.get(presses[:-1], 0)
    n = ops[presses[-1]](n)

    # SAFETY MEASURE
    if len(str(n)) > 4:
        # Limit reached for this sequence
        continue

    memo[presses] = n

    # REACHED THIS NUMBER BEFORE
    if n in numbers:
        continue

    numbers.add(n)

    # There are some presses that are useless if 
    # n = 0
    # That is actually all of them except the "num"
    # and the "0->B"
    if n == 0:
        stack.extend([(*presses, b) for b in alter_zero])
    else:
        stack.extend([(*presses, b) for b in buttons])

print("Part 2:\t", sum(numbers))
