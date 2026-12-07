#!/usr/bin/env python3

import sys
from util import ints
import z3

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


xs = list(map(parse, sys.stdin))

keys = set()
for x in xs:
    what = x[1]

    keys.add(x[0])

    if what == "from":
        keys.add(x[2])
    elif what == "between":
        keys.add(x[2])
        keys.add(x[3])

vars = {t:(z3.Real(t + "_x"), z3.Real(t + "_y")) for t in keys}

s = z3.Solver()

for rule in xs:
    t = rule[0]
    what = rule[1]

    if what == "at":
        x, y = rule[2:]
        s.add(vars[t][0] == x)
        s.add(vars[t][1] == y)
    elif what == "from":
        f = rule[2]
        x, y = rule[3:]
        s.add(vars[t][0] == vars[f][0] + x)
        s.add(vars[t][1] == vars[f][1] + y)
    elif what == "between":
        f1 = rule[2]
        f2 = rule[3]

        s.add(vars[t][0] * 2 == vars[f1][0] + vars[f2][0])
        s.add(vars[t][1] * 2 == vars[f1][1] + vars[f2][1])

assert s.check() == z3.sat

m = s.model()
x = m[vars["X"][0]]
y = m[vars["X"][1]]

print("%s,%s" % (x, y))
