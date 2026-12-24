# Shared first and second moments on all 20-point links

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

In an $S(15,16,32)$, fixing twelve points and removing them from
the blocks that contain them produces an $S(3,4,20)$. Call this
the link of the twelve points. A block in a link represents a
16-set on the original ground set.

The [eight-point tests](EIGHT_RESIDUES.md) concern a possible
factor five in the [intersection gcd](INTERSECTION_GCD.md). Their
simultaneous modular example previously used separate weights for
each choice of exchanged pairs. Here we realise its **entire family
of distance-two residue tables** by consistent first and second
moments in all links. All arithmetic is in $\mathbb F_5$.

**Result.** On a 32-set $V$, for each of the
$\binom{32}{12}=225\,792\,840$ twelve-sets $L$ one can choose a
combination of actual $S(3,4,20)$ systems on $V\setminus L$ with
coefficients of sum one, with the following properties.

* The total weight of systems containing a given block is $3=1/17$
  in the field.
* The total weight for two given blocks is the same in every link
  where they are both defined, identifying each block with its
  original 16-set.
* For every eight-set $S$ and disjoint pairs $P,Q$ in $S$, summing
  these joint weights for $X\cup P,X\cup Q$ over all 14-sets $X$
  outside $S$ gives exactly the simultaneous example of
  [Section 5](EIGHT_RESIDUES.md#5-consistency-over-all-eight-sets).

The coefficients are field elements. In particular these are signed
combinations, with no positivity requirement. This shows a limitation
of a test using only those residues and compatibility of first and
second moments on the links.

**Exact criterion.** More generally, prescribe any family of residues
on unordered disjoint pairs $P,Q$ in each eight-set. Ask for the same
shared moments with first moment $3$, imposing two further properties
of the construction at distance two. Complementing both blocks must
preserve their joint weight, and the sums avoiding fewer than four
additional points must vanish. Such a realisation exists **if and
only if** the residues satisfy (1) and (2) below. No invariance under
permutations of the points is required.

## 1. Two identities for the input

For disjoint pairs $P,Q$ and a four-set $K$ disjoint from both,
write $z(P,Q;K)=z_{P\cup Q\cup K}(P,Q)$, with $P,Q$ interchangeable.
Values can depend on the split into pairs. We allow arbitrary labels
on all 32 points. Suppose the following two equations hold.

For each triple $T$ disjoint from $P,Q$, require

$$
             \sum_{x\notin P\cup Q\cup T} z(P,Q;T+x)=0.          \tag{1}
$$

For a pair $P$, a point $c$ and a five-set $J$, all disjoint, require

$$
             \sum_{x\in J} z(P,\{c,x\};J-x)=1.                    \tag{2}
$$

Here $T+x$ adds a point and $J-x$ removes one. These are equations
(4) and (2) of the eight-point note. The published
[example](verify_residue_overlap.py) also satisfies the other
eight-point tests as an abstract table.

**A consequence without any extra symmetry.** Fix $P,c$ as in (2),
put $R=P\cup\{c\}$, and take any four-set $K$ outside $R$. Then

$$
                 \sum_{x\notin R\cup K} z(P,\{c,x\};K)=0.        \tag{3}
$$

To see this, add (2) over the 25 five-sets $J=K+y$ outside $R$.
The right side is zero in the field. For a fixed $x\in K$, the
terms with that $x$ sum to zero by (1), applied with $Q=\{c,x\}$
and $T=K-x$. The terms with $x=y$ are exactly the left side of (3).
This step lets us use a single formula even if different splits
of the same quadruple have different values. In particular it
applies to the [extensions from 28 points](EXTENSION28.md).

## 2. A common formula for all distance-two moments

Give each 16-set weight $p=3$. The seventeen extensions of each
15-set have total weight one. Take the joint weight on the diagonal
to be $p$ and at distance one to be zero. Here the distance between
two 16-sets is the size of either set minus their intersection size.
Put $U=P\cup Q$ and take $X$ of size fourteen disjoint from $U$. Define

$$
               W_X(P,Q)=\sum_{K\in\binom X4} z(P,Q;K).            \tag{4}
$$

Use $W_X(P,Q)$ as the joint weight of $X\cup P,X\cup Q$.
This one formula serves all choices of $X,P,Q$.

For fixed $P,Q$, sums of $z(P,Q;K)$ over $K$ containing any specified
set of size below four outside $U$ vanish by (1). Indeed, sum the
equations through the next size and divide at each step by the
multiplicity, at most four. By inclusion-exclusion, summing over
$K$ avoiding a specified set $Y$ outside $U$ therefore gives
$\sum_{K\in\binom Y4}z(P,Q;K)$, since the four-point sign is positive.
In particular $W_X(P,Q)=W_{V\setminus(X\cup U)}(P,Q)$, as expected
under complementation of the two blocks.

### Recovery of every residue

For $T$ of size $r\le4$ outside $U$, count the ten points added to
$K$ to make $X$. This gives

$$
 \sum_{X\in\binom{V\setminus(U\cup T)}{14}} W_X(P,Q)
   =\binom{24-r}{10}\sum_{K\in\binom{V\setminus(U\cup T)}4} z(P,Q;K).
$$

The last sum is zero for $r<4$ and is $z(P,Q;T)$ for $r=4$ by the
same inclusion-exclusion. Since $\binom{20}{10}=184756\equiv1$
modulo five, the required eight-point weights are recovered
without a scale factor.

### The row sum at a common 14-set

Take any pair $P$ and point $c$ outside $X$ with $c\notin P$.
Put $R=P\cup\{c\}$. Applying (3) and then (2) gives

$$
\begin{aligned}
 \sum_{x\notin X\cup R} W_X(P,\{c,x\})
 &= -\sum_{K\in\binom X4}\ \sum_{x\in X\setminus K}
                               z(P,\{c,x\};K)\\
 &= -\sum_{J\in\binom X5}\ \sum_{x\in J}
                    z(P,\{c,x\};J-x)\\
 &= -\binom{14}{5}=-2002=3=p \quad\text{in }\mathbb F_5 .
\end{aligned}                                                    \tag{5}
$$

In a genuine system the blocks through $X$ would give a perfect
matching of the remaining eighteen points. Equation (5) is the
joint incidence equation for a fixed edge and a third point.

## 3. Gluing the moments

Use the [local theorem and its partial versions](SWITCHES20.md).
For every twelve-set $L$, look at the prescribed entries through
distance two on its link. The distance is unchanged on deleting
$L$. The first moments sum to one on extensions of any triple.
To check each fully prescribed second-moment equation, fix a triple
$H$ and a four-set $C$ in the link and sum over blocks extending $H$,
with $C$ as the second block.

* If $H\subset C$, the diagonal contributes $p$ and all other terms
  are zero.
* If $|H\cap C|=2$, put $X=L\cup(H\cap C)$ and
  $P=C\setminus H$, with $c$ the unique point of $H\setminus C$.
  The two additions from $C\setminus H$ give distance one. The other
  fifteen terms sum to $p$ by (5).
* A smaller intersection leaves unspecified entries.

Thus there exists at least one local combination on every link
with the prescribed values through distance two. Choose one as a
template for each $L$.

Now fix a 13-set $D$. Choose one twelve-set $L_D\subset D$.
Use its template for **all** pairs of 16-sets whose intersection
is exactly $D$. This specifies distance three everywhere.

To see why this works, consider a newly filled equation on an
arbitrary link $L$, so $|H\cap C|=1$. Both original 16-sets in
each term contain $D=L\cup(H\cap C)$. The whole equation also
occurs on the link $L_D$, using the triple $(L\cup H)\setminus L_D$
and the four-set $(L\cup C)\setminus L_D$. All distance-three
terms were taken from this template, and all closer terms already
agree with it. Its equation therefore holds on $L$.

Apply the extension theorem again, now through distance three on
each link. A distance-four pair of 16-sets has intersection of size
twelve and occurs on exactly one link. Thus the remaining choices
cannot conflict. This proves the result.

## 4. Converse for the same moment conditions

Suppose we are given any combinations on the links with total
weight one, shared first and second moments, and uniform first
moments $p=3$. Require the distance-two weights to be invariant
under complementing both 16-sets. Require also that the avoidance
sums in Section 2 vanish for sizes below four. We prove that the
resulting size-four residues must satisfy (1) and (2).

First sum the residues over a fourth avoided point extending a
fixed triple. Each common 14-set avoiding the triple and $P,Q$
appears $32-4-3-14=11$ times. Its contribution after summation
is zero by the assumed vanishing, proving (1).

Fix $P,c$ and write $R=P\cup\{c\}$, as before. Let $a_x(T)$
be the sum of the joint weights for $X\cup P,X\cup\{c,x\}$ over
14-sets $X$ avoiding $R,\{x\}$ and $T$, where $T$ is disjoint from
$R\cup\{x\}$. In particular $a_x(K)=z(P,\{c,x\};K)$ at size four.

For each $X$ outside $R$, the row sum over $x$ outside $R\cup X$
is $p$. This follows in any link of a twelve-set inside $X$ by
extending the 15-set $X\cup\{c\}$ with the other block $X\cup P$
fixed. Adding over $X$ avoiding $T$ as well gives, for $T$ outside $R$,

$
 p\binom{29-|T|}{14}
   =\sum_{x\in T}a_x(T-x)+\sum_{x\notin R\cup T} a_x(T).          \tag{6}
$

For $|T|=4$, the left side vanishes since $\binom{25}{14}=0$
in the field. The first sum also vanishes by assumption, so we
recover (3) directly.

For $|J|=5$ and $x$ outside $R\cup J$, complementation in the
28 points outside $R\cup\{x\}$ identifies the sum avoiding $J$
with the sum containing $J$. Express the latter by
inclusion-exclusion on the missing points. Sizes below four
vanish and size five has a minus sign, giving

$
                 2a_x(J)=\sum_{j\in J}a_x(J-j).
$

Write $b=\sum_{j\in J}a_j(J-j)$. Summing this last identity over
$x$ outside $R\cup J$ gives $-b$ on the right, since (3) for
$K=J-j$ includes one extra term with $x=j$. Hence (6) at $T=J$
reads

$
                3=p\binom{24}{14}=b-b/2=b/2.
$

Thus $b=1$ in the field, exactly (2). Together with the construction
this proves the claimed equivalence.

## 5. Scope and reproduction

Restricting to a fixed 13-set or 14-set also gives signed combinations
of Steiner triple systems on 19 points or perfect matchings on 18
points, respectively. Their first and second moments agree wherever
they are shared. Equality of entire distributions on overlaps has
not been proved.

In particular the value $3$ on each 16-set is incompatible with a
single binary indicator. A different choice of moments giving the
same residues is not excluded. We have not matched the reconstructed
higher-distance counts of the eight-point note, imposed complement
symmetry at distances three and four, or produced a global system
or a colouring. Existence in Erdős 835 remains open here.

Use Python 3.10+ and NumPy with assertions enabled.

    python -B verify_switches20.py
    python -B verify_shared_weights.py

The [weight check](verify_shared_weights.py) checks (3) and the
row-sum calculation symbolically for independent variables. It then
reruns the symmetric modular construction, checks the avoidance
counts for all cell multiplicities
through size four, and checks complementation and (5) on all
$\binom{32}{14}=471\,435\,600$ choices of $X$ up to the stated
symmetry. For each orbit the numbers of further choices in each
cell give the multiplicities in the sums. The existence of the
link combinations is proved above, without enumerating them.

OpenAI GPT-6 (Codex) developed the arguments, implemented the checks
and ran them under José Bernabeu Navarrete's direction. The result
has not been independently reviewed or formalised in Lean. No
priority claim is made.
