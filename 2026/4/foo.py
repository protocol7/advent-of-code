#!/usr/bin/env python3

import sys
from itertools import cycle

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

def pattern_matches(s, p):
    for ss, pp in zip(s, cycle(p)):
        if ss != pp:
            return False

    return True

def shorest_pattern(s):
    for i in range(1, len(s)+1):
        p = s[0:i]

        if pattern_matches(s, p):
            return i

colors = set("roygbv")

def fill(s):
    s_colors = set(s).intersection(colors)
    if not s_colors:
        s_colors = "r"

    i = s.find("?")
    if i > -1:
        lens = []
        for c in s_colors:
            ss = s[0:i] + c + s[i+1:]
            lens.append(fill(ss))

        return min(lens)
    else:
        return shorest_pattern(s)

t = 0
for i, x in enumerate(xs):
    l = fill(x)
    t += l

print(t)
