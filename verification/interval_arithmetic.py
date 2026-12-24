"""Outward-rounded rational interval arithmetic."""
from math import isqrt
import common
K = 10 ** 40

def ceildiv(x, y):
    return -(-x // y)

class Interval:
    """Closed interval [lo/K, hi/K]. All endpoints are integers in scaled units."""

    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = (lo, hi)

    def __add__(self, other):
        b = interval(other)
        return Interval(self.lo + b.lo, self.hi + b.hi)
    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return other + -self

    def __mul__(self, other):
        b = interval(other)
        p = [x * y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Interval(min(p) // K, ceildiv(max(p), K))
    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo * self.hi > 0
        return Interval(K * K // self.hi, ceildiv(K * K, self.lo))

    def __truediv__(self, other):
        return self * interval(other).reciprocal()

    def __rtruediv__(self, other):
        return self.reciprocal() * other

    def __abs__(self):
        return Interval(max(0, self.lo, -self.hi), max(-self.lo, self.hi))

def interval(x):
    if isinstance(x, Interval):
        return x
    assert type(x) is int
    return Interval(x * K, x * K)

def sqrt(x):
    """One unit above the integer floor always encloses the upper root."""
    assert x.lo >= 0
    return Interval(isqrt(x.lo * K), isqrt(x.hi * K) + 1)

def norm(x):
    return sqrt(sum((abs(y) * abs(y) for y in x)))


def det(matrix):
    """Laplace expansion along the first row, for integers or intervals."""
    if len(matrix) == 1:
        return matrix[0][0]
    total = 0
    for column, entry in enumerate(matrix[0]):
        minor = [row[:column] + row[column+1:] for row in matrix[1:]]
        total += (-1)**column * entry * det(minor)
    return total


def solve_row(matrix, target):
    """Solve h matrix = target by Cramer's rule on the transpose."""
    denominator = det(matrix)
    assert abs(denominator).lo > 0, "Determinant interval contains zero"
    solution = []
    for index in range(len(matrix)):
        replaced = matrix.copy()
        replaced[index] = target
        solution.append(det(replaced) / denominator)
    return solution
