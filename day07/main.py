import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)
ans1 = ''
ans2 = ''

pts = {}
count = 0

for line in data:
    if "at" in line:
        [p1, _, _, coords] = line.split(" ")
        x, y = list(map(int, coords.split(",")))
        if p1 not in pts:
            pts[p1] = count
            count += 2
    elif "between" in line:
        [p1, _, _, p2, _, p3] = line.split(" ")  # p1 between p2 and p3
        if p1 not in pts:
            pts[p1] = count
            count += 2
        if p2 not in pts:
            pts[p2] = count
            count += 2
        if p3 not in pts:
            pts[p3] = count
            count += 2
    else:
        [p1, _, delta, _, p2] = line.split(" ")
        dx, dy = list(map(int, delta.split(",")))

        if p1 not in pts:
            pts[p1] = count
            count += 2
        if p2 not in pts:
            pts[p2] = count
            count += 2

equations = []
solutions = []


def add_line(terms, sol):
    eq = [0] * count
    for idx, coef in terms:
        eq[idx] = coef
    equations.append(eq)
    solutions.append(sol)


for line in data:
    if "at" in line:
        [p1, _, _, coords] = line.split(" ")
        x, y = list(map(int, coords.split(",")))
        add_line([[pts[p1], 1]], x)
        add_line([[pts[p1] + 1, 1]], y)
    elif "between" in line:
        [p1, _, _, p2, _, p3] = line.split(" ")  # p1 between p2 and p3
        # p1.x = p2.x/2 + p3.x/2
        # 0 = -p1.x + 0.5p2.x + 0.5p3.x
        # 0 = -p1.y + 0.5p2.y + 0.5p3.y
        add_line([[pts[p1], -1], [pts[p2], 0.5], [pts[p3], 0.5]], 0)
        add_line([[pts[p1] + 1, -1], [pts[p2] + 1, 0.5], [pts[p3] + 1, 0.5]], 0)
    else:
        [p1, _, delta, _, p2] = line.split(" ")
        dx, dy = list(map(int, delta.split(",")))
        # p1.x = p2.x + dx
        # -dx = -p1.x + p2.x
        # -dy = -p1.y + p2.y
        add_line([[pts[p1], -1], [pts[p2], 1]], -dx)
        add_line([[pts[p1] + 1, -1], [pts[p2] + 1, 1]], -dy)

# closest x to Ax = b
res = linalg.lstsq(np.asarray(equations), np.asarray(solutions))[0]

ans1 = (round(res[pts['SHOVEL']]), round(res[pts['SHOVEL'] + 1]))
ans2 = (round(res[pts['X']]), round(res[pts['X'] + 1]))

print(ans1, ans2)
