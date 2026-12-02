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

'''
First, assume every instruction will give you 6 steps.
This is not true, unless your code is all r's.
The ideal arrangem



r v b g y o
^   ^     


Switching from `v` to `b` would count as -1 from the 6 * len, and then from blue to green would be another -1, which is equivalent to switching from violet to green directly with -2
so i think 6 * len - 5 will always work because starting on reds the optimal solution is always to proceed to the same color, or keep going down the fewest steps you can go, which will always sum to a loss of 5
i lied it will always be 6 * len - (the greatest index in 'rvbgyo' of a letter that also exists in your pattern, for example if theres all reds you will never need to take a step down, so it would be 6 * len - 0, and if there were no 'o's in your pattern, you would only ever need to step down 4 times, not 5
'''
ans2 = 6 * len(data) - 5

print(ans1, ans2)
