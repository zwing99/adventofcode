#!/usr/bin/env python
import re
import sys
from numbers import Real

import numpy as np
import sympy as sp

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
    joltage.append([int(x) for x in j.split(",")])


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


def test(press, butts, j):
    v = [0] * len(j)
    for p, b in zip(press, butts):
        n = [p * x for x in b]
        v = [x + y for x, y in zip(v, n)]
    return v == j


total = 0
for i in range(len(joltage)):
    j = joltage[i]
    # print(j)
    butts = buttons[i]
    A = np.array(butts)
    butts_len = len(butts)
    x = sp.symbols(f"x0:{butts_len}", integer=True, nonnegative=True, real=True)
    equations = []
    for r, t in zip(A.T, j):
        eq = sp.Integer(0)
        for a, b in zip(r, x):
            eq += a * b
        eq -= t
        equations.append(eq)
    sol = sp.linsolve(equations, x)
    s = next(iter(sol))
    print(s.free_symbols)
    params = list(sol.free_symbols - set(x))
    print(set(x))
    print(params)
    subs = dict(zip(params, [0] * len(params)))
    numeric = [n.subs(subs) for n in s]
    print(numeric)


print(total)
