"""Advent of Code 2026. Day 2: Fulminating Farmland"""

program = "roygbv"
with open("input.txt") as f:
    program = f.read().strip()

from itertools import product

pattern = "roygbv"
poses = {v:i for i, v in enumerate(pattern)}
dists = {}
for x, y in product(pattern, repeat=2):
    if poses[x] > poses[y]:
        dists[(x, y)] = len(pattern) - (poses[x] - poses[y])
    elif poses[x] < poses[y]:
        dists[(x, y)] = poses[y] - poses[x]
    else:
        # Same value
        dists[(x, y)] = len(pattern)

print("Part 1:\t", sum(dists[pair] for pair in zip("r" + program, program)))

# Rearranging
# preferred nexts:
prefs = {
        "r": "vbgyo",
        "o": "rvbgy",
        "y": "orvbg",
        "g": "yorvb",
        "b": "gyorv",
        "v": "bgyor",
}
dist = 0
waypoint = "r"
newpoint = "r"

#program = "vrvbvg"
uniques = set(program)
while uniques:
    uniques.remove(newpoint)
    # First, from past waypoint to our current
    dist += dists[(waypoint, newpoint)]
    # then add the rest of the similar newpoints
    dist += (program.count(newpoint)-1) * len(pattern)

    # Find next
    waypoint = newpoint
    for l in prefs[waypoint]:
        if l in uniques:
            newpoint = l
            break
print("Part 2:\t", dist)
