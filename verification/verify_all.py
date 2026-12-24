"""Run all checks in the original order, reusing computed results."""
from verify_binary import verify_binary
from verify_bounds import verify_bounds
from verify_vectors import verify_vectors
from verify_internal import verify_internal
from verify_graph import verify_graph

def main():
    verify_binary()
    Q = verify_bounds()
    U = verify_vectors(Q)
    verify_internal()
    verify_graph(U)

if __name__ == "__main__":
    main()
