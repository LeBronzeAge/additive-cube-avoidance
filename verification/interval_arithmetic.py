"""Outward-rounded rational interval arithmetic."""
from math import isqrt
import common

# Each interval [lo,hi] represents [lo/K,hi/K]. All rounding is outwards.
K = 10**40

def ceildiv(x, y):
    return -((-x)//y)

class I:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        b = interval(other)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        b = interval(other)
        p = [x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(min(p)//K, ceildiv(max(p),K))

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo*self.hi > 0
        return I(K*K//self.hi, ceildiv(K*K,self.lo))

    def __truediv__(self, other):
        return self * interval(other).reciprocal()

    def __rtruediv__(self, other):
        return self.reciprocal() * other

    def __abs__(self):
        return I(max(0,self.lo,-self.hi), max(-self.lo,self.hi))

def interval(x):
    if isinstance(x,I):
        return x
    assert type(x) is int
    return I(x*K,x*K)

def sqrt(x):
    assert x.lo >= 0
    return I(isqrt(x.lo*K),isqrt(x.hi*K)+1)

def norm(x):
    return sqrt(sum(abs(y)*abs(y) for y in x))

def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1)**j*y*det([row[:j]+row[j+1:] for row in m[1:]])
               for j,y in enumerate(m[0]))

def solve_row(m, v):
    # Solve h m = v by replacing one row at a time (Cramer's rule).
    d = det(m)
    assert abs(d).lo > 0
    return [det(m[:i]+[v]+m[i+1:])/d for i in range(4)]

def check(name, x, thousandths):
    assert x.hi*1000 < thousandths*K, name
    # Seven decimal places, rounded upwards, for a readable transcript.
    y = ceildiv(x.hi*10**7,K)
    print(f'{name} <= {y//10**7}.{y%10**7:07d}')

