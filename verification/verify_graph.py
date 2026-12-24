"""Section 6: exhaustive reachability and terminal tests."""
from collections import deque
from itertools import product
from common import A, phi, tau, words, L, psi, plus, differences, transform
from verify_vectors import verify_vectors

def verify_graph(U=None):
    if U is None:
        U = verify_vectors()
    # For each letter quadruple store all pairs (b,b') and all child choices.
    targets, edges = {}, {}
    for c in product(A, repeat=4):
        prefixes = [[L(tau[x][:i]) for i in range(len(tau[x]))] for x in c]
        targets[c] = {differences(*t) for t in product(*prefixes)}
        children = [[(y,psi(phi[x][:i])) for i,y in enumerate(phi[x])] for x in c]
        edges[c] = []
        for choice in product(*children):
            letters, prefixes = zip(*choice)
            edges[c].append((letters,*differences(*prefixes)))

    M = {z:transform(z,[psi(phi[x]) for x in A]) for z in U}
    negative_gamma = {z:tuple(-v for v in transform(z,list(map(L,words)))) for z in U}
    starts = set()
    for x,y in (w for w in phi.values() if len(w)==2):
        for i in (1,2,3):
            starts.add((tuple(x*i+y*(4-i)),*differences(*([psi('')]*i+[psi(x)]*(4-i)))))
    assert len(starts)==9 and all(u in U and v in U and plus(u,v) in U for c,u,v in starts)

    print("Starting vertices:", len(starts), "Letter quadruples:",len(targets))
    queue, seen = deque(starts), set(starts)
    hits = []
    while queue:
        c,u,v = queue.popleft()
        if (negative_gamma[u], negative_gamma[v]) in targets[c]:
            hits.append((c,u,v))
        for letters,p,q in edges[c]:
            x,y = plus(M[u],p), plus(M[v],q)
            if x in U and y in U and plus(x,y) in U:
                child = (letters,x,y)
                if child not in seen:
                    seen.add(child)
                    queue.append(child)
    print('Reachable vertices:', len(seen), 'Terminal hits:', len(hits))
    assert not hits and len(seen)==96303


if __name__ == "__main__":
    verify_graph()
