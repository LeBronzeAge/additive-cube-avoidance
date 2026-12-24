"""Sections 5.3 and 5.4. Decimal limits are exact integers in thousandths."""
from common import GAMMA, L, dot, prefixes, tau
from interval_arithmetic import Interval, K, det, interval, norm, solve_row
from verify_spectrum import spectrum

Y_I3_LIMIT = 3362
Y_N_LIMITS = (2757, 1932)
D_RATIO_LIMITS = (2941, 1755)
Y_I_LIMITS = tuple(map(max, Y_N_LIMITS, D_RATIO_LIMITS))
COORDINATES = (9279, 6791, 8650, 6624)
BOX = tuple(limit // 1000 for limit in COORDINATES)


def decimal(limit):
    return f"{limit // 1000}.{limit % 1000:03d}"


def check(name, bound, limit, show):
    """Compare exact scaled integers before displaying the paper's inequality."""
    assert bound.hi * 1000 < limit * K, f"{name} failed strict limit {decimal(limit)}"
    if show:
        print(f"{name} < {decimal(limit)}")


def correction(rows):
    """Equation (14). Project zero, psi(0) and psi(4) and double the diameter."""
    points = [[interval(0)] * len(rows)]
    for column in (0, 3):
        points.append([row[column] for row in rows])
    diameter = 0
    for left in points:
        for right in points:
            distance = norm([a - b for a, b in zip(left, right)])
            diameter = max(diameter, distance.hi)
    return Interval(0, 2 * diameter)


def verify_determinant(F, detailed):
    value = det(F)
    assert -62884*K < 1000*value.lo and 1000*value.hi < -62883*K, "det(F)"
    assert abs(value).lo > 62*K
    if detailed:
        print("Verified -62.884 < det(F) < -62.883")



def y_n_bound(F, theta):
    """Equation (19) and its analogue for theta_2."""
    h = solve_row(F, theta)
    projections = []
    for image in tau.values():
        for prefix in prefixes(image):
            projections.append(dot(h[:2], L(prefix)))
    largest = max(x.hi for x in projections)
    smallest = min(x.lo for x in projections)
    diameter = Interval(0, largest - smallest)
    return 2 * diameter + Y_I3_LIMIT * norm(h[2:]) / 1000


def coordinate_bound(Q, index):
    """Section 5.4. Row index of Q inverse times the four absolute limits."""
    unit = [int(i == index) for i in range(4)]
    row = solve_row(Q, unit)
    limits = (*Y_I_LIMITS, Y_I3_LIMIT, Y_I3_LIMIT)
    return dot(map(abs, row), limits) / 1000


def verify_bounds(only=None):
    """Report one requested claim or all bounds in the original order."""
    first, second, modulus, Q = spectrum()
    F = GAMMA + Q[2:]
    def show(claim):
        return only in (None, claim)

    if only in (None, "determinant", "yn1", "yn2", "yi1-yi2"):
        verify_determinant(F, show("determinant"))
    if only not in ("determinant", "D1", "D2"):
        bound = correction(Q[2:]) / (1 - modulus)
        check("|y_{i,3}|", bound, Y_I3_LIMIT, show("yi3"))

    for index, root in enumerate((first, second)):
        number = index + 1
        if only in (None, "yi1-yi2", "coordinates", f"yn{number}"):
            bound = y_n_bound(F, Q[index])
            check(f"|y_{{n,{number}}}|", bound, Y_N_LIMITS[index], show(f"yn{number}"))
        if only in (None, "yi1-yi2", "coordinates", f"D{number}"):
            bound = correction([Q[index]]) / (abs(root) - 1)
            check(f"D_{number} / (|lambda_{number}| - 1)", bound,
                  D_RATIO_LIMITS[index], show(f"D{number}"))

    assert Y_I_LIMITS == (2941, 1932)
    if show("yi1-yi2"):
        for j, limit in enumerate(Y_I_LIMITS, start=1):
            print(f"|y_{{i,{j}}}| < {decimal(limit)}")
    if only in (None, "coordinates"):
        for index, limit in enumerate(COORDINATES):
            check(f"|x_{index+1}|", coordinate_bound(Q, index), limit, True)
        assert BOX == (9, 6, 8, 6)
        print(", ".join(f"|x_{j}| <= {v}" for j, v in enumerate(BOX, 1)))
    return Q


if __name__ == "__main__":
    verify_bounds()
