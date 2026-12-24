"""Lemma 4.12: cubes inside individual morphism images."""
from common import words, L

def verify_internal():
    # Handle cuts within a single image directly.
    checked = 0
    for word in words:
        for length in range(1,len(word)//3+1):
            for start in range(len(word)-3*length+1):
                sums = [L(word[p:p+length])[1] for p in range(start,start+3*length,length)]
                assert len(set(sums)) > 1
                checked += 1
    print('Internal candidates:', checked)
    assert checked == 37


if __name__ == "__main__":
    verify_internal()
