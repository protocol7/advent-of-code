#!/usr/bin/env python3

import sys
from itertools import zip_longest
from util import chunks

def parse(line):
    return line.strip()

xs = list(map(parse, sys.stdin))

s = "".join(xs)

def matches(chars):
    ss = set(chars)

    if len(ss) == 1:
        return True
    elif len(ss) == 2 and "?" in s:
        return True

    return False

def prefix_matches(s, i):
    cs = chunks(s, i)

    for chars in zip_longest(*cs, fillvalue="?"):
        if not matches(chars):
            return False

    return True

for i in range(1, len(s) + 1):
    if prefix_matches(s, i):
        print(i)
        break
