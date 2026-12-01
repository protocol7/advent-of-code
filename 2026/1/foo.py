#!/usr/bin/env python3

import sys
from collections import Counter
from math import prod

c = [int(x) for x, _ in Counter(sys.stdin).most_common()]

print(prod(c[:3]))
print(prod(c[-3:]))
