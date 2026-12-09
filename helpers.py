import math
from collections import Counter, deque, defaultdict
from typing import TypeVar, List, Tuple, Callable, Iterable
from copy import deepcopy
import itertools
from functools import cache, reduce
import heapq
import numpy as np
import os
from operator import mul
from scipy import linalg


T = TypeVar('T')


def prod(*args):
    if isinstance(args[0], Iterable) and len(args) == 1:
        return reduce(mul, args[0], 1)
    else:
        return reduce(mul, [*args], 1)


class Parse:
    def chars(string: str) -> List[str]:
        return list(string)

    def chars2d(string: str) -> List[List[str]]:
        return [list(line) for line in string.splitlines()]

    def ints(string: str) -> List[int]:
        return [int(c) for c in string]

    def ints2d(string: str) -> List[List[int]]:
        return [[int(c) for c in line] for line in string.splitlines()]

    def int_lines(string: str) -> List[int]:
        return [int(x) for x in string.splitlines()]

    def lines(string: str) -> List[str]:
        return string.splitlines()

    def two_lines(string: str) -> List[str]:
        return string.split("\n\n")

    def comma_sep(string: str) -> List[str]:
        return string.split(",")


def parse_input(path: str, parser: Callable[[str], T] = Parse.chars2d) -> T:
    with open(path) as f:
        return parser(f.read())


def check_list(arr: List[T], i: int, target: T) -> bool:
    return i in range(len(arr)) and arr[i] == target


def check_list2d(mat: List[List[T]], x: int, y: int, target: T) -> bool:
    return y in range(len(mat)) and x in range(len(mat[y])) and mat[y][x] == target


def coordinate_in_bounds(x: int, y: int, w: int, h=-1) -> bool:
    if h == -1:
        h = w

    return x in range(w) and y in range(h)


def cardinal_moves_indicies(w: int, h: int, x: int, y: int, include_all: bool = False, factor: int = 1) -> List[Tuple[int, int]]:
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    final = []
    for m in moves:
        px, py = m[0] * factor + x, m[1] * factor + y
        if include_all or coordinate_in_bounds(px, py, w, h):
            final.append((px, py))

    return final


def diagonal_moves_indices(w: int, h: int, x: int, y: int, include_all: bool = False) -> List[Tuple[int, int]]:
    moves = [(1, -1), (1, 1), (-1, 1), (-1, -1)]
    final = []
    for m in moves:
        px, py = m[0] + x, m[1] + y
        if include_all or coordinate_in_bounds(px, py, w, h):
            final.append((px, py))

    return final


def omni_moves_indicies(w: int, h: int, x: int, y: int, include_all: bool = False) -> List[Tuple[int, int]]:
    final = []
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            px, py = x + dx, y + dy
            if include_all or ((dy != 0 or dx != 0) and coordinate_in_bounds(px, py, w, h)):
                final.append((px, py))

    return final
