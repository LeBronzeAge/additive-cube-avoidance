# An Additive-Cube-Free Infinite Word over {0,1,3}

**Yuxuan Jiang · December 2026**

[Paper (PDF)](paper.pdf) · [Verification guide](verification/README.md) · [Expected output](verification/expected-output.txt)

This repository contains the manuscript and accompanying computational verification of a construction of a right-infinite additive-cube-free word over {0,1,3}.

## Running the verification

Requires Python 3.10 or later. No external packages are required.

From the repository root, run

```sh
python3 verification/verify_all.py
```

All assertions must remain enabled. A successful run exits with status zero and reproduces the [expected output](verification/expected-output.txt).

Instructions for verifying individual computational claims can be found in the [verification guide](verification/README.md).

## Computational results

| Quantity | Result |
| --- | ---: |
| Binary words examined | 1,024 |
| Internal candidate cubes examined | 37 |
| Integer vectors examined | 54,587 |
| Admissible vectors | 2,211 |
| Starting vertices | 9 |
| Reachable vertices | 96,303 |
| Reachable vertices satisfying Equation (8) for some valid offsets | **0** |

## Verification methods

The numerical inequalities are verified using certified interval arithmetic with rational endpoints and outward rounding. The admissible vectors are then enumerated, followed by an exhaustive breadth-first search of the restricted ancestor graph.

The mathematical justification for the computational proof is given in the manuscript.

## Acknowledgements

The finite graph method builds on the work of [Cassaigne, Currie, Schaeffer and Shallit](https://arxiv.org/abs/1106.5204) and [Jamet and Rosenfeld](https://arxiv.org/abs/2611.17999).

The verification code was developed with the assistance of OpenAI's ChatGPT.
