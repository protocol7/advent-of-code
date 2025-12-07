#!/usr/bin/env python3

import sys
from util import Grid

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

g = Grid(xs)

t = 0
while True:
    changed = False
    for p in g.points_by_value()["@"]:
        c = sum(n == "@" for _, n in g.adjacent(p))

        if c < 4:
            changed = True
            g.d[p] = "."
            t += 1

    if not changed:
        break

print(t)
