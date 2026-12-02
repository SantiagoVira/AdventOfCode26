import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.chars)
ans1 = 0
ans2 = 0

pattern = 'roygbvroygbv'

for i in range(len(data)):
    prev_idx = pattern.index('r' if i == 0 else data[i - 1])
    ans1 += pattern.index(data[i], prev_idx + 1) - prev_idx

# Assume the pattern has all the letters.
# At every point, you go to the same value, which is worth 6 moves.
# There will be 5 instances which are only worth 5 moves, not 6.
ans2 = 6 * len(data) - 5

print(ans1, ans2)
