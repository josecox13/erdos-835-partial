"""Asymmetric 19-point links. Python 3.10+ and PowerShell 7.4+ with .NET 8."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from verify_overlaps20 import (R, TRIPLES, ORBITS, FIXED, STARTERS, PAIRS,
                               rep, banned, instance, bits)

EDGES = ((5, 7), (2, 8))
IX = {t: j for j, t in enumerate(TRIPLES)}
TR = [[IX[tuple(sorted((x+d) % 17 for x in t))] for d in R] for t in TRIPLES]
ORBIT = [ORBITS.index(rep(t)) for t in TRIPLES]


def check(e, ids):
    p, q = e
    assert len(set(ids)) == len(ids) == 40
    assert all(0 <= j < 680 for j in ids)
    assert not set(ids) & banned(e, FIXED)
    assert sorted(list(STARTERS[p]+STARTERS[q]) +
                  [x for i in ids for x in combinations(TRIPLES[i], 2)]) == PAIRS


def run(work, engine):
    source = engine+".cs"
    shutil.copyfile(Path(__file__).with_name(source), work/source)
    command = ("$ErrorActionPreference='Stop'\n"
               f"Add-Type -Path (Resolve-Path ./{source}) -CompilerOptions '/optimize'\n"
               f"[{engine}]::Run()")
    subprocess.run(["pwsh", "-NoProfile", "-NonInteractive", "-Command", command],
                   cwd=work, check=True, stdout=subprocess.DEVNULL)


def write(file, rows):
    file.write_text("".join(" ".join(map(str, row))+"\n" for row in rows),
                    encoding="ascii")


def read(file):
    for line in Path(str(file)+".solutions").read_text(encoding="ascii").splitlines():
        yield tuple(sorted(map(int, line.split())))


def spectrum(t):
    return sorted(min(b-a, 17+a-b) for a, b in combinations(t, 2))


def templates(work):
    jobs = {}
    for e in EDGES:
        rows = instance(e, FIXED)
        base = work/f"base{e[0]}.instance"
        write(base, ([i]+r for i, r in rows.items()))
        jobs[base] = (e, None, None)
        for k, h in ((k, h) for k, t in enumerate(ORBITS) for h, u in enumerate(ORBITS)
                     if k != h and spectrum(t) == spectrum(u)):
            file = work/f"pair{e[0]}_{k}_{h}.instance"
            out = []
            for i, r in rows.items():
                if r[-1] == 120+h:
                    continue
                out.append([i]+r)
                if r[-1] == 120+k:
                    out.append([i]+r[:3]+[120+h])
            write(file, out)
            jobs[file] = e, k, h
    assert len(jobs) == 66
    run(work, "Enumerate19")
    result = {e: [] for e in EDGES}
    for file, (e, k, h) in jobs.items():
        for ids, multiplicity in Counter(read(file)).items():
            assert k is not None and multiplicity == 2
            check(e, ids)
            occ = Counter(ORBIT[i] for i in ids)
            assert len(occ) == 39 and occ[k] == 2 and occ[h] == 0
            result[e].append(ids)
    for e in EDGES:
        result[e].sort()
        print(e, "one missing orbit", len(result[e]), flush=True)
    assert list(map(len, result.values())) == [2, 3]
    return result


def packings(lists, size):
    rows = [(d, j, sum(1 << TR[i][d] for i in l))
            for j, l in enumerate(lists) for d in R]
    adj = [sum(1 << j for j, (d, _, t) in enumerate(rows) if d != c and not s & t)
           for c, _, s in rows]

    def cliques(pool, need):
        if not need:
            yield ()
        elif pool.bit_count() >= need:
            for j in bits(pool):
                for sub in cliques(pool & adj[j] & ((1 << j)-1), need-1):
                    yield (j,)+sub

    # Simultaneous cyclic shifts preserve the prescribed neighbours.
    return {min(tuple(sorted((rows[i][1], (rows[i][0]+d) % 17) for i in c))
                for d in R) for c in cliques((1 << len(rows))-1, size)}


def largest(cats):
    # All choices meet only the distinct-colour and disjoint-triple tests.
    # A branch may also skip a colour, allowing partial extensions.
    best = {}

    def visit(remaining, chosen):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen.copy()
        while len(chosen) + len(remaining) > len(best):
            c = min(remaining, key=lambda x: len(remaining[x]))
            for option in remaining.pop(c):
                sub = {}
                for d, masks in remaining.items():
                    good = [m for m in masks if not m & option]
                    if good:
                        sub[d] = good
                if len(chosen) + 1 + len(sub) > len(best):
                    chosen[c] = option
                    visit(sub, chosen)
                    del chosen[c]

    visit(cats.copy(), {})
    return best


def classify(work, all_lists):
    jobs = {}
    seeds = {}
    for e, lists in all_lists.items():
        allowed = instance(e, FIXED)
        assert not packings(lists, 9)
        assert len(packings(lists, 8)) == len(lists)
        cases = sorted(packings(lists, 7))
        assert len(cases) == 12*len(lists)
        print(e, "seven-colour cases", len(cases), flush=True)
        for j, pack in enumerate(cases):
            seed = {c: [TR[i][c] for i in lists[l]] for l, c in pack}
            seeds[e, j] = seed
            used = set().union(*seed.values())
            assert len(used) == 280
            jobs[e, j] = {}
            for c in sorted(set(R)-set(seed)):
                file = work/f"extra{e[0]}_{j}_{c}.residual"
                write(file, ([TR[i][c]]+r[:3] for i, r in allowed.items()
                             if TR[i][c] not in used))
                jobs[e, j][c] = file, used
    run(work, "Residual19")
    count = 0
    stats = {e: Counter() for e in EDGES}
    witness = {e: {} for e in EDGES}
    for (e, j), jobs_for_case in jobs.items():
        cats = {}
        for c, (file, used) in jobs_for_case.items():
            cats[c] = []
            for ids in read(file):
                assert set(ids).isdisjoint(used)
                check(e, [TR[i][-c] for i in ids])
                cats[c].append(sum(1 << i for i in ids))
                count += 1
        assert len(cats) == 10
        result = largest(cats)
        stats[e][7+len(result)] += 1
        if 7+len(result) > len(witness[e]):
            witness[e] = seeds[e, j] | {c: list(bits(m)) for c, m in result.items()}
    print("Residual catalogues", 10*len(jobs), "checked decompositions", count)
    print(stats)
    assert count == 41213
    assert stats == {(5, 7): {10: 15, 11: 9}, (2, 8): {10: 23, 11: 13}}
    for e, rows in witness.items():
        assert len(rows) == 11
        assert len(set().union(*rows.values())) == 440
        for c, ids in rows.items():
            check(e, [TR[i][-c] for i in ids])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as name:
        work = Path(name).resolve()
        classify(work, templates(work))
