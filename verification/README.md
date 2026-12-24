# Verification guide

For *An Additive-Cube-Free Infinite Word over {0,1,3}* by Yuxuan Jiang.

Use Python 3.10 or later with assertions enabled. No installation or external data is needed. From the directory containing the `verification/` folder, run

```sh
python3 verification/verify_all.py
```

The full run checks every item below and prints the updated [expected output](expected-output.txt). The program never reads that transcript. An assertion failure or nonzero exit means verification did not complete. For a single claim, copy its command below. Inside the verification directory omit `verification/` from each command.

## Find a claim

| Paper | Check | Command | Implementation |
|---|---|---|---|
| Introduction | All 1,024 length-ten binary words contain a cube | `python3 verification/verify_all.py binary` | [verify_binary](verify_binary.py) |
| §§2–4 | Prefixes, Figure 2 offsets, matrices and parent examples | `python3 verification/verify_all.py data` | [verify_data](common.py) |
| Lemma 4.12 | All 37 internal candidates fail | `python3 verification/verify_all.py internal` | [verify_internal](verify_internal.py) |
| §5.2 | Polynomial, eigenvector identity, four rounded roots, expanding and contracting moduli, invertible Q | `python3 verification/verify_all.py spectrum` | [spectrum](verify_spectrum.py) |
| (16) | Absolute value of y(i,3) below 3.362 | `python3 verification/verify_all.py yi3` | [correction](verify_bounds.py) |
| §5.3 | −62.884 < det(F) < −62.883 | `python3 verification/verify_all.py determinant` | [verify_determinant](verify_bounds.py) |
| (19) | Absolute value of y(n,1) below 2.757 | `python3 verification/verify_all.py yn1` | [y_n_bound](verify_bounds.py) |
| After (19) | Absolute value of y(n,2) below 1.932 | `python3 verification/verify_all.py yn2` | [y_n_bound](verify_bounds.py) |
| After (20) | D₁ / (abs(λ₁) − 1) below 2.941 | `python3 verification/verify_all.py D1` | [verify_bounds](verify_bounds.py) |
| After (20) | D₂ / (abs(λ₂) − 1) below 1.755 | `python3 verification/verify_all.py D2` | [verify_bounds](verify_bounds.py) |
| (21) | Absolute values of y(i,1) and y(i,2) below 2.941 and 1.932 | `python3 verification/verify_all.py yi1-yi2` | [verify_bounds](verify_bounds.py) |
| (23) | Four bounds and integer limits 9, 6, 8, 6 | `python3 verification/verify_all.py coordinates` | [coordinate_bound](verify_bounds.py) |
| §5.4 | Box size 54,587 from the stated limits | `python3 verification/verify_all.py box` | [verify_box](verify_vectors.py) |
| (22)–(23) | Exactly 2,211 admissible vectors | `python3 verification/verify_all.py U` | [verify_vectors](verify_vectors.py) |
| Definition 4.10 and §5.4 | Nine distinct starts, all in the restricted graph | `python3 verification/verify_all.py starts` | [verify_starts](verify_graph.py) |
| §6 | Build correction pairs and transitions for 256 quadruples | `python3 verification/verify_all.py tables` | [build_tables](verify_graph.py) |
| §6 and (8) | 96,303 reachable vertices and zero hits | `python3 verification/verify_all.py R` | [verify_graph](verify_graph.py) |

## How to audit the checks

- **Bounds.** [Interval arithmetic](interval_arithmetic.py) uses integer endpoints in units of 10⁻⁴⁰. Strict inequalities use exact scaled integers. The output shows the thresholds from the paper. Commands D1 and D2 check the ratios in Section 5.3.
- **Vector membership.** After scaling by 10¹² the entrywise approximation error is below one unit. The coordinate limits sum to 29, so the complex modulus error is at most 58 units. The three tests together must give the same result with thresholds shifted by +60 and −60 for every vector.
- **Graph.** Both corrections in each pair come from one offset tuple. The search checks every dequeued vertex, including the nine starts. The absence of hits is checked separately from the vertex count.

Individual commands recompute any necessary prerequisites. The box command only counts the stated coordinate ranges. Run coordinates to derive those ranges. The graph command runs the full traversal because checking a partial traversal cannot certify the absence of hits.

These checks cover the computations. Propositions 4.13 and 5.3 in the manuscript explain why the graph search suffices. The code was developed with OpenAI ChatGPT assistance.
