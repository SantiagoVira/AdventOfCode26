import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = Counter(parse_input("./input.txt", Parse.int_lines)).most_common()
ans1 = prod(x[0] for x in data[:3])
ans2 = prod(x[0] for x in data[-3:])


print(ans1, ans2)
