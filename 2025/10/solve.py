#!/usr/bin/env python
import re
import sys

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(filename) as fh:
    lines = [line.strip() for line in fh.readlines()]

goals = []
buttons = []
joltage = []
lre = re.compile(r"^\[(.+)\]\s(.+)\s{(.+)}$")

for line in lines:
    m = lre.match(line)
    if not m:
        raise ValueError()
    g, b, j = m.groups()
    goals.append([1 if x == "#" else 0 for x in g])
    b = [x.strip("()") for x in b.split()]
    b = [[int(i) for i in x.split(",")] for x in b]
    butts = []
    for a in b:
        butt = [0] * len(g)
        for i in a:
            butt[i] = 1
        butts.append(butt)
    buttons.append(butts)
    joltage.append(j)


def test(press, butts, g):
    v = [0] * len(g)
    for p, b in zip(press, butts):
        n = [p * x for x in b]
        v = [x + y for x, y in zip(v, n)]
    v = [x % 2 for x in v]
    return v == g


def combos_nonnegative(n, x):
    """
    Return all lists [a1, a2, ..., an] of non-negative integers
    such that a1 + a2 + ... + an = x.
    """
    result = []

    def backtrack(index, remaining, current):
        # If we've chosen n numbers, check if the sum matches
        if index == n:
            if remaining == 0:
                result.append(current[:])
            return

        # Each position can be from 0 up to `remaining`
        for value in range(remaining + 1):
            current.append(value)
            backtrack(index + 1, remaining - value, current)
            current.pop()

    backtrack(0, x, [])
    return result


total = 0
for i in range(len(goals)):
    g = goals[i]
    butts = buttons[i]
    best = 1
    found = False
    while True:
        for p in combos_nonnegative(len(butts), best):
            if test(p, butts, g):
                found = True
                break
        if found:
            break
        best += 1
    total += best

print(total)
