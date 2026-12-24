"""Lemma 4.12. Test all cuts lying inside one image."""
from common import candidates, tau


def verify_internal():
    checked = 0
    for letter, image in tau.items():
        for start, size, sums in candidates(image):
            assert len(set(sums)) > 1, (letter, start, size, sums)
            checked += 1
    assert checked == 37, checked
    print("Internal candidates:", checked)


if __name__ == "__main__":
    verify_internal()
