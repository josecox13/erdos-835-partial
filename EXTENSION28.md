# Arbitrary eight-point tables on 28 points, and the first obstruction at 29

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

This concerns the modular residue tests for a possible factor five
in [the intersection gcd](INTERSECTION_GCD.md). It gives an explicit
extension on 32 points without solving a global linear system.

**Theorem.** Choose any 28 points. On **each** of their
$\binom{28}{8}=3\,108\,105$ eight-sets, prescribe any table passing
the local linear tests of [the eight-point note](EIGHT_RESIDUES.md).
These choices can be made independently. They extend simultaneously
to all 32 points, preserving every local test and satisfying all
seven-point overlap equations. The resulting residues also admit
[shared first and second moments](SHARED_LINKS.md) in combinations
of actual Steiner quadruple systems on every 20-point link.

The number 28 is sharp. On 29 points independent choices can fail,
even when **every** prescribed table is one of the minimum-support
Steiner patterns with 42 nonzero entries. We give an exact extension
criterion for each size from 28 through 32.

These are results for linear tests over $\mathbb F_5$. The extension
need not preserve minimum support on newly filled eight-sets. There
is no construction here of a single binary system on 32 points.

## 1. Statement of the equations

The eight slots of a residue consist of two unordered pairs $P,Q$
and four unused points $K$, all disjoint. Write $z(P,Q;K)$ for the
entry on their union. The local equations we use explicitly are

$$
           \sum_{x\in J} z(P,\{c,x\};J-x)=1                    \tag{1}
$$

for any pair $P$, point $c$ and five-set $J$ partitioning the
eight-set. The remaining local tests are affine equations invariant
as a family under relabelling. They are preserved by any combination
of relabelled solutions with coefficients adding to one.

The overlap equations on the full 32-set $V$ are

$$
           \sum_{x\notin P\cup Q\cup T} z(P,Q;T+x)=0             \tag{2}
$$

for any disjoint pairs and triple $T$. We write $T+x$ for adjoining
a point and $J-x$ for removing it.

Let $E\subseteq V$ be the prescribed region, leaving $b=32-|E|$
points outside, with $0\le b\le4$. When $b=4$ no further conditions
on the local solutions in $E$ are needed. When $0\le b\le3$ the
exact additional conditions are

$$
       \sum_{\substack{K\subseteq E\setminus(P\cup Q)\\
                       |K|=4,\ K\supseteq T}} z(P,Q;K)=0,       \tag{3}
$$

for all disjoint $P,Q,T$ in $E$ with $|T|=3-b$.

Necessity follows from (2). For fixed $P,Q$, the sum over four-sets
containing any specified set of at most three points vanishes,
by summing down from triples and dividing only by integers at most
four. In that sum through $T$, exclude all $b$ points outside $E$
by inclusion-exclusion. Each term still fixes at most three points,
proving (3). For $b=0$ this is (2) itself.

## 2. A formula for the extension

Use $(n)_k=n(n-1)\cdots(n-k+1)$, with $(n)_0=1$. Take an eight-set
$S$ containing $k$ points outside $E$. Fix its points in $E$, and
replace the other $k$ by any ordered choice of distinct points of
$E\setminus S$. For each replacement, pull the table on the resulting
eight-set back to $S$. Define the new table on $S$ to be the sum of
all these tables multiplied by

$$
                          c_k=\frac{(-1)^k}{(b)_k}.
$$

The denominators are units since $k\le b\le4$. At $k=0$ the original
table is unchanged. The coefficients add to one because

$$
           (24-b+k)_k\equiv(-1)^k(b)_k\pmod5.
$$

This proves all local equations, including (1). In the case $b=4$
the coefficient is simply $1/k!$ in the field.

### Checking overlaps with a point still available outside

Fix the seven points $P,Q,T$ of (2) and let $k$ of them lie outside
$E$. In the terms where the added point $x$ belongs to $E$, we sum
over distinct replacements of $k+1$ slots in $E$, one slot being
$x$ itself. This sum has coefficient $c_k$. If $k<b$, each of the
$b-k$ possible added points outside $E$ yields the very same sum
with coefficient $c_{k+1}$. They cancel since

$$
                         c_k+(b-k)c_{k+1}=0 .
$$

### Checking the last case

Suppose $k=b$. Now all outside points occur in the seven fixed
positions. There are $7-b$ positions already in $E$, leaving exactly
25 available points of $E$. We must show that summing the residue
over all ordered injections of the $b+1$ remaining slots into those
25 points gives zero. The added point $x$ is one of these free slots
and is unused, meaning it is in the four-set coordinate.

Write $q$ for the number of free slots in the pairs, and
$h=b+1-q$ for the number in the unused four-set. Denote the sum by
$F$, with all fixed labels understood. We have $h\ge1$.

* If $q=0$, then $b\le3$ and the sum is $(b+1)!$ times (3).
* If $b=4$ and $q=1$, all four unused slots are free. Group the
  ordered choices by their five-set. The other three labels form
  a pair and a point. By (1), each five-set contributes $4!$, so
  the sum is $4!\binom{25}{5}=0$ in the field.

In every other case with $q>0$ choose a free slot in one pair.
For each assignment add its entry and the four entries obtained by
swapping this slot with an unused slot. This sum is one by (1).
Now sum over assignments. The right side is $(25)_{b+1}=0$ in the
field. Each swap with one of the $h$ free unused slots contributes
$F$ by a bijection of assignments. Each swap with a fixed unused slot
gives a sum of the same kind with only $q-1$ free pair slots. By
induction on $q$ these latter sums vanish. Thus $(h+1)F=0$, and
$h+1\le4$ in the cases left. This proves (2) and sufficiency.

The same proof works with only (1) as the local test, or with any
additional relabelling-invariant family of affine local equations.
To obtain the link combinations, apply the
[shared-moment theorem](SHARED_LINKS.md) to (1) and (2).

## 3. Sharpness and dimension

Take $|E|=29$ and fix disjoint pairs $P,Q$ in $E$. There are
$\binom{25}4=12\,650$ eight-sets in $E$ containing their union.
On just one of these choose a minimum pattern in which $P\cup Q$
is a block. On all the others choose minimum patterns in which it
is absent. Complete the other eight-sets of $E$ arbitrarily with
minimum patterns.

For explicit choices, label each eight-set by the vectors of
$\mathbb F_2^3$, written as integers $0,\ldots,7$ in binary.
Use the four-sets of vector sum zero as blocks and give all
three splits of each such block value one, all other entries zero.
These are the Steiner patterns from
[the minimum case](EIGHT_RESIDUES.md#3-what-equality-looks-like).
A triple determines its unique fourth point by addition. The
verifier checks the extra local tests directly. Assign the labels
$0,1,2,3$ to $P\cup Q$ for inclusion and $0,1,2,4$ for exclusion.

The left side of (3) for $P,Q$ and $T=\varnothing$ is now one,
so no extension exists. This also prevents arbitrary prescriptions
on any larger region, by retaining those 29 points.

On 28 points each local affine space has dimension $210-153=57$
by the [local rank calculation](verify_eight_residues.py). The map
restricting the simultaneous solution space to those eight-sets is
surjective, with an explicit affine right inverse given in Section 2.
Consequently the simultaneous residue space on 32 points has
dimension **at least** $57\binom{28}8=177\,161\,985$ over
$\mathbb F_5$. In particular any independent choices among the 30
minimum patterns on those 28 points are possible under the linear
tests.

This dimension counts residue assignments. It does not count
Steiner systems. The joint weights supplied by the link result
recover these residues at distance two. The other local linear
tests hold for the residue tables themselves. Realising their
higher-distance reconstructions by the same joint weights is
a separate question.

## Reproduction and status

Use Python 3.10+ and NumPy with assertions enabled.

    python -B verify_extension28.py

The [verifier](verify_extension28.py) checks the scalar identities
for all five values of $b$. For $b=4$ it builds two nonconstant
local solutions, chooses between them as a function of each sorted
eight-set, and evaluates the ordered substitution sums on sample
rows for all 17 placements of outside points among the two pairs
and the triple, up to exchanges. This uses 33,196,569 ordered choices.
It also checks the two minimum patterns used for sharpness and the
violated sum. The proof for arbitrary inputs is in Section 2.

OpenAI GPT-6 (Codex) developed the proof, implemented the checks
and ran them under José Bernabeu Navarrete's direction. The result
has not been independently reviewed or formalised in Lean. No
priority claim is made.
