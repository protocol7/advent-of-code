#!/usr/bin/env python3

import sys
from util import Grid

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

g = Grid(xs)

t = 0
for p in g.points_by_value()["@"]:
    t += sum(n == "@" for _, n in g.adjacent(p)) < 4

print(t)
