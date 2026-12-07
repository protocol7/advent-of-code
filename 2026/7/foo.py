#!/usr/bin/env python3

import sys
from util import ints

def parse(line):
    line = line.strip()
    ts = line.split()
    t = ts[0]

    if "is at" in line:
        # A is at 10606,13707
        x, y = ints(line)
        return (t, "at", x, y)
    elif "from" in line:
        # B is +17,-161 from A
        x, y = ints(line)
        return (t, "from", ts[-1], x, y)
    elif "between" in line:
        # SHOVEL is between F and C
        return (t, "between", ts[3], ts[5])

    assert False


xs = list(map(parse, sys.stdin))

rs = dict()
for x in xs:
    rs[x[0]] = x[1:]

def solve(rs, n):
    r = rs[n]
    what = r[0]

    if what == "at":
        return r[1], r[2]
    elif what == "from":
        # 'B': ('from', 'A', 17, -161)
        ax, ay = solve(rs, r[1])
        return ax + r[2], ay + r[3]
    elif what == "between":
        # ('between', 'F', 'C')
        ax, ay = solve(rs, r[1])
        bx, by = solve(rs, r[2])

        return (ax + bx) // 2, (ay + by) // 2

print("%s,%s" % solve(rs, "SHOVEL"))
