#!/usr/bin/env python

import sys

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(filename) as fh:
    lines = [list(line.strip()) for line in fh.readlines()]

# print(lines)
rows = len(lines)
cols = len(lines[0])
# print(rows, cols)

found = 0
for r in range(rows - 1):
    for c in range(cols - 1):
        v1 = lines[r][c]
        if v1 == "#":
            steps = rows + cols
            for s in range(1, steps + 1):
                shifts = []
                for sh in range(s):
                    shifts.append((sh, s - sh))
                for shift in shifts:
                    coor = [(r, c)]
                    try:
                        a, b = r + shift[0], c + shift[1]
                        coor.append((a, b))
                        v2 = lines[a][b]
                        a, b = a + shift[1], b - shift[0]
                        if a < 0 or b < 0:
                            continue
                        coor.append((a, b))
                        v3 = lines[a][b]
                        a, b = a - shift[0], b - shift[1]
                        if a < 0 or b < 0:
                            continue
                        coor.append((a, b))
                        v4 = lines[a][b]
                    except IndexError:
                        continue
                    if v2 == "#" and v3 == "#" and v4 == "#":
                        print(coor)
                        print(v1, v2, v3, v4)
                        found += 1

print(found)
