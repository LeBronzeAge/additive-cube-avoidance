"""Section 5.2. Prove the polynomial identities and enclose all four roots."""
from common import M, dot, verify_data
from interval_arithmetic import Interval, K, det, interval, norm, sqrt


def polynomial(t):
    return t*t*t*t - t*t*t - 2*t*t + 2*t - 1


def verify_identities():
    """Five exact evaluations determine each polynomial of degree at most four."""
    for t in range(5):
        shifted = [[t * (i == j) - M[i][j] for j in range(4)] for i in range(4)]
        assert det(shifted) == polynomial(t), t

        # Clear the denominator in f(t). The only nonzero residual is -p(t).
        scaled = [t, t*t*(t-1), t*(t-1), t*(t-1) + 1]
        residual = [dot(scaled, col) - t*x for col, x in zip(zip(*M), scaled)]
        assert residual == [0, -polynomial(t), 0, 0], (t, residual)


def isolate(left_endpoint):
    """Certify a root between consecutive multiples of 10^-18."""
    left = interval(left_endpoint) / 10**18
    right = interval(left_endpoint + 1) / 10**18
    assert (polynomial(left) * polynomial(right)).hi < 0, left_endpoint
    return Interval(left.lo, right.hi)


def verify_rounding(value, printed):
    """The entire interval must round to the printed four decimal places."""
    assert abs(10000 * value - printed).hi * 2 < K, printed


def real_row(t):
    row = [interval(1), t*(t-1), t-1, t-1 + 1/t]
    length = norm(row)
    return [x / length for x in row]


def spectrum():
    """Return the two expanding roots, contracting modulus and real matrix Q."""
    verify_data()
    verify_identities()
    first = isolate(-1505068413621472190)
    second = isolate(1690284494616613575)
    assert first.hi < -K and second.lo > K

    # Vieta gives the remaining sum and product. Positive imaginary part
    # proves these roots are distinct and account for the remaining degree.
    real = (1 - first - second) / 2
    modulus_squared = -1 / (first * second)
    imaginary = sqrt(modulus_squared - real*real)
    assert imaginary.lo > 0 and modulus_squared.hi < K
    verify_rounding(first, -15051)
    verify_rounding(second, 16903)
    verify_rounding(real, 4074)
    verify_rounding(imaginary, 4766)

    # Split f(real + i*imaginary) before normalising. Both rows share a norm.
    r, s = real, imaginary
    real_part = [interval(1), r*(r-1) - s*s, r-1, r-1 + r/modulus_squared]
    imag_part = [interval(0), (2*r-1)*s, s, s - s/modulus_squared]
    length = norm(real_part + imag_part)
    Q = [real_row(first), real_row(second),
         [x / length for x in real_part], [x / length for x in imag_part]]
    assert abs(det(Q)).lo > 0, "Q may be singular"
    return first, second, sqrt(modulus_squared), Q


if __name__ == "__main__":
    spectrum()
    print("Verified p(t), f(t), roots -1.5051, 1.6903, 0.4074 +/- 0.4766i and invertibility of Q")
