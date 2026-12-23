# Asymmetric colour classes on two 19-point links

José Bernabeu Navarrete · 23 December 2026 · Partial result for Erdős 835

We extend the [13,634-block assignment](LOCAL_PARITIES.md) without
requiring cyclic symmetry. The new [explicit colouring](asymmetric19.json)
has **16,754 blocks** and **1,480 complete faces**. It contains 11
complete Steiner triple systems on each of the two links on which
[the cyclic test failed](OVERLAPS20.md#3-restoring-the-seven-prescribed-layers).
There is a sharp conditional bound for these 11 colours.

## Statement

Keep the central face, all 15 starter rows and the seven prescribed
layers. Use zero-based indices for the points $p_i=17+i$ of
$P=\{17,\ldots,31\}$, and write $R=\mathbb Z/17$ for both the
residues and colours. Consider either deleted pair
$e=(5,7)$ or $(2,8)$. Through $P\setminus\{p_i:i\in e\}$, a
complete colour class on the remaining 19 points is an $S(2,3,19)$
with 57 triples. Seventeen are given by the central block and
two starters. The other 40 are triples of $R$.

There are 40 translation orbits of triples of $R$. Define the
**defect** of a complete colour on this link to be the number of
these orbits missed by its 40 triples. A defect of one means that
one orbit is missing, one occurs twice and the rest occur once.
No colour of defect zero is possible, since translating it would
give a cyclic layer respecting all prescribed neighbours.

**Theorem.** On either link, if at least seven complete colours
have defect one, at most **11** colours can be complete. This
maximum is attained on both links simultaneously. Consequently,
in a full extension, on each of these links **at least 11 of the
17 colours have defect at least two**. The total defect on each
link is at least $6+11\cdot2=28$.

This gives no bound of 11 colours when there are fewer than seven
of defect one. Whether arbitrary asymmetric classes can fill the
two links remains unresolved here.

## Proof by finite enumeration

Normalise a colour $c$ by subtracting $c$ from its residues.
Its 40 triples must cover exactly the 120 pairs of $R$ outside the
two specified matchings, once each. No triple can occur in a fixed
colour-zero list whose deleted pair meets $e$. These conditions
are sufficient within the link and against the fixed layers.
Between colours in this link use disjointness of **actual** triples
after translation back. At the second stage of the calculation
there are no orbit constraints on any additional colour.

**One missing orbit.** Give each pair its shorter cyclic distance.
There are 17 pairs of each distance, of which the two matchings
use two. A complete colour thus contributes 15 instances of every
distance. Taking one representative of every triple orbit gives
the same numbers, since each pair lies in 15 triples and each
orbit has 17 members. The repeated and missing orbits must therefore
have identical multisets of three distances.

Check all ordered pairs of different orbits with equal distance
multisets. There are 32 possibilities per link. In the exact cover
of 120 pair columns and 40 orbit columns, drop triples in the
missing orbit. Give each triple in the repeated orbit a second
copy using the vacated orbit column. Every solution occurs twice,
by interchanging the two labels, because the two chosen triples
cannot be equal. The zero-defect instances are checked separately.

The resulting normalised catalogues have two lists for $(5,7)$
and three for $(2,8)$. Translate each list by each possible colour.
Join choices if the colours differ and their triples are disjoint.
The largest clique has size eight in both graphs. Enumerate every
seven-clique, identifying choices under simultaneous translation of
residues and colours. This leaves 24 and 36 cases. Any packing with
at least seven defect-one colours contains one of these seeds up to
translation.

**Unrestricted additional colours.** For each seed and each of the
ten remaining colours exclude triples occupied by the seed, then
enumerate all exact covers of the 120 required pairs. Branch on a
pair with fewest surviving triangles. On choosing one, remove all
triangles meeting any of its three pair columns. Forty disjoint
choices cover all 120 columns. Every completion follows one of the
branches at each step. The 600 catalogues have 41,213 entries in
total. We check each answer directly against the pair equations,
prescribed neighbours and seed.

Finally select at most one entry per remaining colour, requiring
pairwise disjointness of their actual triple sets. The search branches
over choices in a smallest catalogue and also on omitting that colour.
A branch stops when the number selected plus the number of remaining
colours cannot improve the best result. The table counts seeds by
the maximum **total** number of complete colours, including the seven.

| Deleted pair | Maximum 10 | Maximum 11 | Maximum 12 or more |
|---|---:|---:|---:|
| $(5,7)$ | 15 | 9 | 0 |
| $(2,8)$ | 23 | 13 | 0 |

## Direct certificate and reproduction

The two deleted pairs are disjoint from one another and from
$(13,14)$. Thus their new layers do not conflict. We use 11 complete
colours on each of the first two links and all 17 on the third,
preserving complementation. This adds
$2(2\cdot11\cdot40+680)=3\,120$ blocks. The last link supplies
136 additional complete faces.

The [certificate](asymmetric19.json) lists zero-based lexicographic
triple indices. For the first two pairs the keys give the actual
colours and the lists already contain the translations. For $(13,14)$
the list is for colour zero and is translated by every colour.

Run with Python 3.10+ and assertions enabled.

    python -B verify_asymmetric_witness.py
    python -B verify_asymmetric19.py

The [direct check](verify_asymmetric_witness.py) only uses the Python
standard library and repository files. It checks all assigned blocks
and all their 15-faces as well as each new colour's Steiner equations.
The [exhaustive check](verify_asymmetric19.py) additionally uses
PowerShell 7.4+ with .NET 8+ to compile [Enumerate19.cs](Enumerate19.cs)
and [Residual19.cs](Residual19.cs) in a temporary directory.
Neither calculation uses a time or solution limit.

OpenAI GPT-6 (Codex) developed the argument, ran the searches and
wrote the note under José Bernabeu Navarrete's direction. These finite
computations have no independent review or Lean formalisation.
