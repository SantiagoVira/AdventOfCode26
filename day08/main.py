import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
[seed, starts, lengths] = [line.split(" ")[-1]
                           for line in parse_input("./input.txt", Parse.lines)]
start, length = int(starts), int(lengths)

ans1 = ''
ans2 = ''

nth_letter_to_step_number = lambda n: math.ceil(
    math.sqrt(2 * n + 0.25) - 0.5)
step_number_to_max_nth_letter = lambda step: 0.5 * (step ** 2 + step)


def get_copied_from(n):
    n -= len(seed)
    step = nth_letter_to_step_number(n)
    max_n_in_step = step_number_to_max_nth_letter(step)
    normal_order_idx_in_copied_chunk = max_n_in_step - n
    idx_copied_from = step + normal_order_idx_in_copied_chunk

    return int(idx_copied_from)


for l in range(start, start + length):
    idx = get_copied_from(l)
    while idx > len(seed):
        idx = get_copied_from(idx)
    ans1 += seed[idx - 1]

for l in range(100000000000000 + start, 100000000000000 + start + length):
    idx = get_copied_from(l)
    while idx > len(seed):
        idx = get_copied_from(idx)
    ans2 += seed[idx - 1]

print(ans1, ans2)
