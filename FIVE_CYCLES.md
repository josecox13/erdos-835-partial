# An order-five automorphism rules out the factor five

José Bernabeu Navarrete · 24 December 2026 · Partial result for Erdős 835

**Theorem.** Suppose a single system $A=S(15,16,32)$ admits a point
automorphism $g$ of order five. There are 75 products $\tau$ of five
disjoint transpositions, commuting with $g$, for which

$$
                      |A\cap\tau A|\equiv 12\pmod{30}.
$$

If $D$ is a disjoint system preserved by the same $g$, those same 75
permutations satisfy

$$
                      |A\cap\tau D|\equiv 18\pmod{30}.
$$

These are congruences for the entire systems. They imply that $A$
cannot be exceptional in the [intersection gcd test](INTERSECTION_GCD.md).
In particular, for two systems **each** admitting an order-five
automorphism, even if the automorphisms differ, the gcd there is six.
For a pair with just one such system, a factor five would have to
come from the other system.

## 1. Cycle structure for a single system

Write $r$ for the number of cycles of length five and $f=32-5r$ for
the number of fixed points. Suppose $r\le5$. Take $a=\max(0,r-3)$
specified cycles and $t=15-5a$. The unique completion of their union
with any $t$ fixed points must itself be fixed. Thus on the $f$
fixed points there is an $S(t,t+1,f)$, from blocks consisting of
the chosen cycles together with $t+1$ fixed points.

For $r=1,2,3,4,5$ the pairs $(t,f)$ are respectively
$(15,27),(15,22),(15,17),(10,12),(5,7)$. In each case
$t+1<f<2t+2$. This is impossible. In such a system take a block $B$
and an outside point $y$. For each pair $i,j$ of $B$ complete
$(B\setminus\{i,j\})\cup\{y\}$. The new point must lie outside
$B\cup\{y\}$, since otherwise the new block shares $t$ points with
$B$. For fixed $i$, the $t$ choices of $j$ require different new
points since otherwise two completions would also share $t$ points.
This needs $f-t-2\ge t$.

Hence there are six cycles $C_1,\ldots,C_6$ and two fixed points
$x,y$. The argument uses only an automorphism of one class.

## 2. A twofold triple system on six labels

For every triple of cycles the union has 15 points. Its completion
is $x$ or $y$. These give all fixed blocks, since a fixed 16-set
must consist of three cycles and a fixed point. There are 20 of them.
Write $\mathcal T$ for the triples completed by $x$.

Complement closure gives exactly one of each complementary pair
of triples in $\mathcal T$, hence $|\mathcal T|=10$. Fix two cycles
and $x$. The number of blocks through these eleven points is

$$
               \binom{21}{16}/17=1\,197\equiv 2\pmod5.
$$

The nonfixed blocks occur in orbits of size five. At most four
third cycles are possible, so exactly two occur with $x$. Thus
every pair of labels occurs twice in $\mathcal T$ and every label
occurs five times.

## 3. Exchanging two cycles

For labels $i,j$ let $s$ swap them. Then

$$
                         |\mathcal T\cap s\mathcal T|=6 .
$$

Indeed two triples contain both labels, and two contain neither.
On the other four labels draw the edges $ab$ for which $iab$ belongs
to $\mathcal T$. The degrees are $2,2,1,1$, since each pair $ia$
occurs twice, with $ija$ contributing once at two of the vertices.
The graph is a path of length three. An edge $ab$ also occurs with
$j$ precisely when the opposite edge on the four labels is absent
from the path, by complementation of triples. This holds for the
middle edge alone. This adds two common triples, as claimed.

There are five ways to exchange the cycles on the actual points,
using a bijection $C_i\to C_j$ commuting with $g$ and its inverse.
Each gives five disjoint transpositions and fixes all other points.
Thus we obtain $5\binom62=75$ distinct permutations $\tau$.

The intersection $A\cap\tau A$ is $g$-invariant. Its fixed blocks
number $2\cdot6=12$, counting both choices of the fixed point.
If $D$ is disjoint and $g$-invariant, it must make the opposite
choice on every triple of cycles. The fixed blocks of $A\cap\tau D$
then number $20-12=8$. Reduction modulo five, followed by
[divisibility by six](SUBMISSION_TERNARY.md#2-a-signed-count-modulo-three),
gives the claimed residues. The gcd test applied to $A,A$ rules out
the exceptional condition for $A$ itself.

## 4. A consequence for all 17 colours

Suppose an order-five point permutation preserves a full colouring
up to a permutation of colours. At least two colours are fixed since
the number of fixed colours is 17 modulo five. Section 1 applies
to a fixed class, giving six cycles and two fixed points. On the
17 extensions of a union of three cycles the colours are all distinct.
Exactly two extensions are fixed, so exactly two colours are fixed.
The theorem applies to their disjoint systems.

This does not force any automorphism to exist. It also leaves open
the status of each of the fifteen moved colours. For the case without
symmetry see [the eight-point test](EIGHT_RESIDUES.md).

## 5. Extension to prime order at $k=3q+1$

Let $q\ge5$ be prime, $k=3q+1$, and suppose a system
$S(k-1,k,2k)$ has an automorphism of order $q$. There are at most
six cycles of length $q$ because $2k=6q+2$. If there are $r$
such cycles with $1\le r\le5$, taking $a=\max(0,r-3)$ of them
in Section 1 gives $t=(3-a)q$ and $f=(6-r)q+2$ with
$t+1<f<2t+2$. Thus again there are six cycles and two fixed points.

Exactly the same argument gives the triple system in Section 2.
In fact the number of blocks through two cycles and $x$ is

$$
 \frac{\binom{4q+1}{q}}{3q+2}\equiv2\pmod q,
$$

since the coefficient of $u^q$ in $(1+u)^{4q+1}$ reduces to four
using $(1+u)^q=1+u^q$ in the field. The fixed count is at most four.
Section 3 now gives $15q$ exchanges, each swapping $q$ disjoint
pairs, with self-intersection 12 modulo $q$ or intersection eight
modulo $q$ for two disjoint invariant systems. Neither residue is
zero for a prime $q\ge5$.

Again exactly two colours are fixed for an order-$q$ symmetry of a
full colouring, because the number of colours is $3q+2$ and the
star on three cycles has exactly two fixed extensions. At $q=5$
the self-intersection test eliminates a possible common factor of
the gcd. For $q>5$, the same binomial calculation already gives
$B=\binom{6q+2}{3q+1}/(3q+2)\equiv20\bmod q$, so $q$ cannot
divide the gcd by the single-swap sum in the companion note.

## Reproduction

Run [verify_five_cycles.py](verify_five_cycles.py) in Python 3.10+
with assertions enabled. It enumerates the 12 possible labelled
triple systems and checks all 75 swaps on their fixed blocks.
These finite patterns do not supply a full Steiner system.

    python -B verify_five_cycles.py

OpenAI GPT-6 (Codex) developed the proof and ran the checks under
José Bernabeu Navarrete's direction. No independent review, formal
verification or priority is claimed.
