import time
import sys
sys.path.append("..")
sys.setrecursionlimit(10_000_000)
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.chars2d)
ans1 = 0
ans2 = 0

w, h = len(data[0]), len(data)


def get_opts(x, y):
    opts = set('|-F7LJ')

    neighbors = [data[ny][nx] if nx in range(
        w) and ny in range(h) else '#' for (nx, ny) in cardinal_moves_indicies(w, h, x, y, include_all=True)]

    if neighbors[0] in '-LJ#':  # Up cant connect
        opts -= set('|LJ')
    elif neighbors[0] != '.':  # Up can connect
        opts -= set("-F7#")
    if neighbors[1] in '|LF#':  # Right cant connect
        opts -= set('-LF')
    elif neighbors[1] != '.':  # Right can connect
        opts -= set('|7J#')
    if neighbors[2] in '-F7#':  # Down cant connect
        opts -= set('|F7')
    elif neighbors[2] != '.':  # Down can connect
        opts -= set('-LJ#')
    if neighbors[3] in '|7J#':  # Left cant connect
        opts -= set('-7J')
    elif neighbors[3] != '.':  # Left can connect
        opts -= set('|FL#')

    return opts


def render_board():
    for row in data:
        print("".join(row).replace('F', '┌').replace('L', '└').replace('J',
                                                                       '┘').replace('7', '┐'))


while True:
    changed = False
    for y in range(h):
        for x in range(w):
            if data[y][x] == '.':
                opts = get_opts(x, y)

                if len(opts) == 1:
                    data[y][x] = opts.pop()
                    changed = True

    # for row in data:
    #     print("".join(row))
    # input()

    if changed == False:
        break

times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
s = deque()
for y in range(h):
    for x in range(w):
        c = data[y][x]
        if c in times:
            ans1 += times[c] * (1 + y + 1000 * x)
        elif c == '.':
            s.append((x, y))


dir_opts = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
opps = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
moves = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}


def loop_len(x, y):
    ix, iy = x, y
    prev_dir = dir_opts[data[y][x]][0]
    x, y = x + moves[prev_dir][0], y + moves[prev_dir][1]
    curr_len = 1
    while (x, y) != (ix, iy):
        if data[y][x] in '.#':
            return -1
        next_dir = (set(dir_opts[data[y][x]]) - {opps[prev_dir]}).pop()
        prev_dir = next_dir
        dx, dy = moves[next_dir]
        x += dx
        y += dy
        curr_len += 1
    return curr_len


def dfs():
    if len(s) == 0:
        render_board()
        return True

    x, y = s.pop()

    opts = get_opts(x, y)
    for trace in opts:
        data[y][x] = trace

        if (loop_len(x, y) == -1 or len(s) == 0) and dfs():
            return True

        data[y][x] = '.'

    s.append((x, y))
    return False


start = time.time()

dfs()

for y in range(h):
    for x in range(w):
        c = data[y][x]
        if c in times:
            ans2 += times[c] * (1 + y + 1000 * x)

print(ans1, ans2)
print(time.time() - start)  # 27 seconds lol
