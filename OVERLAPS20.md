# Translation symmetry and overlapping Steiner links at 32 points

José Bernabeu Navarrete · 23 December 2026 · Partial results for Erdős 835

In a proper 17-colouring of the 16-subsets of 32 points, the 17 blocks
through any 15-set have all 17 colours. Each colour class is therefore
a Steiner system $S(15,16,32)$. We investigate extensions of the
[13,634 prescribed blocks](LOCAL_PARITIES.md#1-the-partial-colouring).

* Of the 455 links on 20 points at the chosen face, **at most 94**
  can respect the given translation in any full extension.
* Some translation must fail on **at least 458,752 blocks** of
  any full extension. Section 4 gives a more general statement
  independent of the particular example.
* The three 20-point links with two prescribed 19-point links
  **do admit a joint rational fractional colouring** with this
  symmetry, even with either of two integral choices at the third link.

We neither construct a full partition nor rule out an asymmetric
extension. In particular these bounds do not exclude every possible
choice of initial data at $k=16$.

## 1. The local test

Let $R=\mathbb Z/17$, $P=\{p_0,\ldots,p_{14}\}$ with $p_i=17+i$,
and $V=P\cup R$. Write $K_I=P\setminus\{p_i:i\in I\}$. Translation
$\tau_d$ adds $d$ on $R$ and fixes $P$ pointwise. We call a
colouring cyclic here if $f(\tau_d B)=f(B)+d$ for each $d\in R$.
For a link we require this on all blocks containing its core $K_I$.
After deleting that core we have $17+|I|$ points.

Use STARTERS and LAYERS from [the local verifier](verify_local_parities.py).
Write $M_i$ for starter $i$, a perfect matching of the 16 nonzero
residues. The matchings partition their 120 pairs. The central block
$P\cup\{0\}$ and all $K_{\{i\}}\cup e$ with $e\in M_i$ have colour zero.
Their translates have colour $d$ under $\tau_d$. Also prescribe the
seven layers on index pairs

$$
 E=\{(0,1),(2,5),(3,6),(4,13),(7,8),(2,7),(4,14)\}.
$$

For unordered pairs we use increasing order. A layer on
$e=(i,j)$ assigns all 680 blocks $K_e\cup T$ for triples $T$ of $R$.
For each prescribed layer its 40 colour-zero triples are recorded in
LAYERS. Translate as above and give complements the same colour.

A cyclic layer is determined by its colour-zero triples. They must

1. cover every pair of $R$ outside $M_i\cup M_j$ once and no other pair,
2. meet each translation orbit of triples once.

Indeed, the link at $K_e$ is a partition into $S(2,3,19)$ systems.
The starter blocks account for precisely the excluded pairs.
Every triple orbit has length 17 and a translate of each chosen
triple receives the corresponding colour. These two tests also suffice
for this individual link. Two layers indexed by distinct pairs sharing
one index are compatible exactly when their colour-zero lists are
disjoint. An identical triple then gives adjacent blocks, and no
different triples can give adjacency across the layers. For disjoint
index pairs there is no restriction between the two lists. Taking
complements preserves adjacency and the two sides are far apart.

## 2. Five starters without prescribed triple layers

First discard all seven prescribed layers. Keep the central blocks and
just the five starter rows at indices $2,4,5,7,8$. Among their ten
pairs, **eight** is the maximum number of simultaneously compatible
cyclic layers. The individual catalogue sizes in
lexicographic order are

$$
 488,\ 505,\ 506,\ 477,\ 451,\ 492,\ 458,\ 478,\ 421,\ 496.
$$

Every four-index subset admits all six layers. The counts in
lexicographic order of the four-index subsets are $61,48,61,65,62$.
All ten choices of nine pairs give zero solutions. Over the 45 choices
of eight pairs the counts sum to 12. These are counts of labelled
choices with the prescribed starters. They concern compatibility
through the 19-point links only.

## 3. Restoring the seven prescribed layers

There are exactly three triples of indices containing two members
of $E$. Each gives a link on 20 points, which in a full colouring
is a partition into $S(3,4,20)$ systems. In the table $i$ is the
shared index and the missing edge is $(p,q)$.

| $(i,p,q)$ | Missing pair | Cyclic lists respecting just the two neighbours | Respecting all seven |
|---|---|---:|---:|
| $(2,5,7)$ | $(5,7)$ | 5 | 0 |
| $(7,2,8)$ | $(2,8)$ | 3 | 0 |
| $(4,13,14)$ | $(13,14)$ | 2 | 2 |

Thus at most the last of the three 20-point links could be cyclic.
The two surviving lists are candidates for the missing 19-point
layer. Extending either to integral quadruples is a further problem.

For a wider test let $H$ consist of the 60 pairs outside $E$ that
meet at least two members of $E$. With all seven layers fixed, 21
of these 60 catalogues are empty. Form a graph on all 100 remaining
choices. Put an edge between choices on distinct pairs if the lists
are compatible by Section 1. The graph has 3,599 edges and clique
number 11. Thus at least **49 of these 60** layers must break symmetry.

For any clique, take the graph on the 15 indices with every pair
outside $H$ and the pairs selected in the clique. This deliberately
grants all 45 untested or prescribed pairs. The graph starts with
60 triangles before adding the clique. Its maximum triangle count
over the cliques is 94. Each cyclic 20-point link forces all three
of its derived 19-point links to be cyclic for the same action.
Consequently at least $\binom{15}{3}-94=361$ links must break symmetry.
This is an upper bound on the number of cyclic links via a necessary
test. Attainment of 94 by actual 20-point links is unknown here.

### How the finite counts are certified

Each instance is an exact cover of 160 columns, one for each of the
120 required pairs and 40 triple orbits. A permitted triple covers
its three pairs and its orbit. Delete triples forbidden by prescribed
neighbours. [Enumerate19.cs](Enumerate19.cs) branches over all remaining
choices of an uncovered column, splitting the first branch across
workers. Selecting a row removes all rows sharing a column with it.
Zero choices imply failure and a singleton is forced. The implementation
checks the 14-choice limit on the bit masks. At depth 40 the selected
rows are disjoint and cover all columns. There is no solution or time cap.

[The driver](verify_overlaps20.py) independently checks each returned
list by pair coverage, all 680 translates and forbidden triples. It
rejects duplicates. For Section 2 it chooses the smallest remaining
catalogue and intersects the other domains with the compatible choices.
For Section 3 it enumerates maximal cliques by the Bron–Kerbosch
algorithm with pivoting. Both maxima are monotone under adding
vertices. Each added pair creates one triangle per common neighbour.
The 70 catalogue computations include the ten free and 60 constrained
instances. The first two local counts in the table are obtained by
filtering free lists. For the third, no further neighbour exists.

## 4. A gap for translation symmetry

The following dichotomy works for **any** full proper 17-colouring on
these 32 points. Put $D_c=\tau_{-c}(f^{-1}(c))$. Each $D_c$ is an
$S(15,16,32)$. Call a class a transversal if it meets every orbit of
16-sets under translation exactly once. Every such orbit has size
17 since a block has between one and sixteen points in $R$.

**Dichotomy.** Either some $D_c$ is a transversal, in which case its
17 translates themselves give a cyclic full colouring, or some
nonzero $d$ satisfies

$$
 \#\{B:f(\tau_d B)\ne f(B)+d\}\ \ge\ 14\cdot 2^{15}=458\,752.
$$

For the prescribed example only the second alternative is possible.
Indeed, a transversal $D_c$ would, upon translation, retain all
prescribed blocks since they already occur in full coloured orbits.
This contradicts Section 3. Even the five starters of Section 2 suffice
to force the second alternative.

**Proof.** Group colours with identical $D_c$ into parts $A_j$ of
sizes $n_j$. Suppose no $D_c$ is a transversal. The size of every
$D_c$ equals the number of orbits, by counting 15-sets through blocks.
Thus each type misses an orbit and meets another at least twice.
In any block orbit identify the positions with $R$ by choosing an
origin. If type $j$ occupies positions $T_j$ in its normalised system,
then the translates

$$
                 A_j+t\quad (j\text{ arbitrary},\ t\in T_j)
$$

partition $R$, because the original colour classes partition the
blocks. Hence each $A_j$ has a disjoint translate, so $n_j\le8$.
Also 17 must be a nonnegative integer combination of the other
sizes after any one part is omitted.

Let $h(d)=\sum_j |A_j\cap(A_j+d)|$. We claim $h(d)\le3$ for some
nonzero $d$. A part of size at least seven has a disjoint shift and
at least twice its size in positions change type at that shift.
Otherwise all sizes are at most six. If every $h(d)$ for $d\ne0$
were at least four, then

$$
 \sum_j n_j^2=17+\sum_{d\ne0} h(d)\ \ge\ 81.
$$

Enumerating partitions of 17 with these bounds and the omission
test leaves just $(6,6,3,1,1)$ and $(6,5,5,1)$. The function
**check_gap** in [the driver](verify_overlaps20.py) reproduces the
enumeration and the small check below.

For $(6,6,3,1,1)$ the two singleton types together occupy at least
two positions in every orbit by reduction modulo three. Their mean
is two, hence exactly two in each orbit. The remaining 15 positions
require an odd number of copies of the three-set. It cannot be absent.

For $(6,5,5,1)$ let $a$ and $s$ be the numbers of copies in an orbit
of the six-set and singleton. Then $a\le2$ and $s\equiv 2-a\pmod5$,
so $s\ge2-a$. Both sides have mean one over all orbits, giving
equality everywhere. In an orbit with $a=2$ the two copies of the
six-set therefore leave a translate of a five-set. Rescale positions
and colour labels by the inverse of the displacement of the two copies.
Translate labels to put zero in the six-set $A$. Now $A$ and $A+1$
are disjoint and one of the five-sets is a translate of
$R\setminus(A\cup(A+1))$. Try every such $A$, every translate for
the first five-set and every remaining singleton. The other five-set
is determined. Reject intersections and any five-set without a
disjoint shift. In every surviving case $\min_{1\le d\le8}h(d)\le3$.
This proves the claim.

Finally, two distinct Steiner systems of the stated parameters differ
by at least $2^{15}$ blocks on each side. Indeed put $w$ equal to the
difference of their indicators and fix a block $X$ with $w(X)=1$.
For any proper subset $U$ of $X$ the sum of $w$ over blocks containing
$U$ is zero, by summing the equations for 15-sets. Inclusion-exclusion
then gives

$$
          \sum_{Y:\,Y\cap X=U} w(Y)=(-1)^{16-|U|}
                      \qquad(U\subseteq X).
$$

The $2^{15}$ positive sums concern disjoint families. For the shift
with $h(d)\le3$, at least 14 colours satisfy $D_c\ne D_{c+d}$.
Each contributes $|D_c\setminus D_{c+d}|$ failures among the blocks
of original colour $c$, proving the bound.

### Failures close to the central face

There is also a local count for the fixed example. For a fixed $c$,
take the colour-zero convention by shifting colour $c$ back by $-c$.
In each layer $e\in H$ write $L_{e,c}$ for its 40 normalised triples.
These always decompose the same residual pair graph for that $e$.
Those meeting each triple orbit once form a clique of Section 3,
so at least 49 lists fail the orbit test for each $c$.

Each failing list occupies at least two positions in one orbit and
can therefore recur for at most eight colours. It differs from at
least nine other lists on its layer. Distinct triangle decompositions
of the same graph lose at least four triangles on each side.
After cancelling common triangles, a triangle $xyz$ on one side
requires three distinct new vertices in the replacements for its
edges on the other side, since two replacements cannot share an
edge. Each of the at least six vertices lies in at least two remaining
triangles on each side, since a unique triangle would be forced on
both sides. This gives at least $6\cdot2/3=4$.

Sum $|L_{e,c}\setminus L_{e,c+d}|$ over $e\in H$, $c\in R$ and
$d\in R\setminus\{0\}$. The total is at least
$17\cdot49\cdot9\cdot4=29\,988$. Hence some shift fails on at least
1,875 of the 40,800 blocks of these layers alone. The shifts in the
two bounds need not be the same.

## 5. A joint fractional extension at the three overlaps

Give each assigned block a probability vector on the 17 colours.
Require total weight at most one for each colour at every 15-set,
with equality through the three specified 12-point cores. Keep
the prescribed colours at weight one, respect complementation and
translate both points and colours as before. This relaxation has
a rational solution for **each** of the two choices at $(13,14)$.

For each row $(i,p,q)$ of the table, let $I=\{i,p,q\}$. In the
20-point link at $K_I$ we give the following weights for colour zero.

* The known blocks with at least two of $p_i,p_p,p_q$ come from
  the central block and the starter rows. Two known layers supply
  triples of residues together with one special point. For the last
  row we also fix the third layer using either entry of OPTIONS in
  [the fractional verifier](verify_fractional20.py).
* For a missing layer use one variable for each allowed triple $T$
  in $K_{\{p,q\}}\cup T$. Exclude triples with a forbidden pair or
  a conflict with any prescribed incident layer. Require unit coverage
  of each residual pair outside $M_p\cup M_q$. This covers triples
  of the link through $p_i$.
* Use one variable for each block $K_I\cup Q$ with $Q$ a four-set
  of residues containing no triple used by the fixed layers in this
  link. On each remaining triple of residues require the sum of its
  incident quadruple weights and its missing-layer weight, if present,
  to equal one.
* Within each variable orbit require the sum of the allowed weights
  to be one. Forbidden entries have weight zero.

These equations cover all triples of each link for colour zero.
The orbit sums give total weight one on every block after translating
to the other colours. For the three cores, no variable layer from
one contains a different core, since its deleted indices are not a
subset of that core's deleted indices. The common blocks are fixed.
The verifier additionally checks all 15-set capacities away from the
cores for the combined support, including its complements.

### Rational feasibility certificate

The verifier drops one redundant coverage equation per orbit of
residue subsets. For each such group it verifies that the sum of
the rows is an integer linear combination of orbit rows, including
the right-hand side. Write $Ax=\mathbf 1$ for the remaining system.
Its sizes are as follows.

| Case | Rows | Variables |
|---|---:|---:|
| $(2,5,7)$ | 852 | 1,735 |
| $(7,2,8)$ | 852 | 1,735 |
| $(4,13,14)$ first option | 660 | 1,024 |
| $(4,13,14)$ second option | 660 | 1,023 |

Floating point proposes a vector and a right inverse. Round these
after scaling by $D=10^{10}$ to integers $v,Z$. With maximum absolute
row sum for matrices and maximum absolute entry for vectors, compute

$$
 \rho=\|AZ-DI\|_\infty,\qquad L=\|Z\|_\infty,\qquad
 r=\|D\mathbf1-Av\|_\infty .
$$

The integer tests are $\rho<D$ and $Lr<10^6(D-\rho)$.
All four passed. In our run $\rho\le679$, $L<2.66\cdot10^{11}$
and $r\le3$. The code bounds intermediate integer sizes and uses
Python integers for the final comparison.

Indeed $AZ/D$ is invertible by the geometric series bound, and the
rational vector

$$
 x=v/D+(Z/D)(AZ/D)^{-1}(\mathbf1-Av/D)
$$

satisfies $Ax=\mathbf1$ exactly. Its distance from $v/D$ is at most
$Lr/(D(D-\rho))<10^{-4}$. The verifier checks strict positivity
and the upper bound one with this margin. For each face outside
the three links it adds the margin separately to every variable
before checking capacity, leaving the prescribed weights unchanged.
Thus neither a floating point tolerance nor a solver status serves
as proof. This certifies the stated fractional extension only.

## Reproduction

Run in the repository with assertions enabled, Python 3.10 or later,
PowerShell 7.4 or later with .NET 8 or later on PATH as **pwsh**,
and NumPy for the last script.

    python -B verify_local_parities.py
    python -B verify_overlaps20.py
    python -B verify_fractional20.py

The second script compiles the C# source in a temporary directory.
The gap calculation alone needs just the Python standard library
and the local source files.

    python -B -c "from verify_overlaps20 import check_gap; check_gap()"

OpenAI GPT-6 (Codex) developed the arguments, wrote the programs
and ran the checks under José Bernabeu Navarrete's direction.
No independent human review, formal verification or priority is claimed.
