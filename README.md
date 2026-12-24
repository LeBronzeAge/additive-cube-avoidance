# An Additive-Cube-Free Infinite Word over {0,1,3}

**Yuxuan Jiang · December 2026**

[Paper (PDF)](paper.pdf) · [Verification guide](verification/README.md) · [Expected output](verification/expected-output.txt)

This repository contains the manuscript and Python code for a construction of a right-infinite word over {0, 1, 3} in which no three consecutive non-empty blocks have both equal length and equal sum.

## Running the verification

Use Python 3.10 or later with assertions enabled. No external packages or network access are required. From the repository root, run

```sh
python3 verification/verify_all.py
```

A successful run exits with status zero and prints the [expected output](verification/expected-output.txt). The verifier computes the results from scratch and does not read that file.

To check an individual claim, append its name to the command. For example, to verify the bound on $|y_{n,1}|$, run

```sh
python3 verification/verify_all.py yn1
```

The [verification guide](verification/README.md) lists all 17 checks alongside the corresponding equations, lemmas and sections of the paper.

## Computational results

| Quantity | Result |
| --- | ---: |
| Binary words of length 10 examined | 1,024 |
| Candidate cubes examined within individual morphism images | 37 |
| Integer vectors satisfying Equation (23) | 54,587 |
| Admissible vectors in $U$ | 2,211 |
| Starting vertices in $S$ | 9 |
| Letter quadruples in $A^4$ | 256 |
| Reachable vertices in $R$ | 96,303 |
| Reachable vertices satisfying Equation (8) for some valid offsets | **0** |

## Repository structure

| File | Purpose |
| --- | --- |
| [verify_all.py](verification/verify_all.py) | Runs all checks or a single named check |
| [verify_binary.py](verification/verify_binary.py) | Checks the binary alphabet claim in the introduction |
| [verify_internal.py](verification/verify_internal.py) | Checks each morphism image for additive cubes (Lemma 4.12) |
| [verify_spectrum.py](verification/verify_spectrum.py) | Checks the characteristic polynomial, eigenvalues and left eigenvector formula (Section 5.2) |
| [verify_bounds.py](verification/verify_bounds.py) | Verifies the eigencoordinate and integer coordinate bounds (Sections 5.3–5.4) |
| [verify_vectors.py](verification/verify_vectors.py) | Enumerates the admissible vectors in $U$ (Section 5.4) |
| [verify_graph.py](verification/verify_graph.py) | Searches the restricted ancestor graph (Section 6) |
| [common.py](verification/common.py) | Defines the morphisms, matrices and shared operations |
| [interval_arithmetic.py](verification/interval_arithmetic.py) | Implements outward-rounded interval arithmetic |

## Verification methods

The verifier checks the numerical bounds using rational intervals with endpoints in multiples of $10^{-40}$. It then enumerates the integer vectors satisfying Equation (23). To test membership in $U$, it scales the entries of $Q$ by $10^{12}$ and approximates them by integers. For every vector, the membership decision must agree when all three thresholds are raised and lowered by 60 scaled units.

For each letter quadruple, the verifier precomputes the possible transitions and the pairs of correction vectors arising from a common choice of offsets. A breadth-first search starts from the nine vertices in $S$ and tests every reachable vertex against Equation (8), including the starting vertices.

## Scope and acknowledgements

Propositions 4.13 and 5.3 explain why the absence of a reachable vertex satisfying Equation (8) rules out additive cubes. The code verifies the computations for the morphism in Equation (2). It does not search for new morphisms or formally verify the mathematical arguments.

The finite graph method builds on the work of [Cassaigne, Currie, Schaeffer and Shallit](https://arxiv.org/abs/1106.5204) (Section 4.4) and [Jamet and Rosenfeld](https://arxiv.org/abs/2611.17999) (Definitions 19 and 30, Proposition 32, Theorem 33 and Section 6).

The verification code was developed with the assistance of OpenAI's ChatGPT. The manuscript includes a statement describing the use of AI throughout the project.
