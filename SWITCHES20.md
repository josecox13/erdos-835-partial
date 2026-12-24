# First and second moments of Steiner quadruple systems on 20 points

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

We work over $\mathbb F_5$. A weighted combination of systems assigns
a field element to each system, with total weight one. Its first
moment at a block is the sum of the weights of systems containing
that block. Its second moment at two blocks uses systems containing
both. All combinations below are algebraic. They can have negative
coefficients and have no probability interpretation.

**Local theorem.** On a fixed 20-set $V$ take elements $p_B$ and
$s_{BC}$ for its four-sets $B,C$. They are the first and second
moments of a weighted combination of actual Steiner quadruple systems
$S(3,4,20)$ if and only if

1. $\sum_{B\supset T}p_B=1$ for every triple $T$,
2. $s_{BC}=s_{CB}$ and $s_{BB}=p_B$,
3. $s_{BC}=0$ for distinct $B,C$ sharing three points,
4. $\sum_{B\supset T}s_{BC}=p_C$ for each triple $T$ and four-set $C$.

Moreover a partial table specified through distance two or three
extends whenever these conditions hold on all entries and equations
already fully specified. Here distance is $4-|B\cap C|$. We give
a constructive proof using trades with disjoint sets of affected
blocks. The [application on 32 points](SHARED_LINKS.md) only uses
the extension assertions through distances two and three.

The theorem describes the affine span of the moment vectors. A
partition into systems is a separate question. No classification
of quadruple systems is needed.

## 1. A lemma on arrays on disjoint subsets

Let $r,s\ge0$, let $n\ge2r+2s$ and work over a field of characteristic
zero or greater than $\max(r,s)$. An array $h(A,B)$ is indexed by
ordered disjoint sets of sizes $r,s$ in $[n]$. Suppose that for fixed
$B$ the sums over extensions of any $(r-1)$-set outside $B$ vanish,
and likewise for fixed $A$ in the other coordinate. Omit a condition
when its set size is zero.

**Lemma.** Using the polynomial with coefficient $h(A,B)$ on
$x_A y_B=\prod_{i\in A}x_i\prod_{j\in B}y_j$, the array is a linear
combination of products of $r$ differences $x_i-x_j$ and $s$
differences $y_k-y_l$ with **all indices distinct**.

The products plainly satisfy the conditions. For the converse we
will eliminate the largest nonzero coefficient at each step. Compare
sets of the same size by declaring the set containing the largest
element of the symmetric difference to be larger. Order the terms
first by $B$, then by $A$, using this order in each coordinate.

### The leading sets

Fix a largest nonzero $(A,B)$ and put $C=[n]\setminus(A\cup B)$.
For a set $D$ write $D_t=D\cap[1,t]$, including $D_0=\varnothing$.
We claim that for $0\le t\le u\le n$,

$$
                |B_t|+|A_u\setminus A_t|\le |C_u|.             \tag{1}
$$

We use a simple consequence of the vanishing sums. For one coordinate
of size $m$, the sums over supersets of any proper subset vanish, by
adding equations and dividing by the multiplicity at most $m$ at
each step. Inclusion-exclusion shows that the sum over sets disjoint
from an $m$-set $D$ is $(-1)^m$ times the entry at $D$. This remains
valid after prescribing some elements as present and then deleting
them. The case $m=0$ is immediate.

Fix $B$ and prescribe $A\setminus A_u$ as present. No further point
above $u$ can occur with nonzero coefficient, by the choice of $A$.
The disjoint-set sum just proved supplies another nonzero $(A',B)$
where $A'$ agrees above $u$ and uses $|A_u|$ points from $C_u$ in
the prefix. Now fix $A'$ and prescribe $B\setminus B_t$. No further
point above $t$ is possible since $B$ was the largest second
coordinate anywhere. The same argument supplies $|B_t|$ points
in $[1,t]$ outside $B$ and $A'$. The available places there are
in $A_t$ or in $C_t\setminus A'$. Hence

$$
 |B_t|\le |A_t|+|C_u|-|A_u|,
$$

as required.

### Constructing a term with those leading sets

Scan the points in increasing order and put each point of $C$ on
a stack. Match each point of $A$ to the last available point on
the stack, removing it. Inequality (1) with $t=0$ guarantees success.
There are two kinds of objects, an unmatched point of $C$ or a
matched pair $(a,c)$ with $a\in A$ and $c<a$. Use the largest point
of each object as its label.

For each $t$, the number of objects with label at most $t$ is

$$
         \min_{u\ge t}\bigl(|C_u|-|A_u\setminus A_t|\bigr).
$$

Indeed $|A_t|$ objects have already been paired at the cut. Among
the $|C_t|-|A_t|$ points then on the stack, precisely the minimum
subsequent stack height survive to the end, because removals always
come from the top. Adding the two numbers gives the formula.
Thus each $b\in B$ in increasing order can take a different object
with label below $b$, by (1).

An unused matched pair contributes $x_a-x_c$. A point $b$ taking
a singleton $c$ contributes $y_b-y_c$. A point $b$ taking a matched
pair $c<a<b$ contributes

$$
            (x_a-x_c)(y_b-y_c)-(x_b-x_c)(y_a-y_c).
$$

The repeated-index terms cancel. The largest monomial of this factor
is $x_a y_b$ and its coefficient is one. All factors use disjoint
sets of indices, so the whole product has leading term $x_A y_B$
with coefficient one. Every three-point factor can be written with
an extra unused point $e$ as

$$
 (x_a-x_c)(y_b-y_e)-(x_b-x_c)(y_a-y_e)
                         -(x_a-x_b)(y_c-y_e).
$$

There is a separate spare point for each such factor by $n\ge2r+2s$.
Subtract a multiple of the product to remove the leading coefficient.
The order decreases strictly and all vanishing conditions persist.
This proves the lemma.

When $r=s>0$ and the array is symmetric, symmetrise the generators
by averaging with their transpose when two is invertible. We will
use this for $r=s=2,3,4$ over $\mathbb F_5$.

## 2. Switches in genuine quadruple systems

Here is a seed on labels $0,\ldots,9$. Check that the four triples
of each row entry together cover all 120 triples once.

    0123 0145 0167 0189 0246 0258 0279 0349 0478 0357
    0368 0569 1247 1268 1259 1348 1356 1379 1469 1578
    2345 2489 2378 2369 2567 3467 3589 4568 4579 6789

Replace label $i$ by points $(i,0),(i,1)$. Take every union of two
label pairs. For each seed block choose a parity independently and
take the eight ways of selecting one point per label in that block
with the prescribed sum of bits modulo two. A triple using a label
twice belongs to a unique union of two pairs. Three distinct labels
force the fourth label by the seed, and its bit by the parity.
Thus every choice gives an $S(3,4,20)$.

Take the system with even parity on one specified seed block minus
the system with odd parity there, keeping all other choices fixed.
This has total mass zero. The change to first moments is exactly the
product of the four differences $x_{(i,0)}-x_{(i,1)}$ for its labels.
Relabelling the twenty points allows arbitrary placement. Start with
any one system. The discrepancy from the prescribed $p$ satisfies
the lemma with $(r,s)=(4,0)$ by condition 1, so these changes can
correct all first moments. We retain the resulting second moments
and correct them next.

### Changing two choices at once

For $d=2,3,4$ respectively take the seed block 0123 with 0145,
0478 or 4568. They share $r=4-d$ labels. Take the linear combination

$$
                   D_{00}-D_{01}-D_{10}+D_{11}
$$

of the four systems with those two parities. It has zero total
mass and zero first moments. Its only changes to second moments
are between a lift of the first seed block and a lift of the second.
Indeed all other products of two inclusion indicators depend on
at most one of the two bits and cancel. For a pair of such lifts
the change is the product of their two parity signs.

No changed pair is closer than distance $d$. At that distance
both lifts choose the same point on each shared label. Call the
set of these points $L$. The two copies of each shared sign cancel
in the product. Thus for **each** allowed $L$ the change at distance
$d$, on writing the ordered blocks as $L\cup A,L\cup B$, is

$$
                    F(x)G(y)+F(y)G(x),
$$

where $F,G$ are products of $d$ differences on the two groups of
unshared labels. They use $4d$ distinct points in all. This is
twice the averaged generator in the lemma.

### Isolating one intersection

Keep those $4d$ points fixed. Relabelling the others allows any
choice of shared label pairs there. The coefficient vectors on
the possible intersections $L$ span all the units, as follows.

* For $r=0$ there is only one intersection.
* For $r=1$ the eight remaining points permit all pair indicators
  $v_{ij}=e_i+e_j$. Then $v_{ij}+v_{ik}-v_{jk}=2e_i$.
* For $r=2$ there are twelve remaining points. Write $C(ab\mid cd)$
  for the sum of the four unit vectors on pairs joining $\{a,b\}$
  to $\{c,d\}$. This is precisely the effect for those shared label
  pairs. For distinct $a,b,c,d$,

$$
 C(ac\mid bd)+C(ad\mid bc)-C(ab\mid cd)=2(e_{ab}+e_{cd}).
$$

For any three pairwise disjoint pairs $i,j,k$, combine the three
sums $e_i+e_j,e_i+e_k,e_j+e_k$ as above to isolate $e_i$. Division
by two is valid throughout. This operation controls only the
leading distance and leaves all smaller distances unchanged.

## 3. Completing the moment table

Necessity follows by multiplying the unique-cover equation for
a triple by the indicator of $C$ in each system and using the fact
that two different blocks cannot share a triple. Taking weighted
sums preserves these identities.

For sufficiency, after correcting the first moments the entries at
distances zero and one are already forced. Proceed in order through
$d=2,3,4$, stopping after the last prescribed distance. Fix a
$(4-d)$-set $L$. On disjoint $d$-sets $A,B$ outside $L$ take the
desired second moment minus the current one at $L\cup A,L\cup B$.

For fixed $B$ and any $(d-1)$-set $A'$ disjoint from $L\cup B$,
use condition 4 at $T=L\cup A'$ and $C=L\cup B$. Completing $T$
by a point of $B$ gives a pair at distance $d-1$, already correct.
Every other completion gives distance $d$. Consequently the
discrepancies sum to zero over the extensions of $A'$ outside $L\cup B$.
Symmetry gives the other family of zero sums. The equation used
here is fully specified even for the partial version.

There are $16+d\ge4d$ available points. By the lemma with both
sizes $d$, the symmetric discrepancies are a linear combination
of the generators just isolated at $L$. Apply the corresponding
changes. Other intersections at this distance are unaffected, so
we can correct every $L$ in turn. This proves both the full and
partial assertions.

## Reproduction and status

Run the [finite checks](verify_switches20.py) with Python 3.10+
and assertions enabled.

    python -B verify_switches20.py

The script checks triple coverage, the four-system differences
and the isolation identities. At distances two, three and four
it finds respectively 64, 128 and 256 leading unordered pairs
among the 256 changed pairs. It also checks the stack count at
the points of $B$ in 10,820 small examples with a valid first
pairing. The general spanning statement uses the proof in Section 1.

OpenAI GPT-6 (Codex) developed the proof, implemented the checks
and ran them under José Bernabeu Navarrete's direction. The result
has not been independently reviewed or formalised in Lean. No
priority claim is made.
