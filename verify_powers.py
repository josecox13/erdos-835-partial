"""Arithmetic and small design tests for POWERS.md. Standard library only."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, isqrt


def bounds(p):
    assert p >= 3 and all(p % i for i in range(2, isqrt(p)+1))
    k = p-1
    n = comb(2*k, k)
    b = n//p
    assert b*p == n

    def dim(v, j):
        return comb(v, j) - (comb(v, j-1) if j else 0)

    def layer(r):
        return comb(p, r)*comb(p-2, k-r)

    weights = []
    second = 0
    for j in range(1, (p+1)//2):
        w = (p+1-2*j)*(layer(j)-layer(j-1))
        d = dim(p, j)
        a = dim(p-2, j-1)
        assert w == p*d*a
        weights.append(w)
        second += d*a*a
    assert sum(weights) == n
    # Expected squared Frobenius norm is at most (p-1)^2 * second.
    loss2 = p*(p-1)**4*second//2
    assert 2*loss2 == p*(p-1)**4*second
    return n, b, second, loss2, n-b-isqrt(loss2)


def small(p):
    # For p=3 use all three perfect matchings on four points.
    # For p=5 use the individual S(3,4,8) on the affine binary cube.
    k = p-1
    n, b, second, _, _ = bounds(p)
    points = tuple(range(2*k))
    blocks = list(combinations(points, k))
    assert n == len(blocks)
    index = {x: j for j, x in enumerate(blocks)}
    if p == 3:
        classes = [{pair, tuple(sorted(set(points)-set(pair)))} for pair in blocks[:3]]
        assert set.union(*classes) == set(blocks)
    else:
        assert p == 5
        classes = [{(a, b, c, d) for a, b, c, d in blocks if a ^ b ^ c ^ d == 0}]
    # Center each indicator and scale by p to use only integers.
    cols = [[p*int(x in design)-1 for x in blocks] for design in classes]
    for design, f in zip(classes, cols):
        assert len(design) == b
        for small_face in combinations(points, k-1):
            assert sum(y for x, y in zip(blocks, f) if set(small_face) <= set(x)) == 0
        for large_face in combinations(points, k+1):
            assert sum(f[index[x]] for x in combinations(large_face, k)) == 0

    # For each of two choices of the moving set, average over the full group.
    for moving in (points[:p], points[-p:]):
        for r in range(1, p):
            ids = [i for i, x in enumerate(blocks) if len(set(moving).intersection(x)) == r]
            assert all(sum(f[i] for i in ids) == 0 for f in cols)
            assert all(sum(f[i]**2 for i in ids) == (p-1)*len(ids) for f in cols)
        square = 0
        for perm in permutations(moving):
            g = dict(zip(moving, perm))
            images = [index[tuple(sorted(g.get(i, i) for i in x))] for x in blocks]
            square += sum(sum(u[i]*v[j] for i, j in enumerate(images))**2
                          for u in cols for v in cols)
        # One column has 1/p of the energy of a full colouring.
        actual = Fraction(square, factorial(p)*p**4)
        limit = (p-1)**2 * second * Fraction(len(classes), p)**2
        assert actual <= limit
        print("Moving points", moving, "mean square", actual, "bound", limit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small(3)
    small(5)
    n, b, second, loss2, count = bounds(17)
    assert (n, b, second) == (601080390, 35357670, 58255668900)
    assert (loss2, count) == (32451669894758400, 385579250)
    assert 100*loss2 < 46*(n-b-300000000)**2
    print("17 colours, at least", count, "failures out of", n)
    print("Fraction possibly below 300 million", float(Fraction(loss2, (n-b-300000000)**2)))
