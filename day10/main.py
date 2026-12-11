import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = list(map(Parse.chars2d, parse_input("./input.txt", Parse.two_lines)))
ans1 = 1
ans2 = 0


def bfs(x, y, area, targets):
    seen = set()
    q = deque([(x, y, 0, '')])

    while q:
        cx, cy, steps, path = q.popleft()
        seen.add((cx, cy))
        if (cx, cy) in targets:
            return (steps, path)

        for nx, ny in cardinal_moves_indicies(len(area[0]), len(area), cx, cy):
            if (nx, ny) not in seen and area[ny][nx] != '#':
                if nx > cx:
                    d = 'R'
                if nx < cx:
                    d = 'L'
                if ny > cy:
                    d = 'D'
                if ny < cy:
                    d = 'U'
                q.append((nx, ny, steps + 1, path + d))

    return (-1, '')


for region in data:
    shelters = []
    robots = []
    paths = []

    moves = 0
    uhh = 1

    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == 'S':
                shelters.append((x, y))
            elif region[y][x] == '@':
                robots.append((x, y))

    for x, y in robots:
        m, p = bfs(x, y, region, shelters)
        moves += m
        paths.append(p)
        print(p)
        uhh *= m

    ans1 *= moves
    ans2 += uhh


print(ans1, ans2)

'''
----D----DDD-RR--RR--
888877777654432221000

RRRRD----DDD---||--||
765433333210000122210

||||-||||DDDDRRUURRDD
DEFGGFEDCBA9876543210

RRRRDLLLLDDDDRRUURRDD
'''
