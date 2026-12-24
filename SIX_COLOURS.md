# Six colours missing one orbit on two 19-point links

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Fix the [13,634 prescribed blocks](LOCAL_PARITIES.md) on 32 points.
We study the same two 19-point links as in [the seven-colour test](ASYMMETRIC19.md).
The weaker hypothesis of **six** colours missing one orbit changes
the maximum on exactly one of the links.

| Deleted indices | Maximum with at least seven | Maximum with at least six |
|---|---:|---:|
| $(5,7)$ | 11 | **11** |
| $(2,8)$ | 11 | **12** |

The maxima count complete colours on the specified link, allowing
additional colours to omit any number of orbits. Both new maxima are
attained together. In any full extension, **on each of these two
links at least 12 of the 17 colours must miss at least two orbits**.
This is a necessary condition on the specified initial data.
We do not decide existence for arbitrary asymmetric layers or for
Erdős 835.

## 1. Definitions and reduction

Let $P=\{17,\ldots,31\}$ and $R=\mathbb Z/17$, with colours also
indexed by $R$. For an index pair $e=(p,q)$, delete the fixed
13-set $P\setminus\{17+p,17+q\}$ from the blocks through it.
A complete colour is an $S(2,3,19)$, meaning that its 57 triples
cover each pair once. Seventeen triples are fixed in advance.
The remaining 40 are on $R$.

The **defect** of such a colour is the number of the 40 translation
orbits of triples on $R$ it misses. Normalise a colour $c$ by subtracting
$c$ from its residues. Its 40 triples must cover the 120 pairs remaining
after the two starter matchings are removed. A normalised triple must
avoid all prescribed colour-zero lists on pairs meeting $e$. Across
colours in this one link, it is the actual triples that must be disjoint.

The [previous exact cover argument](ASYMMETRIC19.md#proof-by-finite-enumeration)
gives zero normalised lists of defect zero and respectively two and
three lists of defect one. Briefly, for defect one the repeated and
missing orbits have identical multisets of cyclic pair distances.
Each distance occurs 15 times after the starters are removed, the
same as for one representative per orbit. The verifier regenerates
the catalogues from the pair and orbit constraints, including all
32 ordered possibilities for the two exceptional orbits on each link.

## 2. Exhausting the six-colour choices

Translate these lists by the colours. A seed is a selection of six
lists, all in different colours and disjoint as actual triples.
Simultaneous translation of residues and colours preserves the
prescribed blocks. Keep the least representative of each seed
under all 17 translations. Every packing satisfying the hypothesis
contains a translate of a seed.

For each of the eleven remaining colours, exclude the 240 triples
already used by the seed. Solve the exact cover of the 120 residual
pair columns with no orbit constraints. [SixCovers.cs](SixCovers.cs)
branches over the triangles on an uncovered pair. It removes all
rows meeting a selected pair column. Empty columns are impossible
and singleton columns are forced. Forty disjoint choices cover all
columns. The high two bits in each column mask mark covered columns,
and the program checks the fourteen-option limit. Each output list
is independently tested in Python for all pair counts, forbidden
triples and disjointness from the seed.

| Link | Seeds up to translation | Single-colour catalogues | Entries | Seeds reaching 11 only | Seeds reaching 12 |
|---|---:|---:|---:|---:|---:|
| $(5,7)$ | 84 | 924 | 1,495,158 | 84 | 0 |
| $(2,8)$ | 126 | 1,386 | 2,302,163 | 125 | 1 |

For each seed form a graph on the catalogue entries. Join entries
from different colours precisely when the two sets of 40 triples
are disjoint. A clique is exactly a possible set of additional full
colours. [SixJoin.cs](SixJoin.cs) stores for each vertex the neighbours
in earlier colour groups. It considers every decreasing adjacent pair
and recursively intersects the remaining earlier neighbours. A branch
can stop when its length plus all remaining candidates cannot improve
the best clique. This covers every clique of size at least two, as each
has a unique decreasing order. Single entries are also considered.
The verifier directly checks one maximum packing returned for every
seed. No branch or time budget enters the proof.

The table proves the two upper bounds. The single successful seed
on $(2,8)$ is unique up to translation among six-colour seeds that
can reach 12. This says nothing about uniqueness of its extensions.
A full extension can therefore have at most five defect-one colours
on either link. As defect zero is impossible, the total defect on
each is at least $5+2\cdot12=29$.

## 3. Simultaneous construction and checks

The [new certificate](six_witness.json) has 11 colours at $(5,7)$,
of which seven have defect one, and 12 at $(2,8)$, of which six
have defect one. In addition it has thirteen entire cyclic layers,
including $(13,14)$, beyond the original seven. A list in the file
gives zero-based indices of triples of $R$ in lexicographic order
for colour zero and is translated by every colour. For the two
asymmetric layers the dictionary keys are actual colours, and their
lists already contain the translations.

Prescribing complementary blocks in the same colour gives

$$
 13\,634+2\cdot40(11+12+13\cdot17)=33\,154
$$

blocks. The direct check finds $1\,344+13\cdot136=3\,112$ complete
15-faces. All original blocks are retained. The asymmetric lists
were selected for the present theorem, so agreement with the
[earlier example](asymmetric19.json) is only required on the
original 13,634 blocks. The two examples cannot simply be merged.

For discovery we used a greedy search over the cyclic catalogues
compatible with the two asymmetric lists. We make no optimality
claim for the size of this combined partial colouring.

Use Python 3.10+ with assertions enabled in the repository.

    python -B verify_six_witness.py
    python -B verify_six_colours.py

The [first script](verify_six_witness.py) requires only the standard
library and the repository files. It checks every assigned block,
its complement and all 15-faces, and verifies all claimed complete
colours in each new link. It also checks the separate triangle
example in [the symmetry note](CENTRES.md).

The [second script](verify_six_colours.py) regenerates the bound,
using NumPy, PowerShell 7.4+ and .NET 8+. Allow about 1 GB of free
temporary disk space. The single-colour entries are stored as 40
little-endian unsigned 16-bit integers per record. The search uses
a temporary directory and takes several minutes on a multicore
machine. The last call to SixJoin sets the number of workers only.

OpenAI GPT-6 (Codex) developed the arguments, ran the searches and
wrote the note under José Bernabeu Navarrete's direction. These
computations are separate from the [Lean proof](Steiner835.lean)
of the ternary obstruction. No independent review is claimed.
