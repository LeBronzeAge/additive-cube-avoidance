# An Additive-Cube-Free Infinite Word over {0,1,3}

**Yuxuan Jiang · December 2026**

[Paper (PDF)](paper.pdf) · [Verification code](verification/) · [Expected output](verification/expected-output.txt)

This repository contains the manuscript and accompanying code used to verify the proposed morphism and reproduce the computational results in the paper.

## Running the verification

Requires Python 3.10 or later. No external packages are required.

From the root of this repository, execute

```sh
python3 verification/verify_all.py
```

The expected output is provided in [expected-output.txt](verification/expected-output.txt).

All assertions must remain enabled. A successful run terminates with exit status zero.

## Repository structure

Each verification script can also be run independently.

| File | Description |
| --- | --- |
| [verify_all.py](verification/verify_all.py) | Runs all verification procedures |
| [verify_binary.py](verification/verify_binary.py) | Checks the binary alphabet case |
| [verify_internal.py](verification/verify_internal.py) | Checks for additive cubes within individual morphism images |
| [verify_bounds.py](verification/verify_bounds.py) | Verifies the spectral and coordinate bounds |
| [verify_vectors.py](verification/verify_vectors.py) | Enumerates the admissible vectors |
| [verify_graph.py](verification/verify_graph.py) | Performs the exhaustive graph search |
| [common.py](verification/common.py) | Shared definitions and functions |
| [interval_arithmetic.py](verification/interval_arithmetic.py) | Certified interval arithmetic |

## Computational results

| Quantity | Result |
| --- | ---: |
| Binary words examined | 1,024 |
| Internal candidate cubes examined | 37 |
| Integer vectors examined | 54,587 |
| Admissible vectors | 2,211 |
| Starting vertices | 9 |
| Reachable vertices | 96,303 |
| Reachable vertices satisfying Equation (8) | **0** |

## Verification methods

### Binary alphabet

All binary words of length 10 are enumerated and checked for additive cubes.

### Individual morphism images (Lemma 4.12)

Each of the four images of the morphism in Equation (2) is checked exhaustively for additive cubes.

### Spectral and coordinate bounds (Sections 5.2–5.4)

The numerical bounds are verified using certified interval arithmetic with rational endpoints of denominator $10^{40}$.

The implementation uses outward rounding to ensure that each computed interval contains the exact value. The characteristic polynomial and eigenvector formula are taken from the paper.

### Admissible vectors (Section 5.4)

All integer vectors satisfying the coordinate bounds are enumerated and tested for membership in $U$.

To accelerate the computation, the entries of $Q$ are scaled by $10^{12}$ and approximated by integers. The resulting projection errors are bounded by 60 scaled units. Every membership test is checked with both increased and decreased thresholds to ensure an unambiguous classification.

### Exhaustive graph search (Section 6)

For each of the 256 letter quadruples, the possible correction pairs and transitions are precomputed.

A breadth-first search is then performed from the nine starting vertices in the restricted ancestor graph. Every reachable vertex is tested against the corresponding set of correction pairs.

The search terminates after visiting 96,303 distinct vertices, none of which satisfies Equation (8).

## Scope

The code verifies the computational claims underlying the proof. The mathematical justification for the finite reduction is given in Propositions 4.13 and 5.3.

The code does not search for new morphisms or formally verify the mathematical arguments.

## Acknowledgements

The finite graph method builds on the work of:

- [Cassaigne, Currie, Schaeffer and Shallit](https://arxiv.org/abs/1106.5204), Section 4.4.
- [Jamet and Rosenfeld](https://arxiv.org/abs/2611.17999), Definitions 19 and 30, Proposition 32, Theorem 33 and Section 6.

The verification code was developed with the assistance of OpenAI's ChatGPT.
