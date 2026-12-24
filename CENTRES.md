# Symmetries fixing the central set of a Steiner link

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

In any full extension of the [13,634 prescribed blocks](LOCAL_PARITIES.md),
almost every link at the given face has trivial stabiliser of the
central set, even allowing a permutation of the colours. This
strengthens the [earlier translation bound](OVERLAPS20.md) from 94
to **eight** links on 20 points.

| Points per link | Links considered | At most this many with nontrivial stabiliser of the central set |
|---|---:|---:|
| 19 | 105 | 23 |
| 20 | 455 | 8 |
| 21 | 1,365 | 1 |
| 22 through 32 | All at this face | 0 |

Thus at least 82, 447 and 1,364 links in the first three rows,
respectively, have trivial stabiliser of the central set.
These are conditional bounds for this particular partial colouring.
Symmetries moving the central set are outside the claim. The bounds
are sharp for the necessary test on 19-point layers. Attaining the
20- and 21-point bounds with actual higher Steiner systems remains open.

## 1. Why the only possible symmetry is translation

Write $P=\{p_0,\ldots,p_{14}\}$ with $p_i=17+i$, and use
$R=\mathbb Z/17$ for both the other points and the colours.
For $I\subseteq\{0,\ldots,14\}$ put $C=\{p_i:i\in I\}$.
The link consists of the blocks through $P\setminus C$ with
$P\setminus C$ deleted, on the point set $R\cup C$.
Its central set is $C$. Its blocks have size $1+|I|$.
A symmetry here is a point permutation preserving $C$ as a set
and carrying the colouring to itself up to a common relabelling of
the colours. In particular we allow permutations within $C$.

The blocks $C\cup\{x\}$ have colour $x$. Therefore a point symmetry
acting by $g$ on $R$ must act by that same $g$ on colours. For each
$i\in I$, write $L_i(x,y)$ for the colour of
$(C\setminus\{p_i\})\cup\{x,y\}$ when $x,y$ are distinct residues,
and set $L_i(x,x)=x$. These tables are fixed by the 15 starter
matchings. If $p_i$ maps to $p_j$, then

$$
             g(L_i(x,y))=L_j(g(x),g(y)).
$$

All tables respect translation, so to classify their isomorphisms
we may subtract $g(0)$ from every output of $g$. This normalises the
table equation, even when translation is not a symmetry of the
whole link. In every source table, starting from 0 and 1 and
adjoining table values produces all 17 residues. For every ordered
pair of tables try each of the 16 nonzero images of 1, propagate
these forced images and check bijectivity and the full equation.

There are the 15 identity maps and just two other normalised maps.

| Source | Target | Normalised map |
|---|---|---|
| 12 | 14 | $x\mapsto14x$ |
| 14 | 12 | $x\mapsto11x$ |

Neither of the exceptional maps works for a second source table.
Thus for $|I|\ge2$ all points of $C$ are fixed individually
and $g$ is a translation. A nonzero translation generates all
17 translations since 17 is prime.

## 2. A graph encoding the 19-point test

On 15 indices put an edge $ij$ when the link with $I=\{i,j\}$
is cyclic under simultaneous translation of residues and colours.
The seven prescribed layers are edges. For the other 98 pairs,
[exact cover enumeration](OVERLAPS20.md#1-the-local-test)
gives 4,178 choices in total. Each choice lists 40 colour-zero
triples, one in each orbit, covering the residual 120 pairs exactly
once. It avoids the lists at all incident prescribed edges.
Distinct edges that meet must have disjoint lists. Disjoint edges
impose no condition on each other.

By Section 1 a nontrivial stabiliser at $I$ forces *all* its pairs
to be edges, since each corresponding smaller link is preserved.
We count edges, triangles and complete four-vertex subgraphs of this
graph. We retain all choices of lists, since edge presence alone
does not ensure compatibility.

### Triangles

At a given vertex $i$ enumerate every compatible star of incident
edges with their lists, allowing any subset of the incident edges.
For two selected edges $ij,ik$ we mark triangle $ijk$ if some
catalogue entry on $jk$ is disjoint from both lists. Prescribed edges
have singleton catalogues. The possible marked triangles form a
profile at $i$. We may drop any profile contained in another.
Every actual set of triangles through $i$ must be a subset of a
retained profile. Different marks may require incompatible closing
edges, so this test relaxes the full problem.

There are 138 individual triangles surviving. Enumerate sets of nine
in decreasing lexicographic order, discarding a prefix when the
triangles at any vertex no longer fit one retained profile there.
This leaves **533** sets. For each, take the union of its required
edges. Choose one list per unprescribed edge, branching on a smallest
remaining catalogue and removing incompatible choices. None of the
533 sets passes. Every larger family contains a nine-element family.

### Four or more vertices

The same compatibility search over the six pairs of each four-set
leaves exactly

$$
 (0,1,9,11),\quad (0,1,10,12),\quad (0,1,11,12),\quad (9,10,11,12).
$$

For every two of these four-sets, their combined requirements fail.
This proves the bound of one, and rules out any clique of size five
or more. The [triangle certificate](cyclic_triangles.json) gives
a single partial colouring with eight triangles and one complete
four-set. The file lists only the twelve cyclic layers to add to
the seven prescribed ones. It leaves the missing quadruples
and pentads unassigned.

## 3. Exact maximum number of edges

Let $T$ be the eleven indices incident with the seven prescribed
edges and let $F=\{9,10,11,12\}$ be the rest. We split each
choice of compatible lists into the edges inside $T$ and four
stars, one centred at each element of $F$. This counts an edge
inside $F$ twice. Give weight two to each edge inside $T$ or from
$F$ to $T$, and weight one to each copy of an edge inside $F$.
The total weight of a consistent choice is twice its number of edges.

The 77 optional lists on edges within $T$ yield 46,212 compatible
partial choices, counting the empty choice. At each $f\in F$
enumerate all compatible subsets of incident lists. In both
enumerations we use a fixed order and append only earlier entries
consistent with every entry selected so far. We may choose at most
one list per edge. The star counts before imposing the optional
choices inside $T$ are as follows.

| Centre | Stars |
|---|---:|
| 9 | 213,655 |
| 10 | 218,892 |
| 11 | 212,759 |
| 12 | 221,869 |

For a fixed choice inside $T$ discard the stars conflicting with it.
For two centres $f,g$ require agreement on the list for $fg$,
including agreement on omission. Also require disjoint lists on
the edges $fi,gi$ for each common neighbour $i\in T$. This suffices
since any remaining pair of incident edges occurs together in a star
or inside $T$.

The internal weight plus the four separate maximum weights has
maximum 53. Exactly 32,500 internal choices reach at least 48 by
this upper bound. These are the only cases that might reach 24 edges.
For each we search as follows.

* Let $s$ be the sum of remaining individual maxima minus the weight
  still required. If $s<0$ or any domain is empty, the branch fails.
* Drop from each domain every star more than $s$ below its maximum.
  Even attaining every other maximum cannot compensate for this loss.
* Choose a centre. Branch on every maximum-weight star there, filtering
  all other domains by the consistency tests. One more branch discards
  all those maxima at once and searches the remaining domain.
  These alternatives exhaust all surviving choices.

All 32,500 cases fail. The [edge certificate](cyclic_layers.json)
attains **23** by adding 16 cyclic layers to the original seven.
Including complements this gives $13\,634+16\cdot1\,360=35\,394$
blocks and $1\,344+16\cdot136=3\,520$ complete faces. This is a
separate example from the triangle certificate. Neither is asserted
to extend to a full partition.

## 4. A consequence even without symmetries

Fix a colour $c$ of a full extension. At each of the 105 pairs
subtract $c$ from the residues of its 40 triples. If this list is
a transversal of the 40 triple orbits, it is one entry in our
catalogue. This follows by the same pair equations and by the
prescribed layers. All entries so obtained are compatible since
they come from one colour. Hence even for a **single colour** at
most 23 of these 105 lists can be transversals, at most eight
triples of labels can have all three lists transversal, and at most
one four-set can have all six lists transversal.

In particular, at most $17\cdot8=136$ triples of labels could pass
the three-list test for even one colour. On at least **319 of the
455** links on 20 points every colour fails at least one of the
three tests. This conclusion requires no symmetry assumption on
the hypothetical completion.

### How often translation must fail

Write $L_{e,c}$ for the normalised list on pair $e$ in colour $c$.
At least 82 layers have lists that are not all identical. For every
nonzero shift $d$, going round the 17 colours in steps of $d$ on
such a layer changes lists at least twice. Distinct triangle
decompositions of the same pair graph differ by at least four
triangles on each side, by the
[triangle argument](OVERLAPS20.md#failures-close-to-the-central-face).
Thus every nonzero shift fails on at least $82\cdot2\cdot4=656$
of these $105\cdot680=71\,400$ blocks. A failure means a block of
colour $c$ whose translate does not have colour $c+d$.

For a stronger bound on **some** shift, group the 17 colours at
one layer by equality of the lists and let $n_j$ be the group sizes.
Let $m$ count colours with nontransversal lists. Each such group
has size at most eight. Indeed its list meets one triple orbit
at least twice, so two disjoint translates of the group must fit
in 17 positions. Let $D=17^2-\sum_j n_j^2$ count ordered pairs
of colours with unequal lists.

If $m\le16$, putting $q=\lfloor m/8\rfloor$ gives

$$
 D\ge 289-(17-m)^2-64q-(m-8q)^2\ge 10m .
$$

The first inequality concentrates group sizes as far as the cap
allows. For the second, the difference is concave on each of
$[0,8]$ and $[8,16]$ and nonnegative at the endpoints.

If $m=17$, all groups have size at most eight. Each group misses
some orbit, so 17 must be a nonnegative integer combination of the
other sizes. The only partitions with $\sum_j n_j^2>115$ are
$(8,8,1)$ and $(8,7,2)$. Indeed a largest part of at most seven
gives at most $7^2+7^2+3^2$, and after an eight a second part of
at most six gives at most $8^2+6^2+3^2$. Both exceptional partitions
fail the combination test upon omitting the unique odd part.
Consequently $D\ge174=10m+4$ in this case.

Section 3 applied to each colour gives $\sum_e m_e\ge17\cdot82$.
At the [21 pairs with empty catalogues](OVERLAPS20.md#3-restoring-the-seven-prescribed-layers)
all 17 lists must fail the orbit test. Hence
$\sum_e D_e\ge 10\cdot17\cdot82+4\cdot21=14\,024$.
Each ordered pair of unequal
lists contributes at least four failures at its difference $d$.
Averaging over the 16 nonzero shifts gives at least
**3,506 failures for some shift** among these 71,400 blocks.

## 5. Reproduction

Use Python 3.10+ with assertions enabled. [The direct check](verify_six_witness.py)
uses only the standard library and repository files. The other
programs require PowerShell 7.4+ with .NET 8+ and use
[Enumerate19.cs](Enumerate19.cs) in a temporary directory.
They regenerate the catalogues without a solution or time limit.

    python -B verify_six_witness.py
    python -B verify_centres.py
    python -B verify_stars.py

[The centre verifier](verify_centres.py) checks the table
isomorphisms, the triangle bound and the four-set tests. The
[star verifier](verify_stars.py) checks the edge bound independently
of the triangle profiles. The two exhaustive checks each take
several minutes on a multicore machine.

OpenAI GPT-6 (Codex) developed the arguments, implemented the finite
searches and ran the checks under José Bernabeu Navarrete's direction.
The results concern the particular starter rows and prescribed layers.
They have not been independently reviewed or formalised in Lean.
