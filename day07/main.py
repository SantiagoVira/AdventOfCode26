import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)
ans1 = 0
ans2 = 0

locs = {}
q = deque([])
for line in data:
    if "at" in line:
        [chars, _, _, coords] = line.split(" ")
        x, y = list(map(int, coords.split(",")))
        locs[chars] = (x, y)
    else:
        q.append(line)

while q:
    line = q.popleft()
    if "between" in line:
        [chars, _, _, p1, _, p2] = line.split(" ")
        if p1 in locs and p2 in locs:
            p1, p2 = locs[p1], locs[p2]
            locs[chars] = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
        else:
            q.append(line)
    else:
        [chars, _, delta, _, p] = line.split(" ")
        if p in locs:
            p = locs[p]
            dx, dy = list(map(int, delta.split(",")))
            locs[chars] = (p[0] + dx, p[1] + dy)
        else:
            q.append(line)

    if "SHOVEL" in locs:
        print("SHOVEL", locs["SHOVEL"])
    if "X" in locs:
        print("X", locs["X"])


print(ans1, ans2)
