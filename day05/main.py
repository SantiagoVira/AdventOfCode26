import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)

q1 = deque([(0, 0)])
q2 = deque([0])
s1 = set()
s2 = set()

get_new_outputs = lambda num, c: list(set([
    num // 10, num * 10 + 9, num * 10 + 2, num * 9, num * 5, num // 2,
    int(str(num).replace('1', '9')),
    int(str(num).replace('0', '3')),
    int(oct(num)[2:])
]) - c)

while q1:
    depth, num = q1.popleft()
    if depth == 3:
        s1.add(num)
    else:
        q1.extend([(depth + 1, n) for n in get_new_outputs(num, s1)])

while q2:
    num = q2.popleft()
    if num <= 9999:
        s2.add(num)
        q2.extend(get_new_outputs(num, s2))

print(sum(s1), sum(s2))
