#!/usr/bin/env python3

import sys

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

for bats in (2, 12):
    t = 0
    for x in xs:
        start = 0
        ds = []

        for j in range(bats):
            end = len(x) - (bats-j) + 1
            mi, ma = max(enumerate(x[start:end]), key=lambda f: f[1])

            start = start + mi + 1
            ds.append(ma)

        t += int("".join(map(str, ds)))

    print(t)
