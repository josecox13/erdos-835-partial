# The gcd of intersections after disjoint swaps

José Bernabeu Navarrete · 24 December 2026 · Partial result for Erdős 835

Let $A,D$ be any two $S(15,16,32)$ on the same points. They can coincide.
Write $I(\pi)=|A\cap\pi D|$ for a point permutation $\pi$, and set

$$
 G(A,D)=\gcd\{I(\pi):\pi^2=1\}.
$$

The identity is included. Each such permutation swaps some number of
disjoint pairs of points. These permutations need not preserve a design.

**Theorem.** $G(A,D)$ is either **6 or 30**. The gcd over *all*
permutations is the same. The value 30 occurs precisely when at least
one of the two systems passes the following test for every perfect
matching of the 32 points. Orient the pairs, take the blocks selecting
one point of each pair, and sum their signs, with a minus sign for
each second endpoint selected. The sum must vanish modulo five.

Moreover some product of at most **14 disjoint transpositions** gives
$I(\pi)\equiv6$ or $12\pmod{18}$. If $A,D$ are disjoint, at least
two swaps are needed. This sharpens the
[divisibility by six](SUBMISSION_TERNARY.md#2-a-signed-count-modulo-three)
at the prime three despite $9\mid |A|$.

We do not know whether either gcd is realised at 32 points.
No existence of a single system, a disjoint pair or a full partition
is asserted. [The companion note](THREE_GROUPS.md) gives simultaneous
consequences for any partition of the colours into three groups.

## 1. Differences and common pairs

On $r$-subsets write $f$ for an integer function. For two distinct
points put

$$
 (\Delta_{xy}f)(T)=f(T\cup\{x\})-f(T\cup\{y\})
$$

on the $(r-1)$-sets of the remaining points. For a matching $M$ use
$\Delta_M$ for the commuting differences over its oriented pairs.
Write $\tau_J$ for the permutation swapping just the pairs in
$J\subseteq M$. For any $f,g$ on the same layer,

$$
 \langle\Delta_M f,\Delta_M g\rangle
 =\sum_{J\subseteq M}(-1)^{|J|}\langle f,\tau_J g\rangle.       \tag{1}
$$

For one pair the sets containing both or neither cancel and the two
other terms give a product of differences. Iterate since the other
swaps commute with this operation. With $2r$ points and $|M|=r$
the output is the signed transversal sum, denoted $s_M(f)$.

**Common matching lemma.** Fix a prime $q$ and an integer $t\ge1$.
If each of $f,g$ has a nonzero $t$-fold difference modulo $q$, then
a single matching of $t$ pairs gives nonzero outputs for both.

Here is a useful stronger description. Call a pair bad for $f$ if
every $t$-fold difference containing the pair vanishes modulo $q$.
Bad pairs, together with equality, form an equivalence relation.
Indeed the tests are the inner products of $f$ with the coefficient
vectors of the squarefree polynomials

$$
 C=X_T\prod_{ab\in M}(X_a-X_b),\quad |M|=t,\quad |T|=r-t,
$$

where $X_T=\prod_{i\in T} X_i$ and $T$ avoids the matching.
For a bad pair $xy$ all test values are unchanged by $(x\,y)$.
To see this, $C-(x\,y)C$ is in the span of tests using $xy$.
When the two points lie in different factors use

$$
 (X_x-X_a)(X_y-X_b)-(X_y-X_a)(X_x-X_b)
       =(X_x-X_y)(X_a-X_b).
$$

If they form one pair the change is twice the original test. If
only one is paired, subtraction gives the factor $X_x-X_y$ with
the old partner either absent or in the monomial, up to sign.
If neither is paired, a nonzero difference has $t+1$ pairs including
$xy$, so expand one other factor. For transitivity, take distinct $x,y,z$
with $xy,yz$ bad. The transposition $xy$ takes every test using $xz$
to a test using $yz$, of value zero.

Each of the two partitions into bad classes is nontrivial. Some
pair crosses both partitions. Otherwise every cross-pair of the
first would be in a single class of the second, forcing the second
to have only one class by connectivity. Take one such common pair
and repeat after contraction at order $t-1$. This proves the lemma.

## 2. Null designs and a gap in the possible orders

Call $f$ a null design if the sum over the extensions of any
$(r-1)$-set is zero over the integers. This property passes to
differences by subtraction. Sums over extensions of any smaller set
also vanish by adding equations and dividing by the multiplicity
*before* reduction. Fixing some points to be present and deleting
them from the sets likewise preserves the property.

We use the integral generation of null designs in this special case.
On $n\ge2r$ points they are integer combinations of the coefficient
vectors of products of $r$ disjoint differences. This is a case of
the [Graver–Jurkat result](TERNARY_FOLLOWUP.md#what-the-literature-search-found).
For a short proof, induct on $n$, with the empty product for $r=0$.
Restrict to the sets containing one point $x$, erase it, and decompose
the restriction by induction. Extend each product by $X_x-X_y$ for
a spare point $y$ and subtract the resulting combination. The remainder
avoids $x$ and is a null design on $n-1$ points. If $n-1<2r$ such a
remainder is zero. Indeed on a ground set of size $m<2r$, if $D$
sums over extensions and $U$ is its transpose between consecutive
layers, counting exchanges gives
$\|Uh\|^2-\|Dh\|^2=(m-2r)\|h\|^2$ on level $r$. Otherwise use
induction again.

Suppose $f$ is a null design on the $k$-subsets of $2k$ points,
nonzero modulo a prime $q$. Let $t$ be the greatest order of a
nonzero difference modulo $q$, allowing order zero. Then

$$
                         k-t=q^a-1\quad(a\ge0).                \tag{2}
$$

Indeed after $t$ contractions a nonzero output on the $d$-sets
of $2d$ points, $d=k-t$, is constant modulo $q$. All one-exchange
differences vanish by maximality. For $1\le j\le d$ the sum through
a $(d-j)$-set forces $\binom{d+j}{j}=0\bmod q$. If a digit of
$d$ in base $q$ is less than $q-1$, take $j$ equal to the power of
$q$ at that position, up to and including the leading digit.
The coefficient of $z^j$ in $(1+z)^{d+j}$ is that digit plus one
modulo $q$, by expanding via $(1+z)^q=1+z^q$ over the field.
This is impossible. The case $d=0$ is allowed.

A useful lower bound on $t$ comes from a link. If $U$ has $i$
points and $f_U$ is the restriction to blocks through $U$ with
$U$ erased, a nonzero pairing modulo $q$ of $f_U$ with any integer
null design on this layer implies $t\ge k-i$. Indeed generation
supplies a nonzero pairing with a product of $k-i$ differences.
This is a difference of $f$ evaluated at $U$.

## 3. The prime three at 32 points

Set $p=k+1=17$ and $B=\binom{32}{16}/17=35\,357\,670$.
Write $a$ for the indicator of $A$ and put $f=pa-\mathbf1$.
It is an integer null design. On fixing any six points $U$, exactly
$\lambda_6=\binom{26}{16}/17=312\,455$ blocks contain $U$, by
counting 15-sets through it. Thus

$$
 \langle f_U,f_U\rangle=p(p-1)\lambda_6\not\equiv0\pmod3.
$$

The previous section gives $t\ge10$. By (2) we have $t=14$ or 16.
The [signed transversal identity](SUBMISSION_TERNARY.md#2-a-signed-count-modulo-three)
gives $s_M(a)^2\equiv B-17B=0\pmod3$ for every perfect matching,
so $t=14$. The same order holds for $a$, since the constant drops
out and 17 is invertible modulo three. This applies to every system
individually.

Use the common matching lemma for $A,D$ at order 14. The resulting
outputs $h,l$ for their indicators are functions on the six pairs of
the remaining four points. They are constant modulo three, say
$u,v$, both nonzero. Their **integer** sums vanish since the first
difference of a system is already a null design. Consequently

$$
 \langle h,l\rangle
 =\langle h-u\mathbf1,l-v\mathbf1\rangle-6uv
 \equiv -6uv\not\equiv0\pmod9 .                                  \tag{3}
$$

Here $u,v$ in the middle expression are arbitrary integer lifts.
By (1) at least one of the $2^{14}$ intersections is nonzero
modulo nine. All are divisible by six by the earlier result, proving
the assertion modulo 18. For disjoint systems the identity gives
zero and a single swap gives $B/31=1\,140\,570$, divisible by 18,
by the [transposition identity](SUBMISSION_TERNARY.md#1-an-exact-identity-for-a-transposition).

## 4. All prime factors of the gcd

Fix a point $x$. We have

$$
             \sum_{y\ne x} I((x\,y))=B+(k-2)I(1).
$$

A common block of $D$ and $A$ remains in $A$ for the $k-1$ swaps
that preserve it. For a block in $D$ outside $A$, exactly one swap
brings it into $A$. If $x$ is inside, use the unique completion
after deleting it. If $x$ is outside, the enlarged $(k+1)$-set
contains a unique $A$-block by complement closure. Therefore $G$
divides

$$
                     B=2\cdot3^2\cdot5\cdot19\cdot23\cdot29\cdot31 .
$$

For any prime $q$ dividing $B$ here, $q\ne17$. There is an exact test

$$
 q\mid G\quad\Longleftrightarrow\quad
 \text{all }s_M(a)=0\bmod q\ \text{ or all }s_M(\mathbf1_D)=0\bmod q .
                                                                    \tag{4}
$$

Indeed if both have a nonzero signed sum, the common matching lemma
at order $16$ gives a matching with both sums nonzero. Their product
is the alternating sum in (1). Conversely, suppose all signed sums
of $a$ vanish. By integral generation, $a$ pairs to zero modulo $q$
with every integer null design, in particular with
$17\mathbf1_{\pi D}-\mathbf1$. Thus $17 I(\pi)-B$ is zero modulo
$q$ for every permutation. Interchange the two systems if necessary.

If $q\in\{19,23,29,31\}$, the only possible $q^a-1\le16$ in (2)
is zero. Both centred systems are nonzero modulo $q$ and therefore
have nonzero full differences. This excludes all four primes.
Section 3 rules out a second factor of three. Since every intersection
is even and divisible by three, only the optional factor five remains.
When present, (4) makes it common to every relabelling. This also
proves equality of the two gcds.

### What the factor five would imply

For an exceptional system $A$, (2) gives order 12 modulo five,
since the only possibilities for the centred indicator are 12 and 16.
For any set $U$ of at most three points and every permutation $\pi$,
the number of common blocks of $A$ and $\pi D$ through $U$ is divisible
by five. Indeed $a_U$ pairs to zero modulo five with every integer
null design on its layer by generation, since $16-|U|>12$.
Pair first with $17a_U-\mathbf1$ to get $16|A_U|=0\bmod5$, and
then with $17(\mathbf1_{\pi D})_U-\mathbf1$.

The order 12 alternative is possible for general integer null designs.
On eight points take the 14 four-sets with binary vector sum zero in
$\mathbb F_2^3$, with indicator $b$. Every triple extends uniquely.
Multiply the coefficient polynomial of $5b-\mathbf1$ by twelve
disjoint differences on 24 new points. The resulting vector is null
because each factor is null on its own points. As a function on
16-sets it reduces modulo five to minus the product of twelve
differences of membership indicators. A thirteenth disjoint difference
annihilates this degree-12 polynomial, and contracting the twelve
chosen pairs gives the nonzero constant $-2^{12}$ modulo five.
Its squared norm is $280\cdot2^{12}$, divisible by five just once.
This example has no claim to be a centred Steiner indicator on
32 points.

## Checks

Run [verify_intersection_gcd.py](verify_intersection_gcd.py) with
Python 3.10+ and assertions enabled, using the repository modules.

    python -B verify_intersection_gcd.py

The script checks the arithmetic, the possible constant residues,
the auxiliary example, and smaller Steiner systems on 8 and 12 points.
For the systems tested, the gcds on the 30 and 5,040 labelled
copies are respectively 2 and 12. In each case the identity and
single swaps already give the full gcd for every labelled partner. The arguments
above do not require enumeration of systems on 32 points.

OpenAI GPT-6 (Codex) developed the proof, wrote the program and ran
the checks under José Bernabeu Navarrete's direction. No independent
review, formal verification or priority is claimed.
