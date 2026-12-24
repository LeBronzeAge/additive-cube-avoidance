"""Section 5.4. Classify every lattice point in (23) using (22)."""
from itertools import product
from math import prod

from common import dot
from interval_arithmetic import K
from verify_bounds import BOX, Y_I3_LIMIT, Y_I_LIMITS, verify_bounds

SCALE = 10**12
MARGIN = 60


def verify_box():
    size = prod(2 * radius + 1 for radius in BOX)
    assert size == 54587, size
    return size


def scaled_rows(Q):
    """Certify entrywise error below one scaled unit, including rounding."""
    result = []
    for row in Q:
        integers = []
        for entry in row:
            midpoint = (entry.lo + entry.hi) * SCALE
            nearest = (midpoint + K) // (2*K)
            assert abs(SCALE * entry - nearest).hi < K, nearest
            integers.append(nearest)
        result.append(integers)
    # Each real projection errs by at most sum(BOX). For the complex
    # modulus use the sum of the two component errors.
    assert 2 * sum(BOX) < MARGIN
    return result


def inside(projections, margin):
    """Apply all three strict tests together. Compare squared complex moduli."""
    first, second, real, imag = projections
    limit1, limit2, limit3 = [
        value * SCALE // 1000 + margin for value in (*Y_I_LIMITS, Y_I3_LIMIT)
    ]
    return (abs(first) < limit1 and abs(second) < limit2
            and real*real + imag*imag < limit3*limit3)


def verify_vectors(Q=None):
    if Q is None:
        Q = verify_bounds()
    rows = scaled_rows(Q)
    ranges = [range(-radius, radius + 1) for radius in BOX]
    admissible = set()
    checked = 0
    for vector in product(*ranges):
        checked += 1
        projections = [dot(row, vector) for row in rows]
        strict = inside(projections, -MARGIN)
        relaxed = inside(projections, MARGIN)
        assert strict == relaxed, f"Ambiguous membership for {vector}"
        if strict:
            admissible.add(vector)
    assert checked == verify_box(), checked
    assert len(admissible) == 2211, len(admissible)
    print("Box size:", checked)
    print("|U| =", len(admissible))
    return admissible


if __name__ == "__main__":
    verify_vectors()
