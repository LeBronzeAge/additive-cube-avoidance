"""Equations (1) and (2). The column order throughout is 0, 1, 3, 4."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO. Verification requires assertions.")

A = "0134"
phi = {"0": "03", "1": "43", "3": "1", "4": "01"}
tau = {"0": "31101003", "1": "010010030", "3": "3013313", "4": "31303303"}


def L(word):
    """Length and digit sum."""
    return len(word), sum(map(int, word))


def psi(word):
    """Parikh vector in the fixed alphabet order."""
    return tuple(word.count(letter) for letter in A)


def prefixes(word):
    """All proper prefixes, including the empty word."""
    for offset in range(len(word)):
        yield word[:offset]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def apply(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def plus(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def differences(first, second, third, fourth):
    """The two second differences in (6), (7) and (11)."""
    def delta(x, y, z):
        return tuple(a - 2*b + c for a, b, c in zip(x, y, z, strict=True))

    return delta(first, second, third), delta(second, third, fourth)


# Build matrices from the morphisms, one column per letter.
M = list(zip(*(psi(phi[a]) for a in A)))
GAMMA = list(zip(*(L(tau[a]) for a in A)))


def candidates(word):
    """Yield (start, block length, three sums) for each possible cube."""
    for size in range(1, len(word) // 3 + 1):
        for start in range(len(word) - 3*size + 1):
            sums = []
            for block in range(3):
                left = start + block*size
                sums.append(L(word[left:left + size])[1])
            yield start, size, sums


def verify_data():
    """Check the displayed prefixes, matrices and worked cut examples."""
    assert M == [(1,0,0,1), (0,0,1,1), (1,1,0,0), (0,1,0,0)], M
    assert GAMMA == [(8,9,7,8), (9,5,14,16)], GAMMA
    source = "0"
    for _ in range(7):
        source = "".join(phi[a] for a in source)
    assert source.startswith("031430110343430310110")
    image = "".join(tau[a] for a in source)
    assert image.startswith("311010033013313010010030")
    for cut, position, offset in [(2,0,2), (6,0,6), (11,1,3), (28,3,4)]:
        complete = "".join(tau[a] for a in source[:position])
        partial = tau[source[position]][:offset]
        assert image[:cut] == complete + partial, cut

    def children(position):
        start = sum(len(phi[a]) for a in source[:position])
        return range(start, start + len(phi[source[position]]))

    assert list(children(2)) == [3, 4] and source[4] == "3"
    assert psi(source[:4]) == plus(apply(M, psi(source[:2])), psi("4")) == (1,1,1,1)
    assert 1 in children(0) and 2 in children(1)
    assert all(L(block) == (3, 3) for block in ("003", "111", "030"))
