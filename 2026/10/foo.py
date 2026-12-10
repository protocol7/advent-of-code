#!/usr/bin/env python3

import sys
from collections import defaultdict
from util import bfs, ORTHOGONAL

def parse(line):
    return line.strip()

gs = sys.stdin.read().strip().split("\n\n")

OPEN = (".", "@", "S")

m = 1
for region in gs:
    xs = list(map(parse, region.split("\n")))

    rs = []
    ss = []
    gr = defaultdict(list)
    for y, row in enumerate(xs):
        for x, c in enumerate(row):
            if c == "@":
                rs.append((x, y))
            if c == "S":
                ss.append((x, y))

            if c in OPEN:
                for dx, dy in ORTHOGONAL:
                    xx = x + dx
                    yy = y + dy

                    if xs[yy][xx] in OPEN:
                        gr[(x, y)].append((xx, yy))

    m *= sum(len(bfs(gr, r, lambda n: n in ss)) - 1 for r in rs)

print(m)
