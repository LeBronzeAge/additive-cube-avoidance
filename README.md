# An Additive-Cube-Free Infinite Word over {0,1,3}

[Verification entry point](verify_all.py) · [Expected output](expected-output.txt)

Computational supplement to Yuxuan Jiang's manuscript. The verifier checks the proposed morphism. It does not search for new morphisms.

## Reproduction

Use Python 3.10 or later. No packages, network access or external input files are required. Run from the directory containing the script.

```sh
python3 verify_all.py
```

Leave assertions enabled. The program refuses to run with optimisation enabled. A successful run exits with status zero and prints the values in `expected-output.txt`. On a failed assertion, stop and investigate the mismatch. Counts alone do not certify the search.

## Individual checks

Run any of these scripts directly from this directory:

| Script | Check |
| --- | --- |
| `verify_binary.py` | Binary alphabet |
| `verify_internal.py` | Individual morphism images |
| `verify_bounds.py` | Spectral and coordinate bounds |
| `verify_vectors.py` | Admissible vectors (recomputes bounds) |
| `verify_graph.py` | Graph search (recomputes bounds and vectors) |
| `verify_all.py` | All checks in original order |

`common.py` and `interval_arithmetic.py` contain shared definitions. No intermediate data files are required. The full run reuses the computed bounds and vectors rather than recomputing them.

## What is checked

- The introductory binary claim is checked on all 1,024 binary words of length 10. On a binary alphabet, length and sum determine both letter counts.
- The four images from Equation (2) are stored in the letter order 0, 1, 3, 4. The script checks 37 candidate cubes within them (Lemma 4.12).
- Sections 5.2–5.3 use rational interval endpoints with denominator 10^40. Addition is exact, multiplication and reciprocals round outwards, and square roots use integer square roots with outward bounds. Sign changes isolate two real roots in disjoint intervals. Vieta's formulas give a non-real conjugate pair for the remaining roots, establishing distinctness. The eigenvector formula and characteristic polynomial are taken from the manuscript. Cramer's rule gives the rows needed from the two inverses. The code checks all printed strict thresholds before rounding the output for display.
- Section 5.4 enumerates 54,587 vectors. Each entry of 10^12 Q lies within one unit of an integer used for the dot products. The absolute coordinate sum is at most 29. Thus the error per real projection is below 30 scaled units, and the complex modulus error is below 60 by the triangle inequality. For each vector the conjunction of the three tests must give the same answer with all thresholds increased and decreased by 60 scaled units. This leaves 2,211 vectors with no ambiguous classification.
- Section 6 uses integer tuples. For each of 256 letter quadruples the script stores every pair of corrections from the same offset tuple, as well as the possible child letters and both transition corrections. It checks that all nine seeds are in the restricted graph. A breadth-first traversal tests each reached vertex, including the seeds, against its correction set. The traversal ends when the queue is empty. It visits 96,303 distinct vertices and finds no terminal hit.

## Scope and attribution

The proof that avoiding a hit suffices is in the manuscript, especially Propositions 4.13 and 5.3. This program does not formally verify those mathematical arguments. The code was developed with OpenAI ChatGPT assistance. The finite graph method follows Cassaigne, Currie, Schaeffer and Shallit, [Section 4.4](https://arxiv.org/abs/1106.5204), and Jamet and Rosenfeld, [Definitions 19 and 30, Proposition 32, Theorem 33 and Section 6](https://arxiv.org/abs/2611.17999). The script precomputes the correction pairs for each letter quadruple before traversal.
