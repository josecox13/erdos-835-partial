# Three groups of colours and intersections modulo 18

José Bernabeu Navarrete · 24 December 2026 · Partial result for Erdős 835

**Theorem.** Suppose a full colouring exists at $k=16$. Partition its
17 colours arbitrarily into three nonempty groups. Let $A_i$ be the
union of the colour classes in group $i$. There exist 14 disjoint
pairs of points $M$ such that, **simultaneously for all nine entries**,

$$
 \sum_{J\subseteq M}(-1)^{|J|}\,|A_i\cap\tau_J A_j|
                     \equiv 12\pmod{18}\qquad(1\le i,j\le3).    \tag{1}
$$

Here $\tau_J$ swaps the pairs of $J$ and fixes everything else.
The individual subsets $J$ witnessing nondivisibility by 18 may depend
on the entry. In particular any two individual colours can be made
the first two groups. For those two colours, **both** residues 6
and 12 modulo 18 occur as alternating sums, using different matchings.

We also obtain a bound using unsigned intersections. For each fixed
colour $a$, one can choose **16 different products of two to fourteen
disjoint swaps** giving linearly independent rows modulo three after
dividing the intersections by six. Section 4 specifies these rows.

This note builds on [the gcd argument](INTERSECTION_GCD.md).
It does not prove or disprove existence.

## 1. The matrix of alternating sums

Take $p=k+1$ an odd prime with $k>2$, and write $B=\binom{2k}{k}/p$.
Assume $3\mid B$. Use $a_i$ for the individual block indicators
of the $p$ colours. Each has zero full signed sums modulo three, and
all intersections of any two relabelled systems are multiples of
six, by [the ternary argument](SUBMISSION_TERNARY.md#2-a-signed-count-modulo-three).

For a matching of $k-2$ oriented pairs let $h_i=\Delta_M a_i$ on
the six pairs of the four remaining points. This is an integer null
design because $k-2\ge1$. Its reduction modulo three is constant.
Indeed if a further difference on two points were nonzero modulo
three, it would have opposite nonzero values on the last two
singletons, yielding a nonzero full signed sum.

Denote the constant by $u_i(M)$. We have $\sum_i u_i(M)=0$ modulo
three. For each product of disjoint swaps $\pi$ define the matrix

$$
             R(\pi)_{ij}=|\operatorname{supp}a_i
                     \cap\pi(\operatorname{supp}a_j)|/6\bmod3 .
$$

Equation (1) and the four-point calculation (3) of
[the companion proof](INTERSECTION_GCD.md) yield the matrix identity

$$
      \sum_{J\subseteq M}(-1)^{|J|} R(\tau_J)=-u(M)u(M)^{\mathsf T}
                    \quad\text{over }\mathbb F_3.              \tag{2}
$$

Indeed the undivided integer sum is $\langle h_i,h_j\rangle$,
congruent to $-6u_i u_j$ modulo nine. Since both are multiples of
six, they agree modulo 18.

## 2. Every nonconstant weighting has a nonzero difference

For a vector $c$ of integer colour weights put $a_c=\sum_i c_i a_i$.
If $c$ is nonconstant modulo three we claim some $(k-2)$-fold
difference of $a_c$ is nonzero modulo three under either condition

* $3\mid B$ and $9\nmid B$, or
* $3\mid B$ and $\lambda_s=\binom{2k-s}{k}/p$ is nonzero modulo
  three for some $0\le s<\min(8,k)$.

In both cases choose $i,j$ with $c_i\ne c_j\bmod3$. In the second
case restrict the functions to the blocks through a fixed $s$-set
and delete that set. The pairing with the restricted null design
$a_i-a_j$ is $(c_i-c_j)\lambda_s$, nonzero modulo three. Generation
as in [Section 2](INTERSECTION_GCD.md#2-null-designs-and-a-gap-in-the-possible-orders)
gives a nonzero $(k-s)$-fold difference. Apply the order gap there
to $p a_c-(\sum_i c_i)\mathbf1$. Its positive orders agree with
those of $a_c$ modulo three. The maximum is at least $k-7$ and
less than $k$ by the full signed sums. The only possible deficit
is two. At $k=16$ use $s=6$ and $\lambda_6=312\,455$.

For the first case set $f=p a_c-(\sum_i c_i)\mathbf1$ and
$g=a_i-a_j$. These integer null designs satisfy
$\langle f,g\rangle=p(c_i-c_j)B$. Suppose all $(k-2)$-fold
differences of $f$ vanish modulo three. For every transposition
$\tau=(x\,y)$ and any integer null design $v$ on this layer,

$$
 \langle f,v\rangle+\langle f,\tau v\rangle
                      =6\langle f_{xy},v_{xy}\rangle.          \tag{3}
$$

Subscripts here mean requiring both points. One proof uses the
integral generators. If $v$ comes from a matching pairing $x$ with
$y$, both sides vanish. Otherwise its two factors using $x,y$
can be oriented as $(X_x-X_b)(X_y-X_d)$ up to an overall sign.
First contract $f$ along the other $k-2$ factors. The resulting
four-point null design takes equal values on opposite pairs, say
$w_{xy},w_{xb},w_{xd}$ with sum zero, by the four vertex equations.
The left side is $4w_{xy}-2w_{xb}-2w_{xd}=6w_{xy}$ as required.

By generation on the restricted layer,
$\langle f_{xy},v_{xy}\rangle=0\bmod3$. Thus relabelling $v$ by a
permutation multiplies its pairing with $f$ by the permutation sign
modulo nine. Fix a matching vector $v_0$ and write
$g=\sum_\rho b_\rho\,\rho v_0$ with integral coefficients by
generation. Equation (3) modulo three with $v_0$ in place of $f$
gives

$$
 0\equiv\langle v_0,g\rangle
   \equiv 2^k\sum_\rho b_\rho\operatorname{sgn}(\rho)\pmod3 .
$$

The first congruence uses the full signed sums. Since the same
sums give $\langle f,v_0\rangle=0\bmod3$, we get

$$
 \langle f,g\rangle\equiv\langle f,v_0\rangle
                  \sum_\rho b_\rho\operatorname{sgn}(\rho)
                         \equiv0\pmod9,
$$

contradicting $9\nmid p(c_i-c_j)B$. This proves the claim.

## 3. A common matching for three functions

Suppose three linear combinations of colour indicators sum to zero
modulo three, and each has a nonzero $(k-2)$-fold difference. We
prove that **one matching works for all three**. The relation among
the three functions is essential to the argument.

After some common contractions let $t\ge1$ remain to be taken.
There are $2t+4$ points left, and the functions are on $(t+2)$-sets.
Maintain that each has a nonzero $t$-fold difference. Each output
after all $t$ differences is constant modulo three, and after
$t-1$ differences the functions on triples are integer null designs
because $k-3\ge1$ contractions have then been taken in total.

For each current function take the partition into bad classes at
order $t$ from the [common matching lemma](INTERSECTION_GCD.md#1-differences-and-common-pairs).
A pair crossing its partition is called good for that function.

### Two classes force equal sizes

Suppose one partition has just two classes. Every nonzero matching
of size $t$ crosses the cut in each pair. Conversely every matching
with $t$ crossing pairs works, since permutations inside either class
preserve every test modulo three and act transitively on the matchings
up to orientations. Take the first $t-1$ pairs of one such matching.
The remaining six points meet both classes.

The resulting function $h$ on triples has constant one-pair
differences modulo three. It therefore takes the form

$$
                 h(S)=C+\sum_{x\in S} b_x\pmod3 .
$$

Indeed the constants for $xy$ add along $xy,yz$ to that for $xz$
by using the same two other points in the three differences.
Thus they are $b_x-b_y$. Subtracting the linear function leaves
equal values on adjacent triples. With $s=\sum_x b_x$, the extension
sum through a pair and the total sum give respectively
$4C+s=0$ and $20C+10s=0$ in the field. Thus $s=C=0$.
The two classes have distinct constant labels, so each now has
three points. Restoring the $t-1$ pairs gives two classes of size
$t+2$.

### Why there is a good pair for all three

Suppose no such pair exists. Label a point by its three class labels.
Two different label triples must differ in exactly two coordinates.
They cannot differ in just one because the functions sum to zero,
so a pair bad for two is bad for all three. By assumption they
cannot differ in all three either.

All coordinates vary. Pick two distinct labels, rename symbols within
each coordinate and reorder the coordinates to get $000,110$.
Choose a label differing from them in the last coordinate. It must
agree with each in one of the first two positions, so after a possible
exchange it is $101$. The only possible further label is $011$,
by comparison with all three. This reasoning allows arbitrary
class labels, with no restriction to a binary alphabet beforehand.

Each partition therefore has exactly two classes. Their equal sizes
force the four multiplicities of $000,110,101,011$ to be equal,
by the three balance equations. At $t=1$ six points cannot split
equally into four. For $t\ge2$ each multiplicity is at least two.
Choose a first pair of types $000,110$ and a disjoint second pair of
types $000,101$. Both cross the first cut, and they extend to $t$
pairs across that balanced cut. The resulting difference of the
first function is nonzero. The other two functions give zero since
each has a bad pair in the matching. This contradicts the zero sum.

We can thus take a good pair for all three. Repeat down to order zero,
proving the simultaneous assertion.

## 4. Consequences for a full colouring

Assume one of the conditions of Section 2. Apply Section 3 to the
three group indicators as follows. Their sum is the constant one, so
replace each by $p$ times that indicator minus its group size.
They now sum to zero and their positive differences are multiplied
by the same unit $p$. Section 2 applies since each group is nonempty
and proper. For the matching obtained, all three group sums of the
$u_i$ are nonzero and add to zero in $\mathbb F_3$, so they are
equal. Summing the corresponding entries of (2) proves (1).

More generally, for any weights $c,d$ independent modulo the constant
vectors, every projective direction occurs among
$(c\cdot u(M),d\cdot u(M))$. To obtain the direction $(1,0)$ apply
Section 3 to the three weightings $c,c+d,c-d$. They sum to zero
modulo three and are all nonconstant. All three values must be
equal and nonzero. This gives $d\cdot u(M)=0$ and $c\cdot u(M)\ne0$.
Change the basis of the two weightings for the other directions.
Choosing two individual colour coordinates gives both equal and
opposite nonzero signs. By (2) this gives both claimed residues.

Finally fix a colour $a$. All rows of $R(\pi)$ have sum zero in
the field since each row before division sums to $B$ and we now
specialise to $k=16$, with $18\mid B$. The rows with index $a$,
as $\pi$ varies over the products of at most 14 disjoint swaps,
span the whole 16-dimensional zero-sum subspace. In fact if a
nonconstant weighting $c$ annihilated all these rows, (2) would
give $u_a(M)(c\cdot u(M))=0$ for every $M$. By Section 2 each
factor is nonzero somewhere, and the two-function common matching
lemma makes them nonzero together. This contradiction proves the
span assertion. For the identity and single swaps the rows vanish,
since $B$, the off-diagonal count $B/31$ for a single swap, and
the remaining diagonal count are all divisible by 18. Hence 16
independent rows can be taken from products of two to fourteen swaps.

## 5. Arithmetic and scope

Among the 162 integers $16\le k\le1000$ with $k+1$ prime, the
earlier ternary theorem excludes 25. Of the 137 others, 37 have
exactly one factor of three in $B$ and 7 more pass the link test
in Section 2. The group congruence applies to these **44 parameters**
under the full colouring hypothesis. These are necessary conditions.
The count of excluded parameters stays at 25. No claim is made for the 93 remaining
parameters by this test.

The [verification program](verify_intersection_gcd.py) checks this
count, the six-point arithmetic, the possible class labels and the
small-design examples. In the $S(5,6,12)$ example it checks all
51,975 four-pair matchings on one system, finding 29,700 nonzero
outputs. It finds both relative signs for each of the 144 disjoint
labelled partners and checks the corresponding alternating sums.
These are tests of individual pairs. The proof for three groups
does not rely on a small example of a full colouring.

    python -B verify_intersection_gcd.py

OpenAI GPT-6 (Codex) developed the proof and ran the checks under
José Bernabeu Navarrete's direction. No independent review, formal
verification or priority is claimed.
