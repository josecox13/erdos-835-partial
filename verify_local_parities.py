"""Local certificates for LOCAL_PARITIES.md. Python 3.10+ and standard library."""
from collections import defaultdict, Counter
from itertools import combinations
from random import Random


V = frozenset(range(32))
R = tuple(range(17))
P = V.difference(R)
PAIRS = list(combinations(R, 2))
EDGES = list(combinations(range(32), 2))
ALL = (1 << len(EDGES))-1
BIT = {(x, y): 1 << i for i, e in enumerate(EDGES) for x, y in (e, e[::-1])}
DEG = [sum(BIT[i, j] for j in V-{i}) for i in range(32)]
# 30 independent comparisons. The sum of the 32 degree parities is zero.
CONTROL = [(DEG[i] ^ DEG[31], (31-i) % 2) for i in range(30)]
STARTERS = (
    ((1, 2), (3, 11), (4, 7), (5, 12), (6, 10), (8, 13), (9, 15), (14, 16)),
    ((1, 3), (2, 12), (4, 16), (5, 8), (6, 14), (7, 13), (9, 10), (11, 15)),
    ((1, 4), (2, 10), (3, 15), (5, 7), (6, 16), (8, 14), (9, 13), (11, 12)),
    ((1, 5), (2, 7), (3, 13), (4, 15), (6, 9), (8, 16), (10, 11), (12, 14)),
    ((1, 6), (2, 16), (3, 14), (4, 11), (5, 9), (7, 15), (8, 10), (12, 13)),
    ((1, 7), (2, 3), (4, 13), (5, 15), (6, 8), (9, 12), (10, 14), (11, 16)),
    ((1, 8), (2, 13), (3, 4), (5, 10), (6, 15), (7, 9), (11, 14), (12, 16)),
    ((1, 9), (2, 15), (3, 10), (4, 6), (5, 16), (7, 12), (8, 11), (13, 14)),
    ((1, 10), (2, 8), (3, 16), (4, 9), (5, 6), (7, 14), (11, 13), (12, 15)),
    ((1, 11), (2, 4), (3, 9), (5, 14), (6, 7), (8, 12), (10, 15), (13, 16)),
    ((1, 12), (2, 6), (3, 8), (4, 14), (5, 13), (7, 10), (9, 11), (15, 16)),
    ((1, 13), (2, 9), (3, 6), (4, 8), (5, 11), (7, 16), (10, 12), (14, 15)),
    ((1, 14), (2, 5), (3, 12), (4, 10), (6, 11), (7, 8), (9, 16), (13, 15)),
    ((1, 15), (2, 14), (3, 5), (4, 12), (6, 13), (7, 11), (8, 9), (10, 16)),
    ((1, 16), (2, 11), (3, 7), (4, 5), (6, 12), (8, 15), (9, 14), (10, 13)),
)

LAYERS = (
    (0, 1, (4, 22, 29, 61, 82, 91, 94, 107, 150, 162, 183, 205, 219, 224, 227, 247, 251, 280, 305, 311,
            336, 351, 364, 372, 384, 399, 407, 441, 452, 468, 499, 515, 545, 556, 572, 589, 603, 615, 631, 657)),
    (2, 5, (3, 28, 31, 49, 78, 84, 103, 114, 131, 140, 178, 191, 203, 215, 248, 253, 265, 276, 283, 316,
            357, 362, 367, 385, 407, 415, 439, 458, 465, 480, 502, 511, 521, 541, 568, 588, 623, 642, 653, 665)),
    (3, 6, (14, 15, 48, 63, 65, 87, 92, 114, 128, 136, 155, 186, 202, 205, 245, 252, 264, 294, 313, 336,
            351, 358, 383, 386, 395, 406, 436, 444, 465, 488, 511, 546, 558, 564, 581, 595, 606, 612, 635, 655)),
    (4, 13, (1, 24, 53, 63, 69, 81, 88, 92, 130, 156, 163, 180, 203, 210, 227, 241, 251, 293, 295, 320,
            354, 360, 377, 387, 394, 417, 455, 482, 502, 511, 523, 530, 536, 540, 570, 622, 631, 654, 669, 673)),
    (7, 8, (5, 26, 29, 58, 67, 90, 109, 110, 128, 138, 156, 166, 178, 218, 226, 240, 270, 291, 296, 345,
            352, 371, 385, 400, 428, 439, 459, 471, 484, 503, 517, 527, 547, 567, 591, 596, 630, 643, 656, 657)),
    (2, 7, (9, 21, 38, 47, 56, 70, 83, 117, 125, 137, 168, 177, 205, 221, 237, 238, 267, 274, 307, 319,
            336, 343, 368, 421, 438, 446, 452, 462, 494, 505, 522, 525, 560, 577, 617, 619, 628, 632, 658, 669)),
    (4, 14, (8, 27, 37, 43, 62, 78, 91, 95, 126, 145, 149, 166, 191, 216, 234, 247, 250, 271, 296, 321,
            330, 348, 367, 428, 438, 452, 474, 499, 503, 516, 529, 539, 555, 578, 592, 598, 628, 663, 664, 679)),
)


def patch():
    """Verify every assigned block, including its complement, by incidence."""
    blocks = {}

    def add(x, c):
        for u in (x, V-x):
            assert len(u) == 16 and u not in blocks
            blocks[u] = c

    for a in R:
        add(P | {a}, a)
    assert sorted(e for row in STARTERS for e in row) == list(combinations(R[1:], 2))
    for j, row in enumerate(STARTERS):
        assert sorted(i for e in row for i in e) == list(R[1:])
        assert sorted(min(b-a, 17+a-b) for a, b in row) == list(range(1, 9))
        for a, b in row:
            for c in R:
                add((P-{17+j}) | {(a+c) % 17, (b+c) % 17}, c)
    triples = list(combinations(R, 3))
    assert len(LAYERS) == 7
    for p, q, ids in LAYERS:
        assert len(ids) == 40
        for t in ids:
            for c in R:
                add((P-{17+p, 17+q}) | {(x+c) % 17 for x in triples[t]}, c)
    assert len(blocks) == 13634
    faces = defaultdict(dict)
    for x, c in blocks.items():
        for i in x:
            f = x-{i}
            assert c not in faces[f]
            faces[f][c] = i
    full = {f for f, colors in faces.items() if len(colors) == 17}
    first = ([P] + [(P-{p}) | {i} for p in sorted(P) for i in R]
             + [frozenset(R)-{i, j} for i, j in PAIRS])
    more = [(P-{17+p, 17+q}) | {i, j} for p, q, ids in LAYERS for i, j in PAIRS]
    assert set(first+more) == full and len(full) == 1344
    for p, q, ids in LAYERS:
        core = P-{17+p, 17+q}
        assert sum(core <= x for x in blocks) == 969
        assert all(core | {i, j} in full for i, j in combinations(sorted(V-core), 2))
    print("Blocks, full faces", len(blocks), len(full))
    return [(V-f, tuple(faces[f][c] for c in R)) for f in first+more]


def equation(rest, x, y):
    """m mod 2 is the dot product with this mask plus the constant bit."""
    r = BIT[x, y]
    c = int(x > y)
    for z in rest-{x, y}:
        r ^= BIT[x, z] ^ BIT[y, z]
        c ^= (x > z) ^ (y > z)
    return r, c


def equations(faces, a, b):
    return [equation(rest, u[a], u[b]) for rest, u in faces]


def eliminate(rows):
    """Triangular affine system, pivot at the most significant set bit."""
    pivots = {}
    for r, c in rows:
        while r:
            k = r.bit_length()-1
            if k not in pivots:
                pivots[k] = r, c
                break
            u, v = pivots[k]
            r ^= u
            c ^= v
        else:
            assert not c
    return sorted(pivots.items())


def solve(pivots, x=0, homogeneous=False):
    for k, (r, c) in pivots:
        if ((x & r).bit_count() & 1) ^ (0 if homogeneous else c):
            x ^= 1 << k
    return x


def first_star(faces):
    # In the first 256 faces check that the block and four-cycle
    # equations span the entire space of parity restrictions.
    total = cycles = 0
    for a, b in PAIRS:
        rules = [1 + sum(1 << (1+17*j+c) for j in range(15)) for c in (a, b)]
        for j in range(15):
            ids = {17+j: 0}
            ids.update({i: 1+17*j+i for i in R})
            todo = set(ids)
            while todo:
                u = start = min(todo)
                cycle = []
                while u in todo:
                    todo.remove(u)
                    cycle.append(ids[u])
                    u = faces[ids[u]][1][a if len(cycle) % 2 else b]
                assert u == start and len(cycle) % 2 == 0
                if len(cycle) == 4:
                    rules.append(sum(1 << i for i in cycle))
                    cycles += 1
        assert len(eliminate([(r, 0) for r in rules])) == len(rules)
        dim = len(eliminate(CONTROL + equations(faces[:256], a, b)))-30
        assert dim == 256-len(rules)
        total += dim
    assert (cycles, total) == (527, 34017)
    print("Four-cycles, free parity bits in first star", cycles, total)


def colour_solution(faces, pattern):
    """Solve each pair first, then correct the sums at all colours."""
    target = sum(ALL << (496*a) for a in R[:-1] if a % 2)
    result = {}
    generators = []
    basis = {}
    ranks = {}
    for a, b in PAIRS:
        rows = equations(faces[:392], a, b)
        desired = int((a, b) in pattern)
        pivots = eliminate(CONTROL + [(r, c ^ desired) for r, c in rows])
        k = min(b-a, 17+a-b)
        rank = len(pivots)-30
        assert ranks.setdefault(k, rank) == rank
        free = set(range(496))-{j for j, _ in pivots}

        def at_ends(w):
            return (w << (496*a)) ^ ((w << (496*b)) if b < 16 else 0)

        result[a, b] = solve(pivots)
        target ^= at_ends(result[a, b])
        for i in sorted(free):
            g = solve(pivots, 1 << i, True)
            v = at_ends(g)
            tag = 0
            while v:
                h = v.bit_length()
                if h not in basis:
                    tag |= 1 << len(generators)
                    generators.append((a, b, g))
                    basis[h] = v, tag
                    break
                x, t = basis[h]
                v ^= x
                tag ^= t
    assert list(ranks.values()) == [354, 347, 346, 347, 353, 345, 347, 347]
    assert len(basis) == 16*466
    choice = 0
    while target:
        v, tag = basis[target.bit_length()]
        target ^= v
        choice ^= tag
    for i, (a, b, g) in enumerate(generators):
        if (choice >> i) & 1:
            result[a, b] ^= g
    for a in R:
        total = 0
        for b in R:
            if b != a:
                total ^= result[a, b] if a < b else ALL ^ result[b, a]
        assert total == 0
    print("Pair ranks", ranks, "colour correction rank", len(basis))
    return result


def direct_check(faces, sign_masks, pattern):
    # Recompute signs from the skew matrices, without using equation().
    counts = [0]*len(faces)
    for (a, b), mask in sign_masks.items():
        s = [[0]*32 for i in V]
        for x, y in EDGES:
            s[x][y] = -1 if mask & BIT[x, y] else 1
            s[y][x] = -s[x][y]
        assert len({r.count(-1) % 2 for r in s}) == 1
        for j, (rest, u) in enumerate(faces):
            x, y = u[a], u[b]
            m = sum(s[x][y]*s[x][z]*s[y][z] < 0 for z in rest-{x, y})
            if j < 392:
                assert m % 2 == int((a, b) in pattern)
            counts[j] += m % 2
    print("Odd pairs, first 392", Counter(counts[:392]),
          "last 952 range", min(counts[392:]), max(counts[392:]))
    assert all(3 <= c <= 133 for c in counts)


def lift_counts(sign_masks):
    """Check the integer lift on the sorted point triples."""
    max_f = 0
    pair_columns = {(a, b): [] for a, b in PAIRS}
    for x, y, z in combinations(range(32), 3):
        triangle = BIT[x, y] | BIT[x, z] | BIT[y, z]
        u = [[0]*17 for _ in R]
        for (a, b), s in sign_masks.items():
            u[a][b] = (-1)**((s & triangle).bit_count())
            u[b][a] = -u[a][b]
        for a in range(16):
            val = -sum(u[a][:16])
            assert (val-u[a][16]) % 4 == 0
            u[a][16], u[16][a] = val, -val
        assert all(sum(row) == 0 for row in u)
        for a, b in PAIRS:
            pair_columns[a, b].append(u[a][b])
    triples = list(combinations(range(32), 3))
    for values in pair_columns.values():
        col = dict(zip(triples, values))
        for x, y in combinations(range(31), 2):
            val = -sum(col[x, y, z] if y < z else
                       col[z, x, y] if z < x else -col[x, z, y]
                       for z in range(31) if z != x and z != y)
            assert (val-col[x, y, 31]) % 4 == 0
            col[x, y, 31] = val
        for x in range(31):
            assert sum(col[z, x, 31] if z < x else -col[x, z, 31]
                       for z in range(31) if z != x) == 0
        lo, hi = min(col.values()), max(col.values())
        max_f = max(max_f, abs(lo), abs(hi))
    assert max_f <= 435
    print("Maximum absolute lifted imbalance", max_f)


def residual_rows(faces, b):
    # Normalize the first 392 parities to zero. A global sign reversal
    # toggles all parities at once and preserves the row comparisons.
    pivots = eliminate(CONTROL + equations(faces[:392], 0, b))
    rows = []
    for r, c in equations(faces[392:], 0, b):
        for k, (v, t) in reversed(pivots):
            if (r >> k) & 1:
                r ^= v
                c ^= t
        rows.append((r, c))
    return rows


def systematic(rows, order):
    """Choose row indices determining all 952 bits. Return the affine
    output at zero on those indices, and one column per index."""
    pivots = {}
    indices = []
    for i in order:
        r = rows[i][0]
        u = 1 << len(indices)
        while r:
            k = r.bit_length()
            if k not in pivots:
                pivots[k] = r, u
                indices.append(i)
                break
            v, t = pivots[k]
            r ^= v
            u ^= t
    offset = 0
    columns = [0]*len(indices)
    constants = sum(rows[i][1] << j for j, i in enumerate(indices))
    for i, (r, c) in enumerate(rows):
        u = 0
        while r:
            # Fails here if a row is outside the chosen span.
            v, t = pivots[r.bit_length()]
            r ^= v
            u ^= t
        offset |= ((c+(u & constants).bit_count()) % 2) << i
        while u:
            bit = u & -u
            columns[bit.bit_length()-1] |= 1 << i
            u ^= bit
    restriction = sum(1 << i for i in indices)
    assert offset & restriction == 0
    assert all(v & restriction == 1 << i for v, i in zip(columns, indices))
    return indices, offset, columns


def small_weight(offset, columns):
    """Minimum output weight for at most four chosen input bits."""
    low = offset.bit_count()
    for i, u in enumerate(columns):
        a = offset ^ u
        low = min(low, a.bit_count())
        for j in range(i):
            b = a ^ columns[j]
            low = min(low, b.bit_count())
            for k in range(j):
                c = b ^ columns[k]
                low = min(low, c.bit_count())
                for l in range(k):
                    w = (c ^ columns[l]).bit_count()
                    if w < low:
                        low = w
    return low


def check_distances(faces):
    # The patch is invariant under translation of R with the colours,
    # reducing the 136 unordered pairs to the eight separations.
    for b in range(1, 9):
        rows = residual_rows(faces, b)
        order = list(range(952))
        Random(835).shuffle(order)
        low, high = 952, 952
        for _ in range(14):
            indices, offset, columns = systematic(rows, order)
            assert len(indices) == (61, 65, 63, 62, 60, 65, 64, 59)[b-1]
            order = [i for i in order if i not in indices]
            low = min(low, small_weight(offset, columns))
            # For the complementary output, the chosen bits are complemented too.
            offset ^= (1 << 952)-1
            for col in columns:
                offset ^= col
            high = min(high, small_weight(offset, columns))
        assert low >= 70 and high >= 70
        print("Separation, rank, restricted minima", b, len(indices), low, high)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    faces = patch()
    first_star(faces)
    triangle = {(0, 1), (0, 2), (1, 2)}
    masks = colour_solution(faces, triangle)
    direct_check(faces, masks, triangle)
    lift_counts(masks)
    check_distances(faces)
