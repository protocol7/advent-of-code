#!/usr/bin/env python3

import sys
sys.setrecursionlimit(10000)

def multiply(x):
    return lambda n: n * x

def replace(x, y):
    return lambda n: int(str(n).replace(str(x), str(y)))

def divide(x):
    return lambda n: n // x

def append(x):
    return lambda n: x if n == 0 else int(str(n) + str(x))

def octal():
    return lambda n: int(oct(n)[2:])

def bksp():
    return lambda n: 0 if n < 10 else int(str(n)[:-1])

# [*9] [0->3] [/3] [*5] [5] [oct] [1->9] [9] [bksp]
ops = [
    multiply(9),
    replace(0, 3),
    divide(3),
    multiply(5),
    append(5),
    octal(),
    replace(1, 9),
    append(9),
    bksp()
]


def press(n, s):
    if n in s:
        return

    s.add(n)

    for o in ops:
        nn = o(n)

        if nn > 9999:
            nn = n

        press(nn, s)

s = set()
press(0, s)

print(sum(s))
