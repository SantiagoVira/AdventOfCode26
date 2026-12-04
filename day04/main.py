import sys
sys.path.append("..")
from helpers import *  # noqa

# Parse input
data = parse_input("./input.txt", Parse.chars2d)
ans1 = 0
ans2 = 0

for barcode in data:
    for rep_len in range(1, len(barcode) + 1):
        repeated = barcode[:rep_len]
        for idx in range(len(barcode)):
            if barcode[idx] != '?':
                if repeated[idx % len(repeated)] == '?':
                    repeated[idx % len(repeated)] = barcode[idx]
                elif repeated[idx % len(repeated)] != barcode[idx]:
                    break
        else:
            ans1 += rep_len
            break

data2 = [x for x in parse_input("./input.txt", Parse.chars) if x != '\n']
for rep_len in range(1, len(data2) + 1):
    repeated = data2[:rep_len]
    for idx in range(len(data2)):
        if data2[idx] != '?':
            if repeated[idx % len(repeated)] == '?':
                repeated[idx % len(repeated)] = data2[idx]
            elif repeated[idx % len(repeated)] != data2[idx]:
                break
    else:
        ans2 = rep_len
        break

print(ans1, ans2)
