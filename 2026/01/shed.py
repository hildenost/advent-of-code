"""Advent of Code 2026. Day 1: Dusty Shed"""

from collections import Counter

with open("input.txt") as f:
    ids = f.read().splitlines()

counted = Counter(ids)
(a, _), (b, _), (c, _), *__, (d, _), (e, _), (f, _) = counted.most_common()

print("Part 1:\t", int(a)*int(b)*int(c))
print("Part 2:\t", int(d)*int(e)*int(f))

# Uten Counter
uids=set(ids)
counted = [(ids.count(v), int(v)) for v in uids]
(_, a), (_, b), (_, c), *__, (_, d), (_, e), (_, f) = sorted(counted)
print("Part 1:\t", int(d)*int(e)*int(f))
print("Part 2:\t", int(a)*int(b)*int(c))

