# Local Steiner colourings and mixed face parities at 32 points

José Bernabeu Navarrete · 23 December 2026 · Partial result for Erdős 835

In a full partition the [simultaneous parity theorem](JOINT_PARITY.md)
requires faces with at least three odd and three even colour pairs.
Can such faces coexist with actual Steiner completion rules nearby?

**Yes, locally.** We give a proper partial colouring of 13,634
blocks of size 16, closed under complementation, with 1,344 faces
of size 15 having all 17 extensions assigned. The assignment uses
seven simultaneous partitions of the triples on 19 points into
Steiner triple systems. Alongside it we construct numerical signs
and compatible integer margins. On 392 of the complete faces exactly
the same three colour pairs are odd. On the other 952 faces the
number of odd pairs in our example ranges from 51 to 84.

There are two further conclusions for this assignment of blocks.

* On the first 256 faces there are exactly **34,017 independent
  binary choices** of parities under the sign conditions below.
  Block and four-cycle equations describe the entire image.
* If a given colour pair has constant parity on the 392 faces, it
  has **at least 70 occurrences of each parity** among the other
  952. This implication holds for **every** admissible sign matrix
  for that pair. It does not depend on the other pairs' matrices.

A separate exhaustive result in Section 6 concerns local colourings
with a cyclic action of order 17. At least six of the 15 links at the
central face must contain a two-colour four-cycle. Six is attainable.

The blocks are actual sets. The signs model counts in a prospective
full partition. We have no realization of those counts on all the
remaining faces. The example settles a local compatibility question
and leaves the existence question open.

## 1. The partial colouring

Let $R=\mathbb Z/17$, $P=\{17,\ldots,31\}$ and $V=R\cup P$.
Identify the colours with $R$. Write $X+i$ for adjoining $i$.
The [certificate and verifier](verify_local_parities.py) gives
the data as STARTERS and LAYERS using zero-based indices.
Every block below is also assigned to its complement in the same colour.

1. Colour $P+i$ by $i$ for all $i\in R$.
2. For each $p\in P$ take the eight disjoint pairs in row $p-17$
   of STARTERS. They cover the nonzero residues, with cyclic distances
   1 through 8 once each. For every pair $\{x,y\}$ in the row
   and every $c\in R$, colour
   $(P\setminus\{p\})\cup\{x+c,y+c\}$ by $c$.
3. For each of seven selected pairs $p,q\in P$ take the 40 triples
   given by the corresponding entry in LAYERS. The first two indices
   there are $p-17,q-17$ and the remaining indices refer to the
   lexicographic list of triples in $R$. For each triple translate
   its three residues by $c$ and adjoin $P\setminus\{p,q\}$.
   Colour the result by $c$, for each $c\in R$.

The verifier rejects any duplicate block and any repeated colour at
any 15-set, including those with only some extensions assigned.
There are $2(17+15\cdot136+7\cdot680)=13\,634$ blocks.
The complete faces occur in four groups.

| Faces | Count |
|---|---:|
| $P$ | 1 |
| $(P\setminus\{p\})+i$ | 255 |
| $R\setminus\{i,j\}$ | 136 |
| $(P\setminus\{p,q\})\cup\{i,j\}$ for the seven selected pairs | 952 |

Here $i,j$ are distinct residues whenever both occur. Removing the
13 fixed points $P\setminus\{p,q\}$ from the blocks through them
gives all $\binom{19}3=969$ triples. Every pair of the 19 points
lies in one triple of each colour, as checked by the complete faces.

For discovery, we used satisfiability searches on exact covers.
A starter for each row must be chosen so that the 15 rows partition
the 120 pairs on the nonzero residues. For a selected $p,q$, the
colour-zero triples must cover the pairs on $R$ outside the two
starters exactly once, and use each translation orbit of triples once.
Two selected pairs sharing one deleted point must have disjoint lists
of colour-zero triples. Otherwise the two blocks using the same triple
would be adjacent and have the same colour. The first five pairs are
disjoint and the last two meet earlier pairs. The verifier checks the
combined assignment directly. It does not need a solver.

## 2. Sign variables and their meaning

Use the notation of [the simultaneous parity theorem](JOINT_PARITY.md).
For a complete face $A$ put $W=V\setminus A$ and write $x_a$ for
its completion in colour $a$. For each ordered colour pair use a
skew sign matrix $S^{ab}$ on $V$, with $S^{ba}=-S^{ab}$. Put

$$
 U_{ab}(x,y,z)=s^{ab}_{xy}s^{ab}_{xz}s^{ab}_{yz},\qquad
 (-1)^{m_{ab}(A)}=\prod_{z\in W\setminus\{x_a,x_b\}} U_{ab}(x_a,x_b,z).
$$

We require equal off-diagonal row products within each matrix, and

$$
                     \prod_{b\ne a}U_{ab}(x,y,z)=1.              \tag{1}
$$

Both conditions hold for the intrinsic signs in a full partition.
Indeed, writing $t_{ab}(x,y,z)$ for the number of faces completed
at $x,y$ in colours $a,b$ and avoiding $z$, the imbalance
$F_{ab}=2t_{ab}-570285$ is congruent to $U_{ab}$ modulo four.
See [the intrinsic construction](ODD_FACES.md#5-intrinsic-signs-at-32-points).
Summing $F$ over $z$ or over $b$ gives zero. Thus among the 30
point signs there are an odd number of negatives, which is exactly
the row product condition. Among the 16 colour signs the number
of negatives is even, giving (1).

In the computation we impose the slightly more explicit condition
$\prod_{b\ne a}s^{ab}_{xy}=1$ for every $a,x,y$. This suffices for
(1). There is no assumption of small imbalances or of symmetry on
the sign matrices.

## 3. Exact parity equations on the first 256 faces

There are two types of even-sum equations for a fixed pair $a,b$.

**Block equations.** In each of $P+a$ and $P+b$ the sum of the 16
parity bits is even. For example let $X=P+a$ and $Y=V\setminus X$.
The other colour matches $X$ bijectively to $Y$ by completing
$X\setminus\{x\}$ at $y$. As in [the matching calculation](ODD_FACES.md),
the parity sign is $w_xw_y$ where
$w_i=\prod_{z\in Y\setminus\{i\}}s^{ab}_{iz}$. Their product over
the matching is the product of the 16 off-diagonal column products
indexed by $Y$, hence positive. Reverse the colours for $P+b$.

**Four-cycle equations.** Fix $p$ and delete $P\setminus\{p\}$ from
the blocks through it. The resulting edges on $L=R\cup\{p\}$ are
partitioned into perfect matchings. A vertex $v$ represents the
face $(P\setminus\{p\})+v$. Every four-cycle in the two matchings
of $a,b$ gives an even sum on its four faces.

To see this, let $i,j$ be the neighbours of $v$ in those matchings
in that order, and put $r_i=\prod_{z\in L\setminus\{i\}}s^{ab}_{iz}$.
The parity sign at $v$ is $-r_ir_j U_{ab}(i,j,v)$, by multiplying
first over all 16 points of $L\setminus\{i,j\}$ and removing $v$.
Around a four-cycle the row factors cancel in pairs. Number the
vertices $0,1,2,3$ in order, starting with an $a$ edge. The four
ordered triples are $(1,3,0),(0,2,1),(3,1,2),(2,0,3)$. Reordering
them increasingly gives two minus signs and every matrix edge is
used twice.

**Sufficiency for the sign problem.** Work over the binary field.
For $a<b$ use one bit per increasing point pair, equal to one for
a negative matrix entry. A reversed entry adds one to the bit.
An observed parity at a face is an affine function with coefficient
mask

$$
 e_{xy}+\sum_{z\in W\setminus\{x,y\}}(e_{xz}+e_{yz}),
 \qquad x=x_a,\quad y=x_b ,
$$

where $e_{ij}=e_{ji}$ is the coordinate vector of the unordered pair.
The constant is obtained by counting the reversed entries. Equal row
products impose 30 independent equations on the 496 variables.
Indeed the binary degree map of the complete graph has image the
even-sum vectors, and constant vectors form a one-dimensional
subspace of that image.

For each of the 136 pairs, elimination verifies that the two block
equations and all its four-cycle equations are independent. The
rank of the observation map after imposing row conditions equals
256 minus that number of equations. Thus they suffice for a single
pair. There are 527 four-cycles across all links and pairs, giving

$$
                 136\cdot256-2\cdot136-527=34\,017 .
$$

The next step verifies that synchronizing the colour sums removes
none of this freedom.

## 4. Synchronizing the colours and lifting to integer counts

We can perform the correction even while preserving all **392**
observations per pair in the first three groups. Let $K_{ab}$ be
the kernel of those observations together with the homogeneous
row conditions. A correction from $K_{ab}$ changes the colour sums
at $a$ and $b$ by the same vector.

Write $w_{ab}$ for the 496 bits stored for $a<b$. The desired sum
of incident vectors at colour $a$ is $a\bmod 2$ times the all-ones
vector, because exactly $a$ of its ordered matrices are negated.
These 17 target vectors sum to zero. The discrepancy at each colour
belongs to the 466-dimensional homogeneous row space, since the 16
incident inhomogeneous row conditions cancel and the all-ones
vector has constant degree parity.

Taking the contributions of bases of all the $K_{ab}$ and dropping
the redundant last colour gives rank **7,456**, exactly
$16\cdot466$. This is a surjection onto the possible discrepancies.
Consequently any separately attainable pair observations on the
392 faces can be synchronized. In particular any attainable data
on the first 256 faces can be extended by evaluating the chosen
matrices on the other 136, and then corrected.

To get the displayed example the verifier prescribes odd bits just
on $\{0,1\},\{0,2\},\{1,2\}$ throughout the 392 faces. Elimination
finds a solution for each pair. Negating the matrix toggles a whole
pair, so **any fixed graph of odd pairs** works there. After the
colour correction the verifier directly multiplies the triangle
signs on all 1,344 faces.

**Integer margins.** Start with $U$. For $a<16$ overwrite the entry
at $(a,16)$ by minus the sum of the other entries of that row,
preserving skew symmetry. The row at 16 then sums to zero.
For each point pair $x<y<31$ overwrite the entry at $(x,y,31)$
by minus the sum over third points other than $31,x,y$, extending
by alternation. Point sums involving 31 vanish by cancellation,
and the linear operation preserves the colour sums. Both steps
preserve residues modulo four by the initial congruences in Section 2.

This gives odd $F$ with $|F|\le15\cdot29=435$. The direct example
has maximum 235. Thus $t=(570285+F)/2$ is integral and positive.
The [three-colour lift](SIGN_CUTS.md#1-numerical-data-and-a-lift-to-triples-of-colours)
works here too. Use $H_{ab,16}=F_{ab}$ and the same alternating
balanced signs as there on the remaining triples, with a fixed
balanced point sign, for example the Paley signs. The entries
$(38019+H)/2$ are at least 18,792 and have the stated point and
colour margins. In particular the 1,344 assigned faces cannot by
themselves overfill any of these counts. There is no claim of
an integer completion by actual faces.

## 5. What changes on adding the 952 faces

Fix one pair whose parity is constant on the first 392 faces.
By negating its matrix if necessary we may require zero there.
Substitute the corresponding equations and row conditions into
the remaining 952 affine observations. For this test we can omit
the constraints from the other colours. Translation on $R$ acts
on the blocks and the colours simultaneously, so one representative
per cyclic separation suffices. Relabelling the matrix is allowed
since the assertion quantifies over all matrices.

| Cyclic separation | Rank on 392 after row conditions | Residual rank on 952 | Restricted minimum for ones | Restricted minimum for zeros |
|---|---:|---:|---:|---:|
| 1 | 354 | 61 | 364 | 378 |
| 2 | 347 | 65 | 363 | 373 |
| 3 | 346 | 63 | 370 | 371 |
| 4 | 347 | 62 | 369 | 379 |
| 5 | 353 | 60 | 359 | 378 |
| 6 | 345 | 65 | 368 | 370 |
| 7 | 347 | 64 | 367 | 373 |
| 8 | 347 | 59 | 370 | 376 |

Here is how the restricted searches certify the bound of 70.
Choose fourteen disjoint sets of coordinates, each giving a basis of
the residual row space. The verifier constructs them by greedy
elimination in a fixed shuffled order. Within each set, the bits
determine **all** 952 outputs by affine substitution. The verifier
checks the spanning property and the identity on the chosen bits.

If there were fewer than 70 ones, one of these fourteen sets would have
at most four ones. Try every choice of up to four positions there
and evaluate the full weight. The fourth column gives the minimum
over these restricted trials across the fourteen sets. Every value is
at least 70. The same test on the complemented output gives the
last column, proving the bound for zeros. Only the bound of 70
is inferred for unrestricted outputs.

In particular, if the whole graph of odd pairs is constant on
the first 392 faces, at least $136\cdot70=9520$ pair incidences
must change on the next 952. Some new face differs in at least
ten pairs from that graph. This is a restriction on extending
a specified pattern with the seven specified layers. It does not
exclude a colouring in which the graph varies.

## 6. A sharp bound for the cyclic first layer

Consider the first two construction steps with arbitrary starters.
This covers every local assignment where translation fixes $P$
pointwise and acts regularly on $R$ and the colours, after labelling
by the central completions. In the link of $P\setminus\{p\}$, the
colour-zero matching pairs $p$ with 0. Its other edges are a
starter, since the 17 translates must cover each cyclic distance
once per translate. Across the 15 links these starters are disjoint
by the face condition and hence partition all 120 edges. Conversely
these properties give a proper first layer. In particular, at each
$\{i,j\}$ the missing two colours across the 15 rows are $i,j$.

Call a link square-free when no two of its matchings form a four-cycle.
The [cyclic verifier](verify_cyclic_star.py) enumerates 3,857 starters
by pairing the least unused vertex with each possible partner of
unused distance. Testing colour 0 against distances 1 through 8
leaves 257 square-free starters, in 17 orbits under multiplication
by nonzero residues.

For each possible number from 15 down to 10 of square-free links,
choose the first one up to multiplication. All others of that type
must form a clique for edge-disjointness. The search partitions
the remaining candidates greedily into independent sets. A prefix
ending at set $j$ contributes at most $j$ more clique members.
Branch in reverse order, deleting each candidate after trying
its inclusion. When the chosen number is reached, cover the
remaining edges exactly with starters outside the square-free
list, branching on an edge with fewest choices. All six searches
fail. The verifier also checks a partition with nine square-free
links directly.

Thus **six links containing a four-cycle are necessary and sufficient**
at this first layer under the stated symmetry. Every such link
has at least 17 two-colour four-cycles by translation. The bound
counts links, not the minimum total number of cycles. We do not
assume this symmetry in the global Erdős problem.

## Reproduction and scope

Run with Python 3.10+ and assertions enabled. Both files contain
all the data they need and use only the standard library.

~~~text
python -B verify_local_parities.py
python -B verify_cyclic_star.py
~~~

OpenAI GPT-6 (Codex) developed the arguments, generated the local
certificates, drafted this note and ran the checks under José's
direction. No independent human review, formal verification or
priority is claimed.
