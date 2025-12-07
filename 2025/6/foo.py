#!/usr/bin/env python3

import sys
from util import transpose
from math import prod

def parse(line):
    return line.strip().split()

xs = list(map(parse, sys.stdin))

xs = transpose(xs)

t = 0
for x in xs:
    op = x[-1]
    ds = list(map(int, x[0:-1]))

    if op == "+":
        t += sum(ds)
    else:
        t += prod(ds)

print(t)
