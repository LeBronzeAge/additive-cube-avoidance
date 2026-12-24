"""Sections 5.2–5.3: certified spectral and coordinate bounds."""
from common import words
from interval_arithmetic import I, K, interval, sqrt, norm, det, solve_row, check

def verify_bounds():
    # Section 5. The endpoints are integers in units of 10^(-18).
    def root(l):
        def p(t):
            return (((t-1)*t-2)*t+2)*t-1
        left = interval(l)/10**18
        right = interval(l+1)/10**18
        assert (p(left)*p(right)).hi < 0
        return I(left.lo,right.hi)

    a = root(-1505068413621472190)
    b = root(1690284494616613575)
    assert a.hi < -K and b.lo > K
    # The remaining quadratic has roots r +/- i*s by Vieta's formulas.
    r = (1-a-b)/2
    m = -1/(a*b)
    s = sqrt(m-r*r)
    assert s.lo > 0 and m.hi < K

    def real_row(t):
        v = [interval(1), t*(t-1), t-1, t-1+1/t]
        n = norm(v)
        return [x/n for x in v]

    # Real and imaginary parts of f(r+i*s), using 1/(r+i*s) = (r-i*s)/m.
    re = [interval(1), r*(r-1)-s*s, r-1, r-1+r/m]
    im = [interval(0), (2*r-1)*s, s, s-s/m]
    length = norm(re+im)
    re, im = [[x/length for x in row] for row in (re,im)]
    Q = [real_row(a),real_row(b),re,im]
    F = [[len(w) for w in words], [sum(map(int,w)) for w in words], re, im]
    assert abs(det(F)).lo > 62*K
    print('Absolute determinant of F exceeds 62')

    def twice_diameter(points):
        return 2*max(norm([a-b for a,b in zip(x,y)]).hi
                     for x in points for y in points)

    def correction(rows):
        pts = [[interval(0)]*len(rows)] + [[row[i] for row in rows] for i in (0,3)]
        return I(0,twice_diameter(pts))

    check('Contracting bound',correction([re,im])/(1-sqrt(m)),3362)
    for j,(z,terminal,back) in enumerate([(a,2757,2941),(b,1932,1755)]):
        h = solve_row(F,Q[j])
        vals = [h[0]*i+h[1]*sum(map(int,w[:i])) for w in words for i in range(len(w))]
        diameter = I(0,max(x.hi for x in vals)-min(x.lo for x in vals))
        check(f'Terminal {j+1}',2*diameter+3362*norm(h[2:])/1000,terminal)
        check(f'Backward {j+1}',correction([Q[j]])/(abs(z)-1),back)

    for i,lim in enumerate([9279,6791,8650,6624]):
        w = solve_row(Q,[int(k==i) for k in range(4)])
        bound = sum(abs(x)*y for x,y in zip(w,[2941,1932,3362,3362]))/1000
        check(f'Coordinate {i+1}',bound,lim)
    return Q

if __name__ == "__main__":
    verify_bounds()
