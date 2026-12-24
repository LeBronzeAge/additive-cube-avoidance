"""Introduction. Every binary word of length ten contains an additive cube."""
from itertools import product

from common import candidates


def verify_binary():
    checked = 0
    for letters in product("01", repeat=10):
        word = "".join(letters)
        assert any(a == b == c for _, _, (a, b, c) in candidates(word)), word
        checked += 1
    assert checked == 1024, checked
    print("Binary words checked:", checked)


if __name__ == "__main__":
    verify_binary()
