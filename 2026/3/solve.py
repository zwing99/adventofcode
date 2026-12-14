#!/usr/bin/env python

import sys

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(filename) as fh:
    lines = [list(line.strip()) for line in fh.readlines()]

print(lines)
rows = len(lines)
cols = len(lines[0])
print(rows, cols)

found = 0
for r in range(rows - 1):
    for c in range(cols - 1):
        v1 = lines[r][c]
        if v1 == "#":
            steps = min(rows - (r + 1), cols - (c + 1))
            for s in range(steps):
                y, x = r + s + 1, c + s + 1
                v2 = lines[r][x]
                v3 = lines[y][x]
                v4 = lines[y][c]
                if v2 == "#" and v3 == "#" and v4 == "#":
                    print((r, c), (r, y), (x, y), (x, c))
                    found += 1

print(found)


# for r in range(rows - 1):
#     for c in range(cols - 1):
#         v1 = lines[r][c]
#         if v1 == "#":
#             for y in range(r + 1, rows):
#                 for x in range(c + 1, cols):
#                     v2 = lines[r][x]
#                     v3 = lines[y][x]
#                     v4 = lines[y][c]
#                     if v2 == "#" and v3 == "#" and v4 == "#":
#                         print((r, c), (r, y), (x, y), (x, c))
#                         found += 1
#
# print(found)
