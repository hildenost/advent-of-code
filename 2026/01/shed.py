"""Advent of Code 2026. Day 1: Dusty Shed"""

from collections import Counter

with open("input.txt") as f:
    ids = f.read().splitlines()

counted = Counter(ids)

(a, _), (b, _), (c, _) = counted.most_common()[:3]
print("Part 1:\t", int(a)*int(b)*int(c))

(a, _), (b, _), (c, _) = counted.most_common()[-3:]
print("Part 2:\t", int(a)*int(b)*int(c))

