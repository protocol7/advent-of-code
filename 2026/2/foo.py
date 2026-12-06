#!/usr/bin/env python3

import sys
from itertools import cycle

s = sys.stdin.read().strip()

p = cycle("roygbv")
for _ in p:
    break

i = 0
for c in s:
    for pp in p:
        i = i + 1
        if pp == c:
            break

print(i)
