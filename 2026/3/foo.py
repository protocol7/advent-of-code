#!/usr/bin/env python3

import sys
from util import Grid

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

g = Grid(xs)

trees = set((x, y) for x, y in g.points_by_value()["#"])

s1 = set()
s2 = set()

for p in trees:
    px, py = p

    for o in trees:
        if p == o:
            continue

        ox, oy = o
        dx = ox - px
        dy = oy - py

        pp = (px+dy, py-dx)
        if pp in trees:
            oo = (ox+dy, oy-dx)
            if oo in trees:
                sq = tuple(sorted([p, o, pp, oo]))

                if dy == 0:
                    s1.add(sq)
                s2.add(sq)

print(len(s1))
print(len(s2))
