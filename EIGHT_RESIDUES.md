# Eight-point tests for the possible factor five

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Let $A$ be an $S(15,16,32)$ and $a$ its indicator. Say $A$ is
**exceptional** if its signed transversal count is zero modulo five
for every perfect matching. By the [gcd theorem](INTERSECTION_GCD.md),
the factor five in the gcd for a pair of systems occurs exactly when
at least one system is exceptional. The
[order-five result](FIVE_CYCLES.md) rules out this condition for
a system with an automorphism of order five.

Here we assume exceptionality, with **no symmetry assumption**.
Fix any eight points $S$ in the ground set $V$. For disjoint pairs
$P,Q$ in $S$, define a residue in $\mathbb F_5$ by

$$
 z_S(P,Q)=\#\{X\subseteq V\setminus S:|X|=14,\
              X\cup P\in A,\ X\cup Q\in A\}\pmod5.
$$

There are 210 entries since we identify $(P,Q)$ with $(Q,P)$.

**Theorem.** On each $S$, either exactly **42** entries are nonzero,
or at least **55** are nonzero. In the first case there is a Steiner
quadruple system $S(3,4,8)$ on $S$ and

$$
 z_S(P,Q)=\mathbf1_{\{P\cup Q\text{ is a block of this quadruple system}\}} .
$$

In particular the number of nonzero entries summed over all
eight-sets is at least $441\,768\,600+13b$, where $b$ counts the
eight-sets without the displayed pattern.

This describes residues. It does not assert that these quadruples
are blocks of the original system, or that equality occurs in it.

**Limitation.** The 210 variables satisfy 153 independent linear
constraints below. There are tables satisfying these constraints on
all $\binom{32}8=10\,518\,300$ eight-sets simultaneously, including
the additional overlap equations in Section 5. Even the separate
families of common 14-sets can be modelled by modular weights.
It remains unknown here whether a single actual Steiner system
can give these tables.

## 1. Why the first informative size is eight

We use two consequences of [the gcd proof](INTERSECTION_GCD.md#what-the-factor-five-would-imply).

* Every 13-fold difference of $a$ on disjoint pairs vanishes modulo
  five. Thus after 12 differences the result on four-subsets of
  the remaining eight points is constant modulo five. Indeed its
  one-exchange differences vanish.
* For every permutation $\pi$, the number of blocks of $A\cap\pi A$
  containing any given set of at most three points is zero modulo five.

For $S$ of size $m$ and $U,W\subseteq S$ of size $r$, put

$$
 N_S(U,W)=\sum_X a(X\cup U)a(X\cup W),
 \qquad X\in\binom{V\setminus S}{16-r}.
$$

We claim **every entry vanishes modulo five if $m\le7$**.
The diagonal counts blocks with a specified pattern in $S$.
By counting extensions and applying inclusion-exclusion, this
number is $\binom{32-m}{16-r}/17$. Equivalently it is an alternating
sum of counts $\lambda_i=\binom{32-i}{16}/17$ through fixed $i$-sets,
all divisible by five for $0\le i\le7$. At distance one
($|U\setminus W|=1$) the entry is exactly zero by the Steiner axiom.

At distance two, fix the four exchanged points and first prescribe
up to three further points as present. For each of the three ways
to swap two disjoint pairs on the four points, the intersection
through the prescribed points vanishes modulo five. The unchanged
blocks contribute zero modulo five by the diagonal counts. Distance
one contributes nothing. At distance two, a swap pairs each of
the two moving complementary splits with its reverse. If $b_1,b_2,b_3$
count common outside sets for the three unordered splits through the
prescribed points, the equations are $2(b_i+b_j)=0$ for all $i\ne j$.
Hence each $b_i=0$. Inclusion-exclusion allows prescribing absences
as well.

At distance three first take $m=6$, so $U,W$ partition $S$. Use
three disjoint swaps exchanging $U$ with $W$ and count the
intersection through $U$. The terms of smaller distance vanish
as above. The only remaining term is $N_S(U,W)$, which must vanish.
For $m=7$ the extra point can be absent or present in both blocks.
Complementing both blocks and interchanging them gives a bijection
between the two cases. Their sum vanishes and two is invertible.
These are all distances for $m\le7$.

## 2. Linear equations on eight points

Put $f=17a-\mathbf1$. Its sums over the extensions of any 15-set and
over the 16-subsets of any 17-set vanish over the integers. The latter
uses complement closure. Use
$G_S(U,W)=\sum_X f(X\cup U)f(X\cup W)$ with the same range as above.
The diagonal count gives

$$
 G_S(U,W)=17^2 N_S(U,W)-\binom{32-m}{16-r}.
$$

Thus $G_S=0$ modulo five for $m\le7$. Fix $m=8$ from here on.
Deleting a common point of $U,W$ and summing the cases that the point
is present or absent gives the entry on seven points, zero modulo
five. Write $h(P,Q)=G_S(P,Q)$ for disjoint equal-sized subsets.
With $C=U\cap W$ we have

$$
 G_S(U,W)=(-1)^{|C|}h(U\setminus C,W\setminus C)\pmod5.
$$

We use $h(\varnothing,\varnothing)=1$, $h(\{x\},\{y\})=1$ for $x\ne y$,
and $h(P,Q)=4z_S(P,Q)-1$ for disjoint pairs. These follow from
the diagonal, distance one and $\binom{24}{j}\equiv(-1)^j\bmod5$
for $0\le j\le24$, by expanding $(1+u)^{25}$ over the field.

For disjoint $I,J$ with $|I|=r+1$, $|J|=r$ the equations for $f$
give

$$
 \sum_{x\in I}G_S(I\setminus\{x\},J)
         =\sum_{y\in S\setminus J} G_S(I,J\cup\{y\}).
$$

Indeed for $|X|=16-r$ outside $S$, sum $f$ over the immediate
subsets of $X\cup I$ and multiply by $f(X\cup J)$. Move the
deletions from $X$ to the right, sum over $X$, and regroup them
by the remaining outside set $Y$. The extension equation at
$Y\cup J$ turns the outside additions into minus the inside
additions. This proves the identity. Removing common points gives

$$
 \sum_{y\in S\setminus(I\cup J)} h(I,J\cup\{y\})
            =2\sum_{x\in I} h(I\setminus\{x\},J).                \tag{1}
$$

For $r=1$ these are the 168 equations

$$
 \sum_{d\in S\setminus\{a,b,c\}} z_S(\{a,b\},\{c,d\})=1
                      \qquad(a,b,c\text{ distinct}).            \tag{2}
$$

For $r=2$, fix $I$ and solve for the ten entries with a disjoint
triple. The ten-by-ten inclusion matrix of pairs against triples
on the other five points is invertible modulo five, as checked by
elimination in the verifier. For $r=3$ each left side has just one
entry. We check all ways of obtaining the same entries in this
reconstruction.

There is one more family of tests. For every perfect matching $M$
of $S$, let $v_M$ be its signed transversal vector on the 70 four-sets
of $S$. Then

$$
                  G_S v_M \text{ is constant modulo five}       \tag{3}
$$

on that layer. In fact the entry at $U$ is the pairing of the function
$X\mapsto f(X\cup U)$ with $\Delta_M f$ on 12-subsets of the other
24 points. The latter is an integral null design and hence an integer
combination of signed transversal vectors there by
[integral generation](INTERSECTION_GCD.md#2-null-designs-and-a-gap-in-the-possible-orders).
Pairing with each such vector applies twelve differences to $f$.
The result is constant as $U$ varies, by exceptionality.

The rank of (2) is 140. After reconstructing $h$ and applying (3)
for all 105 matchings the rank is 153, leaving 57 free entries.
These ranks use exact elimination over $\mathbb F_5$.

## 3. What equality looks like

Each nonzero entry contributes to four of the 168 equations (2).
Hence we need at least 42 such entries. At equality every equation
has a single nonzero term, equal to one. We can therefore use exact
cover. Each possible entry covers four requirements, each consisting
of a pair and a third point. Branch on a remaining requirement,
try every available entry covering it, remove its four requirements
and delete all entries sharing any of them. This counts every
solution exactly once since the requirement has a unique covering
entry. At depth 42 all requirements are covered.

For each of the 70 quadruples count how many of its three splits
are chosen. Let $n_i$ count quadruples with exactly $i$ chosen
splits. The [exact check](verify_eight_residues.py) gives

| $(n_1,n_2,n_3)$ | Passing (2) at weight 42 | Also passing (3) |
|---|---:|---:|
| $(42,0,0)$ | 1,080 | 0 |
| $(30,6,0)$ | 1,680 | 0 |
| $(20,8,2)$ | 2,520 | 0 |
| $(8,8,6)$ | 630 | 0 |
| $(12,12,2)$ | 420 | 0 |
| $(0,0,14)$ | 30 | 30 |

In the last line all three splits on each of 14 quadruples are
selected. Equation (2) then says every triple is in one quadruple.
Conversely all 30 labelled solutions found this way pass the linear
tests. No claim is made that the lower bound is attained by a
Steiner system on 32 points.

## 4. Search above the minimum

The [gap verifier](verify_residue_gap.py) enumerates the solutions
of (2) with between 43 and 54 nonzero entries, up to a preliminary
relabeling, and checks (3). Here are details of the reduction.

For each of the 28 pairs $P$, form the row indexed by the fifteen
pairs $Q$ disjoint from it. This is a weighting of the edges on
the six remaining points. Every vertex has incident weight one
modulo five. The support size of the row is at least three. A row
using only zero and one is a perfect matching, since each vertex
has at most five incident edges. Conversely, three edges covering
the six vertices give a perfect matching of unit weights.

A support of size four is impossible. The degrees would be
$3,1,1,1,1,1$ or $2,2,1,1,1,1$. In the first case all three edges
of the star have weight one. In the second, a degree-two vertex
has a leaf neighbour, forcing its other edge to have zero weight.

Call a row marked if it contains a value outside $\{0,1\}$.
A marked row has excess at least two above the minimum three.
When the total support is $42+s$, the sum of row excesses is $2s$,
since the table is symmetric. Thus there are at most $s$ marked
rows. The only possible entries outside $\{0,1\}$ join two marked
rows. Regard the marked pairs as the edges of a graph on the eight
points. It suffices to try each such graph up to permutation.

* Start with no edges, add one at a time and retain one representative
  of each type. New vertices can be assigned the first available
  labels. Sort vertices by degree and take the least edge list over
  all permutations within equal-degree classes. Isolated vertices
  can be omitted from this ordering. Every graph has a predecessor
  with one fewer edge.
* For a graph with $b$ edges enumerate each row satisfying the
  mark restrictions and the six incident-weight equations. A marked
  row can have excess at most $2(\mathrm{12}-b+1)$ for the stated
  search, reserving two for every other marked row. To generate all rows,
  represent the six vertices in a fixed order. The sum of the
  ten weights on the first five vertices is two modulo five, since
  twice that sum plus the total incident weight at the sixth vertex
  equals five. Choose nine of the ten weights arbitrarily, determine
  the tenth and use the five equations for the first five vertices
  to obtain the missing star. This covers $5^9$ rows.
* Choose a row with fewest remaining options. Branch on each option,
  enforcing the same entry in each remaining row that meets it.
  Rows are sorted by cost. Discard a branch only if some row has
  no option or if even the sum of the individual minimum excesses
  exceeds the remaining budget.
* On every resulting table test all the reduced equations from
  Sections 2 and 3. No table of weight 43 through 54 passes.

There are 3,792 nonempty graph types with at most twelve edges.
For one representative per type, 41,207 tables reach the final test.

| Nonzero entries | 46 | 48 | 49 | 50 | 51 | 52 | 53 | 54 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tables tested | 432 | 2,916 | 72 | 4,131 | 464 | 5,050 | 6,809 | 21,333 |

All other sizes from 43 through 54 have zero tables at this stage.
These counts retain possible repetitions under the stabiliser of the
chosen graph. The graph reduction uses only the symmetry of the necessary equations.
It assumes no point automorphism of $A$.

## 5. Consistency over all eight-sets

There is a further necessary test across different choices of $S$.
Fix disjoint pairs $P,Q$ and a triple $R$ disjoint from them.
Put $D=P\cup Q\cup R$. Then

$$
                    \sum_{x\notin D} z_{D\cup\{x\}}(P,Q)=0
                         \quad\text{in }\mathbb F_5 .           \tag{4}
$$

Indeed each common outside 14-set avoiding $D$ is counted
$32-7-14=11$ times. The underlying count is zero modulo five by
Section 1.

The [overlap verifier](verify_residue_overlap.py) constructs a solution
of (1)–(4) on all of $V$ by the following extra choices for the
**residue tables only**. Make the three splits of a quadruple
$U=P\cup Q$ have the same value and let it depend only on the
unordered division $\{U,S\setminus U\}$. Partition the 32 points
into two halves, each containing four cells of size four. Impose
invariance under exchanging halves, permuting cells in each half
and permuting points in each cell. Each orbit of a division is
specified by the two multiplicities in each cell, up to these
permutations and exchanging the two sides of the division.

There are 59 orbits of eight-sets and 303 variables. For each orbit
representative impose the linear tests on all its entries. Then for
each orbit representative of seven-sets impose (4) for all choices
of the four points inside it. The ranks are 229 before (4) and 278
after it. The program sets free variables to zero and solves by
elimination. It checks every local test and every sum (4) on the
representatives, and checks the total orbit sizes. The support
sizes in this example range from 66 to 210. Thus a table with
66 nonzero entries passes the tests. The smallest possible weight
strictly above 42 is only bounded here between 55 and 66.

### Separate modular weights on the common 14-sets

For a fixed $P,Q$, view $z_{P\cup Q\cup T}(P,Q)$ as a function $w(T)$
on the four-sets of the 28 other points. Equation (4) says its sums
over the extensions of any triple vanish. Therefore $w$ is a linear
combination modulo five of signed transversal vectors on four pairs
of points. The proof by deleting one point in
[the generation argument](INTERSECTION_GCD.md#2-null-designs-and-a-gap-in-the-possible-orders)
works over this field at all levels $r\le4$. At the boundary of
fewer than $2r$ points, sum the extension equations to obtain the
zero sums through smaller sets, dividing only by integers at most
four. Inclusion-exclusion for the sets disjoint from any given
$r$-set then gives its value zero, since there is no disjoint
$r$-set.

For each four-pair vector extend its transversals by the same
ten of the 20 unused points. Put their signed weights on the
resulting 14-sets. The weights through every set of size below
four sum to zero, by cancellation on a free pair. Through a
four-set the sum equals the original vector. Average these weights
with their complements in the 28 points, using the inverse of two
modulo five. The four-set sums are unchanged since reversing
all four choices preserves the sign. By complement symmetry the
same sums hold when avoiding the four-set, as required in the
definition of $z$.

These weights can be chosen separately for every $P,Q$. There
is no requirement in this construction that a weight be the
product of the two relevant entries of a single binary indicator
$a$. That additional restriction is a possible source of a
stronger test.

## Reproduction and status

Use Python 3.10+ and NumPy with assertions enabled in this repository.

    python -B verify_eight_residues.py
    python -B verify_residue_gap.py
    python -B verify_residue_overlap.py

All ranks and constraints use integer operations modulo five.
The gap search can take several minutes. No time or solution limit
is used. No existence of an exceptional system or full colouring
is deduced.

OpenAI GPT-6 (Codex) developed the arguments, implemented the finite
checks and ran them under José Bernabeu Navarrete's direction.
The work has not been independently reviewed or formalised in Lean.
No priority claim is made.
