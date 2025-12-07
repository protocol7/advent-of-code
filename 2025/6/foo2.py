#!/usr/bin/env python3

import sys
from util import transpose
from math import prod

def parse(line):
    return line.strip("\n")

xs = list(map(parse, sys.stdin))

xs = transpose(xs)[::-1]

t = 0
ds = []
for x in xs:
    if all(c == " " for c in x):
        continue
    op = x[-1]
    ds.append(int("".join(x[0:-1]).replace(" ", "")))

    if op == "+":
        t += sum(ds)
        ds = []
    elif op == "*":
        t += prod(ds)
        ds = []

print(t)
