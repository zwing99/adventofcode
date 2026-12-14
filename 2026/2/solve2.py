#!/usr/bin/env python

from functools import total_ordering
from math import dist
import sys
from itertools import product

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(filename) as fh:
    lines = [line.strip() for line in fh.readlines()]

unique = "roygbv"
sort_order = "rvbgyo"
base = unique + unique
pairs = product(unique, unique)
distance_lookup = {}
for p in pairs:
    a, b = p
    c = base.find(a)
    d = base.find(b, c + 1)
    dst = d - c
    distance_lookup[p] = dst

# print(distance_lookup)

for line in lines:
    test_line = "r" + line
    test_line = sorted(test_line, key=lambda x: sort_order.index(x))
    # print(test_line)
    dst = 0
    for i in range(len(test_line) - 1):
        a = test_line[i], test_line[i + 1]
        # print(a)
        d = distance_lookup[a]
        # print(d)
        dst += d
    print(dst)
