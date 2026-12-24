"""Run the complete verifier or select a claim by name. See --help."""
import argparse

from common import GAMMA, M, verify_data
from verify_binary import verify_binary
from verify_bounds import verify_bounds
from verify_graph import build_tables, verify_graph, verify_starts
from verify_internal import verify_internal
from verify_spectrum import spectrum
from verify_vectors import verify_box, verify_vectors

BOUNDS = ("determinant", "yi3", "yn1", "yn2", "D1",
          "D2", "yi1-yi2", "coordinates")
CLAIMS = ("all", "binary", "data", "internal", "spectrum", *BOUNDS,
          "box", "U", "starts", "tables", "R")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("claim", nargs="?", default="all", choices=CLAIMS)
    claim = parser.parse_args().claim
    if claim == "all":
        verify_binary()
        Q = verify_bounds()
        admissible = verify_vectors(Q)
        verify_internal()
        verify_graph(admissible)
    elif claim == "binary":
        verify_binary()
    elif claim == "data":
        verify_data()
        print("Prefixes and examples verified. M =", M, "Gamma =", GAMMA)
    elif claim == "internal":
        verify_internal()
    elif claim == "spectrum":
        spectrum()
        print("Verified p(t), f(t), roots -1.5051, 1.6903, 0.4074 +/- 0.4766i and Q")
    elif claim in BOUNDS:
        verify_bounds(claim)
    elif claim == "box":
        print("Box size:", verify_box())
    elif claim == "U":
        verify_vectors()
    elif claim == "starts":
        starts = verify_starts(verify_vectors())
        print("Starting vertices in the restricted graph:", len(starts))
    elif claim == "tables":
        targets, _ = build_tables()
        print("Letter quadruples:", len(targets))
    elif claim == "R":
        verify_graph()


if __name__ == "__main__":
    main()
