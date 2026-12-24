"""Shared morphisms and integer vector operations."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO so all checks are active.")

A = '0134'
phi = dict(zip(A, ['03', '43', '1', '01']))
words = ['31101003', '010010030', '3013313', '31303303']
tau = dict(zip(A, words))

def L(word):
    return (len(word), sum(map(int, word)))

def psi(word):
    return tuple(word.count(letter) for letter in A)

def plus(x, y):
    return tuple(a+b for a,b in zip(x,y))

def second(x, y, z):
    return tuple(a-2*b+c for a,b,c in zip(x,y,z))

def differences(x, y, z, w):
    return second(x,y,z), second(y,z,w)

def transform(z, columns):
    return tuple(sum(x*y for x,y in zip(z,row)) for row in zip(*columns))

