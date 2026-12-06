#!/usr/bin/env python3

import sys
from collections import defaultdict, deque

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

def bfs(graph, start):
    start = [[start]]

    q = deque(start)
    seen = set()

    while q:
        path = q.popleft()
        v = path[-1]
        for n in graph[v]:
            p = path + [n]
            if len(graph[n]) < 4:
                return p
            if n not in seen:
                q.append(p)
                seen.add(n)

print(max(nodes, key=lambda n: len(bfs(nodes, n))))
