# Separation of Steiner systems and bicoloured components in Erdős 835

José Bernabeu Navarrete · 21 December 2026 · Partial result for review

## Statement

Erdős asks whether for some integer k>2 one can colour the k-subsets of
a 2k-set with k+1 colours so that the k-subsets of each (k+1)-set use
every colour. Equivalently, two k-sets differing by one exchange must
have different colours. The k+1 extensions of every (k−1)-set must then
have distinct colours. Thus each colour is an S(k−1,k,2k), a collection
in which each (k−1)-set occurs in exactly one block.

**Separation theorem.** For even k≥16, let S and S' be distinct
S(k−1,k,2k) systems on the same points, possibly overlapping. Then

    |S △ S'| ≥ (17/8) 2^k.

Furthermore, along any sequence of such pairs with k tending to infinity,
the lower limit of |S △ S'| / 2^k is at least 5/2.

**Colouring consequence.** In a hypothetical colouring, fix any two
colours. In the graph on these two classes, with adjacency by one exchange,
every connected component has at least (17/8) 2^k vertices. Indeed, interchanging
the two colours on just that component preserves properness. The old and
new first colour classes differ on exactly the component. Each vertex has
degree k here, one opposite-coloured neighbour for each deletion. Thus the
two sides of each component have equal size. At k=16 each component has
at least 139,264 vertices, at least 69,632 of each colour. Since one
colour has binom(32,16)/17 = 35,357,670 blocks, there are at most 507
components for each pair.

This is a restriction on arbitrary colourings, with no symmetry assumption.
It allows a single large component and leaves existence unresolved.

## 1. Trade facts and normalization

A simple trade of weight w here consists of two disjoint families of
w-sets without repeats such that each (w−1)-set occurs equally often on
both sides. Summing these equations over supersets of any smaller set
gives equal counts there too. Hence this is a simple [t]-trade with
t=w−1 in the terminology of Ghorbani, Kamali, Khosrovshahi and Krotov,
[On the volumes and affine types of trades, arXiv:1810.02296v2](https://arxiv.org/pdf/1810.02296v2).
Write U for the union of the sides. The volume is |U|/2. Define

    s = |U|/2^w = volume/2^t.

We use two results from that paper for nonempty trades.

1. If s<2, then U, viewed as binary vectors, contains an affine subspace
   of dimension at least w−1. Indeed, by their Lemmas 2 and 11 (the
   Kasami–Tokura characterization), the minimum support is a w-flat.
   Between minimum and twice minimum, Corollary 25 excludes type B.
   In type A the support is the symmetric difference of two distinct
   intersecting w-flats. A hyperplane of the first parallel to and
   avoiding their proper intersection gives the desired (w−1)-flat.
2. By their Corollary 30, all s in [2,5/2) are in the following
   dimension-independent set, read in increasing order:

       L = {2} ∪ {5/2 − 2^(−j) : j≥2} ∪ {5/2 − 3·2^(−j) : j≥3}.

   Indeed divide each of the two families of volumes by 2^t. We need
   only containment. The first three levels are 2, 17/8 and 9/4.

The two sides S minus S' and S' minus S give such a trade with support
D=S △ S'. We use only links with remaining weight at least four. To take a link,
select blocks containing prescribed
points and erase those points. This preserves the trade equations at
the new weight by adjoining the prescribed points to each test set.

## 2. A strict descent by at most two points

Suppose w≥4 and s≥2 and assume that each (w−1)-face occurs
at most once per side, as holds in every link of D. There is a nonempty link at one or two points
whose normalized size is strictly smaller than s.

Call a point active if it occurs. There are at least 2w active points.
For each deletion from one block there is a block on the opposite side
extending the remaining face by an outside point. These w outside
points are distinct, since two extensions with the same outside point
would share a (w−1)-face on that side.

If more than 2w points are active, some point lies in less than half
of U by averaging, giving the desired link. The same holds for exactly
2w points unless all frequencies are 1/2. In that last case, for each
i there is at most one other active point never seen with i. Indeed fix a
block containing i and extend its w−1 deletions other than i on the other
side. The w−1 new points are distinct, leaving at most one unseen.

Conditioning on a pair multiplies the normalized size by four times
its frequency. If every occurring pair had frequency at least 1/4, summing its
frequency over partners of i would give (w−1)/2 from at least 2w−2
positive terms. Thus exactly one partner is unseen for each i. These
unseen pairs form a perfect matching, and every block is a transversal,
so |U|≤2^w, impossible. A positive pair frequency below 1/4 gives the
required two-point link, proving descent.

## 3. Capacity of one matching and of two nearby matchings

Write C=binom(k,k/2), e=(−1)^(k/2), c=(2^k−eC)/(k+1), B=c+C.
For every even k≥16,

    B < 2^(k−2).

At k=16 this is 15,968 < 16,384. For k≥18 put q=C/2^k. Then
B/2^k ≤ q+(1+q)/(k+1), decreasing as an upper bound because
q(k+2)/q(k)=(k+1)/(k+2). At 18 this bound is 4061/16384 < 1/4.

For a matching M of all 2k points into pairs, let T_M be the family of
transversals and I_M the family of unions of k/2 pairs. For one system S,
write t_M=|S ∩ T_M| and i_M=|S ∩ I_M|. We use the
[matching identity also recorded by Aleznox](https://erdosproblemaday.com/submission/kyjrfw):

    t_M = c + e i_M ≤ B.

To verify it, let A_j be k+1 times the number of blocks of S with j
full pairs minus the number of all k-sets with j full pairs. Sum the
centred extension equations over (k−1)-sets with j full pairs. Deleting a
singleton or a member of a full pair gives

    (k−2j) A_j + 2(j+1) A_{j+1} = 0,    0≤j<k/2.

Hence A_j=(−1)^j binom(k/2,j) A_0 and A_{k/2}=e A_0, as required.

Now let M,M',M'' agree outside four points and realize the three
different pairings on them. We claim

    2 |S ∩ T_M ∩ T_M'| ≤ B.

Indeed t_M+t_M'−t_M'' is twice the intersection count. A set
transversal outside the four points selects two of the four and is
transversal for exactly two pairings. Thus the left side equals
c + e(i_M+i_M'−i_M''). To bound the absolute value of the parenthesis,
fix a union of outside pairs. Choosing zero or four of the special
points contributes at most one in absolute value per outside choice.
Choosing two gives at most two, since the permissible edges on four
points must be disjoint by the Steiner property, and each counts for
just one pairing. The total is at most

    2 binom(k−2,k/2) + 2 binom(k−2,k/2−1) = C.

This proves the claim for either sign of e. Summing the capacities
for S and S' bounds D by 2B on a single transversal family and by
B on the intersection of two such families.

## 4. Lifting a small link

Each system is complement-closed. For a k-set A sum the centred
function (k+1)1_S−1 over k-sets containing any proper subset of A.
The sum vanishes by the extension equations. Inclusion-exclusion over
A gives the function at the complement of A as (−1)^k times its value
at A. Therefore D is complement-closed.

Suppose a link of D at d prescribed points (0≤d≤k−4) has
normalized size below 2 and is nonempty. By Section 1, lifting a flat
back by restoring the d points gives an affine flat F in D of size
2^(k−d−1), taking a subflat if necessary.

Every affine flat of vectors of weight k in 2k coordinates is contained
in T_M for some M. Parametrize the flat by binary variables x and write
coordinate i as a_i·x+b_i modulo two. The constant weight says

    sum_i (−1)^b_i (−1)^(a_i·x) = 0    for every x.

By orthogonality of binary characters, for each slope the two constant
terms occur equally often. Pairing opposite terms of the same slope
gives M. If d>0, the complementary flat is disjoint from F, since the
prescribed points are fixed to one on F. It too lies in D and T_M.

For d=0 or 1 this gives at least 2^(k−1) members of D in T_M,
contrary to 2B<2^(k−1). If d≥2, two of the prescribed points have
partners fixed to zero. Switching their partners gives M' and keeps
both flats transversal. Thus we must have

    2^(k−d) ≤ |D ∩ T_M ∩ T_M'| ≤ B.

This is impossible for d=2 as well.

## 5. Conclusion and iteration

If D has normalized size below 2 we contradict Section 4 with d=0.
At exactly 2, descent produces a forbidden link at d=1 or 2. The next
possible value is 17/8 by Section 1, proving the finite bound.

More generally if r≥1, 2r≤k−4 and B<2^(k−2r), then the first r
levels of L are impossible. Otherwise each descent strictly lowers
the level until the normalized size drops below 2 in at most r steps.
This uses at most 2r prescribed points, contradicting Section 4.
For each fixed r the test eventually holds since q tends to zero by
Stirling's formula. The levels tend to 5/2, proving the lower limit.

## Reproduction and limits

Run python verify_trades.py with assertions enabled. It checks finite
arithmetic and matching identities on actual small designs, independently
testing the design axioms first. The proof above uses the cited trade
classification. Neither the finite experiments nor the theorem establish
existence or impossibility of a full colouring. See RESEARCH.md for
prior work, review notes and the remaining obstruction.
