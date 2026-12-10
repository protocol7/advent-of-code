#!/usr/bin/env python3

import sys
from collections import defaultdict, deque
from heapq import heappush, heappop
from util import ORTHOGONAL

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

    rs = tuple(rs)
    ss = tuple(ss)

    # calc distances from S
    dists = {s: 0 for s in ss}
    q = deque(ss)
    while q:
        x, y = q.popleft()
        for dx, dy in ORTHOGONAL:
            xx = x + dx
            yy = y + dy

            if (xx, yy) in gr and (xx, yy) not in dists:
                dists[(xx, yy)] = dists[(x, y)] + 1
                q.append((xx, yy))

    def astar(graph, start):
        q = [(0, start, 0)]
        best = {tuple(start): 0}

        while q:
            _, rpos, length = heappop(q)

            if rpos == ss:
                return length

            for dx, dy in ORTHOGONAL:
                nrpos = []
                for x, y in rpos:
                    xx = x + dx
                    yy = y + dy

                    if (xx, yy) in graph:
                        nrpos.append((xx, yy))
                    else:
                        # don't move
                        nrpos.append((x, y))

                nrpos = tuple(nrpos)

                if length + 1 < best.get(nrpos, sys.maxsize):
                    best[nrpos] = length + 1
                    dist = max(dists[r] for r in nrpos)

                    heappush(q, (length + 1 + dist, nrpos, length + 1))

    m *= astar(gr, rs)

print(m)
