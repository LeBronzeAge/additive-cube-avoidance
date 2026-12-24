"""Introduction: binary words of length ten."""
from itertools import product
import common

def verify_binary():
    # Introduction. A binary block is determined up to permutation by length and sum.
    def no_binary_cube(w):
        return all(len({sum(w[i+j*k:i+(j+1)*k]) for j in range(3)}) > 1
                   for k in range(1,len(w)//3+1) for i in range(len(w)-3*k+1))

    assert not any(no_binary_cube(w) for w in product((0,1),repeat=10))
    print('Binary words checked: 1024')


if __name__ == "__main__":
    verify_binary()
