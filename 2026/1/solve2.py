#!/usr/bin/env python

from functools import reduce
import sys
from collections import Counter

filename = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'

with open(filename) as fh:
    lines = [int(line.strip()) for line in fh.readlines()]

c = Counter(lines)
most_common = [x[0] for x in c.most_common()[-3:]]
print(most_common)
print(reduce(lambda x, y: x * y, most_common))
