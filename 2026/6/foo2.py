#!/usr/bin/env python3

import sys
from collections import defaultdict

def parse(line):
    line = line.strip()

    a, b = line.split("-")

    return int(a), list(map(int, b.split(",")))

xs = list(map(parse, sys.stdin))

nodes = defaultdict(set)
for a, bs in xs:
    nodes[a].update(bs)

    for b in bs:
        nodes[b].add(a)

corners = [a for a, bs in nodes.items() if len(bs) == 2]

def build_line(nodes, n, b):
    row0 = [n]

    while len(nodes[b]) > 2:
        row0.append(b)
        for bs in nodes[b]:
            if bs in row0:
                continue

            if len(nodes[bs]) < 4:
                b = bs

    row0.append(b)

    return row0


def build_line2(nodes, seen, n, expected_last):
    seen.add(n)
    row = [n]

    while True:
        for nn in nodes[n]:
            if nn in seen:
                continue

            already_in_grid = [nnn for nnn in nodes[nn] if nnn in seen]

            if len(already_in_grid) == 2:
                row.append(nn)
                seen.add(nn)
                n = nn

                if len(nodes[nn]) == expected_last:
                    return row



def build_grid(nodes, n, b):
    row0 = build_line(nodes, n, b)

    column0 = None
    for a in nodes[n]:
        if a != b:
            assert column0 is None
            column0 = build_line(nodes, n, a)

    grid = [row0]
    seen = set(row0)

    for n in column0[1:-1]:
        grid.append(build_line2(nodes, seen, n, 3))

    grid.append(build_line2(nodes, seen, column0[-1], 2))

    return grid

def find_coordinate(grid, n):
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == n:
                return x, y

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

for c in corners:
    for b in nodes[c]:
        grid = build_grid(nodes, c, b)

        x1, y1 = find_coordinate(grid, 1)
        dx = 47 - x1
        dy = 30 - y1

        x2, y2 = find_coordinate(grid, 2)

        if 29 - x2 == dx and 59 - y2 == dy:
            x3, y3 = find_coordinate(grid, 3)

            if 56 - x3 == dx and 35 - y3 == dy:
                x6, y6 = find_coordinate(grid, 2026)
                print("%s,%s" % (x6 + dx, y6 + dy))
