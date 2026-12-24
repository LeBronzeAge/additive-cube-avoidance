"""Sections 4 and 6. Generate the restricted graph only as it is visited."""
from collections import deque
from itertools import product

from common import A, GAMMA, L, M, apply, differences, phi, plus, prefixes, psi, tau
from verify_vectors import verify_vectors


def starting_vertices():
    """Definition 4.10. Write out the three possible first separations."""
    zero = psi("")
    starts = set()
    for image in phi.values():
        if len(image) != 2:
            continue
        x, y = image
        unit = psi(x)
        negative = tuple(-entry for entry in unit)
        starts.add(((x,x,x,y), zero, unit))
        starts.add(((x,x,y,y), unit, negative))
        starts.add(((x,y,y,y), negative, zero))
    assert len(starts) == 9, starts
    return starts


def restricted(u, v, admissible):
    """Definition 5.2 requires all three vectors."""
    return u in admissible and v in admissible and plus(u, v) in admissible


def verify_starts(admissible):
    starts = starting_vertices()
    for letters, u, v in starts:
        assert restricted(u, v, admissible), (letters, u, v)
    return starts


def correction_pairs(letters):
    """T(c) in Section 6. Both corrections must use the same four offsets."""
    choices = [[L(prefix) for prefix in prefixes(tau[x])] for x in letters]
    return {differences(*values) for values in product(*choices)}


def child_choices(letters):
    """Definition 4.7. Choose a child and its preceding prefix at each cut."""
    choices = []
    for letter in letters:
        image = phi[letter]
        choices.append([(child, psi(image[:i])) for i, child in enumerate(image)])
    for selection in product(*choices):
        children, preceding = zip(*selection)
        first, second = differences(*preceding)
        yield children, first, second


def build_tables():
    targets = {}
    transitions = {}
    for letters in product(A, repeat=4):
        targets[letters] = correction_pairs(letters)
        transitions[letters] = list(child_choices(letters))
    assert len(targets) == len(transitions) == 256
    return targets, transitions


def verify_graph(U=None):
    if U is None:
        U = verify_vectors()
    starts = verify_starts(U)
    targets, transitions = build_tables()
    print("|S| =", len(starts), "|A|^4 =", len(targets))

    # Cache both matrix products once for each admissible vector.
    expanded = {z: apply(M, z) for z in U}
    negative_gamma = {z: tuple(-x for x in apply(GAMMA, z)) for z in U}

    queue = deque(starts)
    seen = set(starts)
    hits = []
    while queue:
        letters, u, v = queue.popleft()
        # Equation (8). Test every vertex, including the starting vertices.
        if (negative_gamma[u], negative_gamma[v]) in targets[letters]:
            hits.append((letters, u, v))

        # Equation (11). Only enqueue new vertices of the induced graph.
        for children, correction_u, correction_v in transitions[letters]:
            next_u = plus(expanded[u], correction_u)
            next_v = plus(expanded[v], correction_v)
            if not restricted(next_u, next_v, U):
                continue
            child = (children, next_u, next_v)
            if child not in seen:
                seen.add(child)
                queue.append(child)

    print("|R| =", len(seen))
    print("Vertices in R satisfying Equation (8):", len(hits))
    assert not hits, f"Equation (8) holds at {hits[0]}"
    assert len(seen) == 96303, len(seen)


if __name__ == "__main__":
    verify_graph()
