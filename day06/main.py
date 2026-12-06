import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)
ans1 = 0
ans2 = 0

lights = defaultdict(list)
for line in data:
    segments = line.split('-')
    main = int(segments[0])
    connected = map(int, segments[1].split(","))
    for c in connected:
        lights[main].append(c)
        lights[c].append(main)

grid_size = int(math.sqrt(len(lights.keys())))
offsets = (20, 26)  # discovered by trial and error (first try tho yay)

q = deque([[k for k, v in lights.items() if len(v) == 2][0]])
grid = [[-1 for _ in range(grid_size)] for _ in range(grid_size)]
grid[0][0] = q[0]
locs = {q[0]: (0, 0)}

while q:
    l = q.popleft()
    x, y = locs[l]

    for adj in lights[l]:
        if adj not in locs:
            if len(lights[adj]) < 4:
                ax, ay = [p for p in cardinal_moves_indicies(
                    grid_size, grid_size, x, y) if grid[p[1]][p[0]] == -1 and (0 in p or grid_size - 1 in p)][0]
            else:
                e = [v for k, v in locs.items() if k in lights[adj]]
                ax, ay = max(e[0][0], e[1][0]), max(e[0][1], e[1][1])

            grid[ay][ax] = adj
            locs[adj] = (ax, ay)
            q.append(adj)

ans1 = grid[grid_size // 2][grid_size // 2]
ans2 = f"({locs[2026][0] + offsets[0]},{locs[2026][1] + offsets[1]})"

print(ans1, ans2)
