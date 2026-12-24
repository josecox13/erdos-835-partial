"""Verify the six-colour extension bound. See SIX_COLOURS.md."""
from collections import Counter
from itertools import combinations
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from verify_asymmetric19 import (EDGES, FIXED, PAIRS, R, STARTERS, TR, TRIPLES, banned,
                                 check, instance, packings, templates, write)


def engine(work, name, args=""):
    shutil.copyfile(Path(__file__).with_name(name+".cs"), work/(name+".cs"))
    command = ("$ErrorActionPreference='Stop'\n"
               f"Add-Type -Path (Resolve-Path ./{name}.cs) -CompilerOptions '/optimize'\n"
               f"[{name}]::Run({args})")
    subprocess.run(["pwsh", "-NoProfile", "-NonInteractive", "-Command", command],
                   cwd=work, check=True)


def prepare(work, lists):
    jobs = []
    for e in EDGES:
        allowed = instance(e, FIXED)
        packs = sorted(packings(lists[e], 6))
        assert len(packs) == 42*len(lists[e])
        for j, pack in enumerate(packs):
            seed = {c: sorted(TR[i][c] for i in lists[e][l]) for l, c in pack}
            used = set().union(*seed.values())
            assert len(used) == 240
            files = {}
            for c in sorted(set(R)-set(seed)):
                file = work/f"p{e[0]}_{j:03d}_{c:02d}.residual"
                write(file, ([TR[i][c]]+r[:3] for i, r in allowed.items()
                             if TR[i][c] not in used))
                files[c] = file
            jobs.append((e,seed, files))
    return jobs


def verify_answers(jobs):
    count = Counter()
    table = {}
    for e in EDGES:
        p, q = e
        pairs = [x for x in PAIRS if x not in STARTERS[p]+STARTERS[q]]
        invalid = banned(e, FIXED)
        assert len(pairs) == 120
        column = {x: j for j, x in enumerate(pairs)}
        for c in R:
            tab = np.full((680, 3), 255, dtype=np.uint8)
            for i, t in enumerate(TRIPLES):
                if i not in invalid:
                    tab[TR[i][c]] = [column.get(x, 255) for x in combinations(t, 2)]
            table[e, c] = tab
    for e, seed, files in jobs:
        used = set().union(*seed.values())
        assert len(used) == 240
        for c, f in files.items():
            raw = Path(str(f)+".bin")
            assert raw.stat().st_size % 80 == 0
            ids = np.fromfile(raw, dtype="<u2").reshape(-1,40)
            tab = table[e, c].copy()
            tab[list(used)] = 255
            counts = tab[ids].reshape(-1,120)
            counts.sort(axis=1)
            assert np.all(counts == np.arange(120, dtype=np.uint8))
            count[e] += len(ids)
    print("Individually checked", count, flush=True)
    return count


def results(work, jobs):
    stats = {e: Counter() for e in EDGES}
    witness = {e: {} for e in EDGES}
    for e, seed, files in jobs:
        path = work/(next(iter(files.values())).name[:6]+".best")
        rows = dict(seed)
        for line in path.read_text(encoding="ascii").splitlines():
            c, *ids = map(int, line.split())
            assert c in files and c not in rows
            rows[c] = sorted(ids)
        for c, ids in rows.items():
            check(e, [TR[i][-c] for i in ids])
        assert len(set().union(*rows.values())) == 40*len(rows)
        stats[e][len(rows)] += 1
        if len(rows) > len(witness[e]):
            witness[e] = rows
    print("Maximum total by seed", stats, flush=True)
    return stats, witness


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.setdefault("DOTNET_PROCESSOR_COUNT", "8")
    with TemporaryDirectory() as name:
        work = Path(name).resolve()
        jobs = prepare(work, templates(work))
        engine(work, "SixCovers")
        assert verify_answers(jobs) == {(5, 7): 1495158, (2, 8): 2302163}
        engine(work, "SixJoin", "4")
        stats, witness = results(work, jobs)
        assert stats == {(5, 7): {11: 84}, (2, 8): {11: 125, 12: 1}}
