"""Section 5.4: enumerate admissible vectors."""
from itertools import product
from interval_arithmetic import K
from verify_bounds import verify_bounds

def verify_vectors(Q=None):
    if Q is None:
        Q = verify_bounds()
    # Section 5.4. Scaled projection errors are at most 29 in each real row
    # and at most 29*sqrt(2) < 60 in the complex modulus. Test both margins.
    S = 10**12
    B = [[((x.lo+x.hi)*S+K)//(2*K) for x in row] for row in Q]
    for row,ints in zip(Q,B):
        for x,t in zip(row,ints):
            assert abs(S*x-t).hi < K
    U = set()
    nbox = 0
    for z in product(range(-9,10),range(-6,7),range(-8,9),range(-6,7)):
        nbox += 1
        p,q,r,s = [sum(x*y for x,y in zip(row,z)) for row in B]
        def test(d):
            return (abs(p)<2941*S//1000+d and abs(q)<1932*S//1000+d
                    and r*r+s*s < (3362*S//1000+d)**2)
        assert test(60) == test(-60), z
        if test(60):
            U.add(z)
    print('Box size:',nbox,'Admissible vectors:',len(U))
    assert nbox==54587 and len(U)==2211
    return U

if __name__ == "__main__":
    verify_vectors()
