"""Exact maximum number of compatible cyclic layers, given all seven prescribed ones."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_centres import FIXED, bits, catalogue, edge

T = tuple(range(9)) + (13, 14)
F = (9, 10, 11, 12)


def choices(pairs, cat):
    return [(e, m) for e in pairs if e not in FIXED for m in cat[e]]


def conflict(x, y):
    e, m = x
    g, t = y
    return e == g or (not set(e).isdisjoint(g) and bool(m & t))


def cliques(nodes):
    # Every partial choice, including the empty one, in descending order.
    earlier = [sum(1 << j for j in range(i) if not conflict(v, nodes[j]))
               for i, v in enumerate(nodes)]

    def visit(pool, chosen):
        yield chosen
        for i in bits(pool):
            yield from visit(pool & earlier[i], chosen | (1 << i))

    return visit((1 << len(nodes))-1, 0)


class Star:
    def __init__(self, f, cat, internal, bases, incompatible):
        # Arcs into T precede pairs internal to F.
        self.f = f
        arms = choices((edge(i, f) for i in T), cat)
        self.n = len(arms)
        self.nodes = arms + choices((edge(i, f) for i in F if i != f), cat)
        self.mask = (1 << self.n)-1
        self.rows = sorted(((s.bit_count()+(s & self.mask).bit_count(), s)
                            for s in cliques(self.nodes)), reverse=True)

        # A star of weight w adds w to twice the edge count.
        # Compute its maximum for each internal choice, ignoring the other stars.
        left = (1 << len(bases))-1
        self.maxima = [0]*len(bases)
        forbidden = []
        for v in arms:
            bad = 0
            for j, u in enumerate(internal):
                if conflict(v, u):
                    bad |= incompatible[j]
            forbidden.append(bad)
        seen = set()
        for w, s in self.rows:
            a = s & self.mask
            if a in seen:
                continue
            seen.add(a)
            good = left
            for j in bits(a):
                good &= ~forbidden[j]
            for i in bits(good):
                self.maxima[i] = w
            left ^= good
            if not left:
                break
        assert not left

    def index(self, internal, cat):
        # Rows are sorted by decreasing weight, so initial segments are masks.
        self.full = (1 << len(self.rows))-1
        self.levels = [(1 << sum(w >= k for w, _ in self.rows))-1
                       for k in range(self.rows[0][0]+1)]
        data = [bytearray((len(self.rows)+7)//8) for _ in self.nodes]
        for j, (_, s) in enumerate(self.rows):
            for i in bits(s):
                data[i][j//8] |= 1 << (j % 8)
        self.support = [int.from_bytes(b, 'little') for b in data]
        self.initial = [self.compatible(v) for v in internal]
        self.agree = {}
        index = {x: j for j, x in enumerate(self.nodes)}
        for g in F:
            if g == self.f:
                continue
            e = edge(self.f, g)
            by_value = {m: self.support[index[e, m]] for m in cat[e]}
            # Stars have at most one entry on e, so these masks are disjoint.
            by_value[None] = self.full ^ sum(by_value.values())
            self.agree[g] = by_value

    @lru_cache(None)
    def compatible(self, v):
        # v lies on T or joins a different free point to T.
        disallowed = 0
        for i in range(self.n):
            if conflict(v, self.nodes[i]):
                disallowed |= self.support[i]
        return self.full ^ disallowed


def setup(cat):
    assert set(F) == set(range(15)) - set().union(*FIXED)
    internal = choices(combinations(T, 2), cat)
    bases = list(cliques(internal))
    assert len(internal) == 77 and len(bases) == 46212
    incompatible = [sum(1 << j for j, s in enumerate(bases) if s >> i & 1)
                    for i in range(len(internal))]
    stars = {f: Star(f, cat, internal, bases, incompatible) for f in F}
    top = [2*(len(FIXED)+s.bit_count())+sum(t.maxima[j] for t in stars.values())
           for j, s in enumerate(bases)]
    print("Maximum doubled local bound", max(top), flush=True)
    for f, t in stars.items():
        print(f, "star choices", len(t.rows), flush=True)
        t.index(internal, cat)
    return internal, bases, stars, top


def find(internal, bases, stars, top, target):
    def extend(dom, need):
        if not dom:
            return {} if need <= 0 else None
        if not all(dom.values()):
            return None
        upper = {f: stars[f].rows[(d & -d).bit_length()-1][0] for f, d in dom.items()}
        slack = sum(upper.values())-need
        if slack < 0:
            return None
        pool = {f: d & stars[f].levels[max(0, upper[f]-slack)] for f, d in dom.items()}
        # Branch on the rarest current maximum. All lower weights for
        # that vertex are postponed to a single recursive alternative.
        first = {f: d & stars[f].levels[upper[f]] for f, d in pool.items()}
        f = min(first, key=lambda g: first[g].bit_count())
        t = stars[f]
        rest = pool.pop(f) ^ first[f]
        for j in bits(first[f]):
            w, s = t.rows[j]
            opts = [t.nodes[i] for i in bits(s)]
            others = {e[1] if e[0] == f else e[0]: m for e, m in opts}
            sub = {}
            for g, d in pool.items():
                a = d & stars[g].agree[f][others.get(g)]
                if a:
                    for arm in bits(s & t.mask):
                        a &= stars[g].compatible(t.nodes[arm])
                if not a:
                    break
                sub[g] = a
            else:
                found = extend(sub, need-w)
                if found is not None:
                    return found | dict(opts)
        if slack and rest:
            pool[f] = rest
            return extend(pool, need)
        return None

    cases = sorted((j for j, u in enumerate(top) if u >= 2*target), key=lambda j: -top[j])
    print("Target and surviving internal choices", target, len(cases), flush=True)
    for z, j in enumerate(cases):
        if z in (1, 10, 100, 1000) or (z and z % 5000 == 0):
            print("Checked", z, flush=True)
        dom = {}
        for f, t in stars.items():
            d = t.levels[max(0, t.maxima[j] - (top[j]-2*target))]
            for i in bits(bases[j]):
                d &= t.initial[i]
            dom[f] = d
        sol = extend(dom, 2*(target-len(FIXED)-bases[j].bit_count()))
        if sol is not None:
            sol.update(internal[i] for i in bits(bases[j]))
            assert len(sol)+len(FIXED) >= target
            assert not any(conflict(a, b) for a, b in combinations(sol.items(), 2))
            return sol
    return None


def verify(cat):
    assert set(cat) == set(combinations(range(15), 2))-FIXED.keys()
    assert sum(map(len, cat.values())) == 4178
    data = setup(cat)
    assert max(data[-1]) == 53 and sum(x >= 48 for x in data[-1]) == 32500
    assert find(*data, 24) is None
    sol = find(*data, 23)
    assert sol is not None and len(sol)+len(FIXED) == 23
    print("Maximum number of cyclic layers including the seven fixed ones", 23)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as name:
        verify(catalogue(Path(name).resolve()))
