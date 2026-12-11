import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)
ans1 = 2026
ans2 = 0

# NO AI WAS USED I NEEDED TO WRITE ALL THIS OUT AND THINK IT THRU


class Instruction:
    def __init__(self, words: List[str]):
        self.factor = 1 if words[0] == 'acc' else -1
        self.diff = int(words[2]) if words[0] == 'acc' else int(words[0])
        if len(words) > 3:
            self.bound = int(words[-1])
            if words[-2] == '<':
                self.check_op = '<'
                self.check_condition = lambda x: x < self.bound
            else:
                self.check_op = '>'
                self.check_condition = lambda x: x > self.bound
        else:
            self.bound = None
            self.check_op = None
            self.check_condition = lambda _: True

    def apply(self, inp):
        if self.check_condition(inp):
            return self.factor * inp + self.diff
        return inp

    def get_valid_range(self):
        if self.bound == None:
            return (-math.inf, math.inf)
        elif self.check_op == '<':
            return (-math.inf, self.bound - 1)
        else:
            return (self.bound + 1, math.inf)


insts = []
for line in data:
    words = line.split(" ")[2:]
    inst = Instruction(words)
    ans1 = inst.apply(ans1)
    insts.append(inst)


@cache
def dfs(start, end, i):
    start, end = sorted([start, end])
    if i == len(insts):
        return int(start <= 2026 <= end)

    res = 0
    instruction = insts[i]
    start, end = sorted([start, end])
    instruction_start, instruction_end = instruction.get_valid_range()

    if instruction_start <= start and instruction_end >= end:
        # Current instruction applies to whole range
        res = dfs(instruction.apply(start),
                  instruction.apply(end), i + 1)
    elif instruction_start <= start and instruction_end >= start:
        # Current instruction applies to first part of range
        res += dfs(instruction.apply(start),
                   instruction.apply(instruction_end), i + 1)
        res += dfs(instruction_end + 1, end, i + 1)
    elif instruction_start <= end and instruction_end >= end:
        # Current instruction applies to last part of range
        res += dfs(start, instruction_start - 1, i + 1)
        res += dfs(instruction.apply(instruction_start),
                   instruction.apply(end), i + 1)
    else:
        # Current instruction applies to no part of the range
        # The instruction will always have at least 1 end at infinity, therefore the case
        # where its range is entirely contained in [start, end] is not possible
        res += dfs(start, end, i + 1)

    return res


ans2 = dfs(-math.inf, math.inf, 0)
print(ans1, ans2)
