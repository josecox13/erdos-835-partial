"""An exact existence check for rational weights. Python 3.10+ and NumPy."""
import os
for library in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[library] = "1"

from collections import defaultdict
from itertools import combinations
import numpy as np

from verify_local_parities import V, P, R, PAIRS, STARTERS
from verify_overlaps20 import TRIPLES, FIXED, ORBITS, check_layer, rep, banned

QUADS = list(combinations(R, 4))
ORBIT4 = sorted({rep(t) for t in QUADS})
CASES = ((2, 5, 7), (7, 2, 8), (4, 13, 14))
OPTIONS = (
    (0, 29, 57, 68, 82, 87, 109, 114, 138, 155, 167, 174, 184, 197, 236, 243, 256, 262,
     279, 291, 341, 374, 381, 390, 414, 416, 426, 457, 468, 472, 486, 501, 521, 564, 606,
     630, 644, 648, 671, 674),
    (10, 17, 41, 47, 66, 76, 106, 117, 123, 134, 162, 185, 194, 204, 229, 248, 275, 288,
     312, 342, 368, 382, 388, 414, 421, 426, 435, 460, 480, 500, 510, 513, 537, 547, 567,
     579, 614, 634, 651, 675),
)
D = 10**10
TOL = 10**6  # units of 1/D


def core(indices):
    return P - {17+j for j in indices}


def coefficients(case, extra):
    """Build the full equality matrix. The final row of each point orbit
    is redundant given the sums on the variable orbits."""
    i, p, q = case
    used = FIXED[tuple(sorted((i, p)))] | FIXED[tuple(sorted((i, q)))]
    if extra:
        check_layer((p, q), extra, FIXED)
        assert not used.intersection(extra)
        used = used.union(extra)
    constraints = [t for j, t in enumerate(TRIPLES) if j not in used]
    blocks = [t for t in QUADS if all(u in constraints for u in combinations(t, 3))]
    if not extra:
        edges = [e for e in PAIRS if e not in STARTERS[p]+STARTERS[q]]
        omit = banned((p, q), FIXED)
        blocks.extend(t for j, t in enumerate(TRIPLES) if j not in omit
                      and all(u in edges for u in combinations(t, 2)))
        constraints.extend(edges)
    n = len(constraints)
    ix = {t: j for j, t in enumerate(constraints)}
    orbits = ORBIT4 if extra else ORBIT4 + ORBITS
    A = np.zeros((n+len(orbits), len(blocks)), dtype=np.int64)
    for j, t in enumerate(blocks):
        for u in combinations(t, len(t)-1):
            A[ix[u], j] = 1
        if len(t) == 3:
            A[ix[t], j] = 1
        A[n+orbits.index(rep(t)), j] = 1

    # Check every relation that permits a row to be dropped, including
    # its right-hand side. Every equation has RHS one.
    remove = []
    for orbit in {rep(t) for t in constraints}:
        group = [k for k, t in enumerate(constraints) if rep(t) == orbit]
        remove.append(group[0])
        total = A[group].sum(axis=0)
        mult = []
        for v in A[n:]:
            entries = total[v == 1]
            assert len(entries) and min(entries) == max(entries)
            mult.append(int(entries[0]))
        assert sum(mult) == len(group)
        assert np.array_equal(np.array(mult, dtype=np.int64) @ A[n:], total)
    return blocks, np.delete(A, remove, axis=0)


def weights(case, extra=()):
    blocks, A = coefficients(case, extra)
    n, m = A.shape
    assert (n, m) in ((852, 1735), (660, 1024), (660, 1023))

    # Floating point only proposes a vector and a right inverse.
    C = np.linalg.solve(A @ A.T, A).T
    x = C.sum(axis=1)
    if extra:
        idx = {t: j for j, t in enumerate(blocks)}
        groups = [[idx[t] for t in combinations(u, 4) if t in idx]
                  for u in combinations(R, 5)]
        groups = [g for g in groups if len(g) >= 3]
        index = np.array([g+[m]*(5-len(g)) for g in groups])
        for _ in range(120):
            z = x.clip(.02, .275)
            for k in np.nonzero(np.append(z, 0)[index].sum(axis=1) > .975)[0]:
                g = groups[k]
                z[g] -= max(0, (z[g].sum()-.975)/len(g))
            x = z+C @ (1-A @ z)

    assert np.isfinite(C).all() and np.isfinite(x).all()
    assert np.max(np.abs(C)) < 1 and np.max(np.abs(x)) < 1
    Z = np.rint(D*C).astype(np.int64)
    v = np.rint(D*x).astype(np.int64)
    # The next checks use integers. Bound all int64 matrix entries and
    # row sums before taking products. The final comparison uses Python ints.
    assert max(n, m)**2 * (2*D) < 2**63
    assert np.abs(Z).max() <= D and np.abs(v).max() <= D
    error = np.empty((n, n), dtype=np.int64)
    for j, row in enumerate(A):
        error[j] = Z[row == 1].sum(axis=0)
        error[j, j] -= D
    rho = int(np.abs(error).sum(axis=1).max())
    norm = int(np.abs(Z).sum(axis=1).max())
    residual = int(np.abs(D-A @ v).max())
    assert rho < D and norm * residual < TOL * (D-rho)
    assert min(v) > TOL and max(v)+TOL < D
    print(case, n, m, "inverse error, norm, residual (scaled)", rho, norm, residual)
    return {core(case if len(t) == 4 else case[1:]) | set(t): int(w)
            for t, w in zip(blocks, v)}


def verify_combined(parts, extra):
    # All checks are for colour zero. Translation supplies the others.
    assigned = {}
    def add(block, val):
        for x in (block, V-block):
            assert len(x) == 16 and x not in assigned
            assigned[x] = val

    add(P | {0}, D)
    for p, pairs in enumerate(STARTERS):
        for edge in pairs:
            add(core((p,)) | set(edge), D)
    for e, ids in list(FIXED.items())+[((13, 14), extra)]:
        check_layer(e, ids, {k: v for k, v in FIXED.items() if k != e})
        for i in ids:
            add(core(e) | set(TRIPLES[i]), D)
    for part in parts:
        for x, val in part.items():
            add(x, val)
    # Face rows through a 12-point core follow exactly from A and the
    # fixed triples. All other inequalities are tested with a margin.
    cores = [core(case) for case in CASES]
    upper = defaultdict(int)
    for x, val in assigned.items():
        for point in x:
            upper[x-{point}] += val if val == D else val+TOL
    for f, u in upper.items():
        if not any(k <= f for k in cores):
            assert u <= D
    for k in cores:
        assert all(k | set(t) in upper for t in combinations(V-k, 3))
    print("Joint face capacities checked for", len(assigned), "positive blocks of colour zero")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    first = [weights(case) for case in CASES[:2]]
    for option in OPTIONS:
        verify_combined(first+[weights(CASES[2], option)], option)
