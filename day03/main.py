import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.chars2d)
ans1 = 0
ans2 = 0

h, w = len(data), len(data[0])

for y in range(len(data)):
    prevs_in_row = []
    for x in range(len(data[0])):
        if data[y][x] == '#':
            for p in prevs_in_row:
                diff = x - p
                if y + diff < len(data) and data[y + diff][p] == '#' and data[y + diff][x] == '#':
                    # Square
                    ans1 += 1
            prevs_in_row.append(x)

prevs = []
for y in range(len(data)):
    for x in range(len(data[0])):
        if data[y][x] == '#':
            for (px, py) in prevs:
                if px >= x:
                    continue
                diffx = x - px
                diffy = y - py

                bly, blx, bry, brx = py + diffx, px - diffy, y + diffx, x - diffy

                if coordinate_in_bounds(blx, bly, w, h) and coordinate_in_bounds(brx, bry, w, h) and data[bly][blx] == '#' and data[bry][brx] == '#':
                    # Square
                    ans2 += 1
            prevs.append((x, y))

print(ans1, ans2)
