import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.lines)
ans1 = 2026
ans2 = 0

for line in data:
    words = line.split(" ")[2:]

    if words[0] == 'acc':
        if len(words) > 3:
            # conditional
            if words[-2] == '<' and ans1 < int(words[-1]):
                ans1 += int(words[2])
            elif words[-2] == '>' and ans1 > int(words[-1]):
                ans1 += int(words[2])
        else:
            ans1 += int(words[2])
    else:
        if len(words) > 3:
            # conditional
            if words[-2] == '<' and ans1 < int(words[-1]):
                ans1 = int(words[0]) - ans1
            elif words[-2] == '>' and ans1 > int(words[-1]):
                ans1 = int(words[0]) - ans1
        else:
            ans1 = int(words[0]) - ans1


# q = deque([(2026, len(data) - 1)])
# s = set()

# while q:
#     acc_needed, idx = q.pop()

#     if idx == -1:
#         ans2 += 1
#         if ans2 % 100000 == 0:
#             print(len(q), ans2)
#         continue
#     words = data[idx].split(" ")[2:]

#     if words[0] == 'acc':
#         if len(words) == 3:  # easy case
#             diff = int(words[2])
#             new_acc_needed = acc_needed - diff
#             if (new_acc_needed, idx - 1) not in s:
#                 s.add((new_acc_needed, idx - 1))
#                 q.append((new_acc_needed, idx - 1))
#         else:
#             # conditional
#             if words[-2] == '<':
#                 # less than conditional
#                 upper_bound = int(words[-1])
#                 diff = int(words[2])
#                 if acc_needed >= upper_bound and (acc_needed, idx - 1) not in s:
#                     # Skip conditional
#                     s.add((acc_needed, idx - 1))
#                     q.append((acc_needed, idx - 1))
#                 new_acc_needed = acc_needed - diff
#                 if new_acc_needed < upper_bound and (new_acc_needed, idx - 1) not in s:
#                     # Valid new acc path
#                     s.add((new_acc_needed, idx - 1))
#                     q.append((new_acc_needed, idx - 1))

#             elif words[-2] == '>':
#                 # greater than conditional
#                 lower_bound = int(words[-1])
#                 diff = int(words[2])
#                 if acc_needed <= lower_bound and (acc_needed, idx - 1) not in s:
#                     # Skip conditional
#                     s.add((acc_needed, idx - 1))
#                     q.append((acc_needed, idx - 1))
#                 new_acc_needed = acc_needed - diff
#                 if new_acc_needed > lower_bound and (new_acc_needed, idx - 1) not in s:
#                     # Valid new acc path
#                     s.add((new_acc_needed, idx - 1))
#                     q.append((new_acc_needed, idx - 1))
#     else:
#         if len(words) == 3:  # easy case
#             diff = int(words[0])
#             new_acc_needed = diff - acc_needed
#             if (new_acc_needed, idx - 1) not in s:
#                 s.add((new_acc_needed, idx - 1))
#                 q.append((new_acc_needed, idx - 1))
#         if len(words) > 3:
#             # conditional
#             if words[-2] == '<':
#                 # less than conditional
#                 upper_bound = int(words[-1])
#                 diff = int(words[0])
#                 if acc_needed >= upper_bound and (acc_needed, idx - 1) not in s:
#                     # Skip conditional
#                     s.add((acc_needed, idx - 1))
#                     q.append((acc_needed, idx - 1))
#                 new_acc_needed = diff - acc_needed
#                 if new_acc_needed < upper_bound and (new_acc_needed, idx - 1) not in s:
#                     # Valid new acc path
#                     s.add((new_acc_needed, idx - 1))
#                     q.append((new_acc_needed, idx - 1))

#             elif words[-2] == '>':
#                 # less than conditional
#                 lower_bound = int(words[-1])
#                 diff = int(words[0])
#                 if acc_needed <= lower_bound and (acc_needed, idx - 1) not in s:
#                     # Skip conditional
#                     s.add((acc_needed, idx - 1))
#                     q.append((acc_needed, idx - 1))
#                 new_acc_needed = diff - acc_needed
#                 if new_acc_needed > lower_bound and (new_acc_needed, idx - 1) not in s:
#                     # Valid new acc path
#                     s.add((new_acc_needed, idx - 1))
#                     q.append((new_acc_needed, idx - 1))


print(ans1, ans2)
