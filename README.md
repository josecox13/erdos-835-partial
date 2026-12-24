**Simultaneous corrections on 32 points** · [Binary consequences](SHARED_CORRECTIONS.md) · [Sharp support gap](SPLIT_GAP.md) · [Local checks](verify_split_gap.py) · [Graph enumeration](verify_split_graphs.py)

For any single system, the number of splits with a nonzero order-14
difference modulo five is zero, 72, or at least 81. After adding the
three split functions for each four-set, the count of such four-sets
is zero, 35, or at least 42. The first gap is sharp for modular changes
preserving the matching equations and residues. Existence of a binary
system remains open here.

**Binary joint indicators at 32 points** · [Orders of differences](BINARY_PAIRS.md) · [Distance bound](CUBE_BOUND.md) · [Exact checks](verify_binary_pairs.py)

For any single system, fixing two disjoint pairs gives a binary function
of the common fourteen points. Modulo five every one of the 107,880
functions requires degree at least eight, at least 93,000 require ten
and at least 18,600 require twelve. For each function, zero is the
unique closest approximation of degree at most six. These bounds leave
the existence question open.

**Free choices on 28 points** · [Sharp threshold and proof](EXTENSION28.md) · [Shared moments](SHARED_LINKS.md) · [Switches on 20 points](SWITCHES20.md) · [Extension check](verify_extension28.py) · [Weights](verify_shared_weights.py) · [Switches](verify_switches20.py)

Any independent choices of locally valid modular tables on the 3,108,105
eight-sets of a fixed 28-set extend to all 32 points. This fails at 29.
The simultaneous linear tests leave at least 177,161,985 free coordinates
over the field of five elements. The residues can also be represented by
compatible first and second moments of signed combinations of quadruple
systems in all 20-point links. A single binary system remains out of reach.

**Testing the factor five** · [Order-five symmetries](FIVE_CYCLES.md) · [Eight-point residues](EIGHT_RESIDUES.md) · [Local checks](verify_eight_residues.py) · [Gap search](verify_residue_gap.py) · [Overlap construction](verify_residue_overlap.py)

A system on 32 points admitting an automorphism of order five cannot
be exceptional in the gcd test. Without assuming any symmetry, each
eight-set in an exceptional system needs exactly 42 nonzero residues
arranged as a Steiner quadruple system, or at least 55. The linear
tests have simultaneous modular solutions on all 10,518,300 eight-sets.
Their realisation by the same blocks remains open.

**Intersections after disjoint swaps** · [The gcd and the factor five](INTERSECTION_GCD.md) · [Three groups of colours](THREE_GROUPS.md) · [Checks](verify_intersection_gcd.py)

For any two S(15,16,32) systems the gcd of their intersection sizes
over all relabellings is either 6 or 30, already attained as a gcd
using only products of disjoint swaps. Some product of at most 14
swaps gives an intersection divisible by 6 but not by 18.
A simultaneous congruence applies to every split of the colours into
three nonempty groups in any full colouring. Existence remains open.

**Moving any 17 points** · [Theorem and proof](POWERS.md) · [Arithmetic and small tests](verify_powers.py)

For any full colouring at k = 16, fix any 15 points. Some cycle of the
other 17 points changes at least 385,579,250 of the 601,080,390 blocks
under every nonidentity power, even after any relabelling of colours.
This uses no prescribed initial blocks. It allows other cycles to be
symmetries and leaves existence open.

**Symmetries of Steiner links** · [Proof and certificates](CENTRES.md) · [Six-colour bounds](SIX_COLOURS.md) · [Direct check](verify_six_witness.py)

For the 13,634 prescribed blocks, the maximum number of compatible
cyclic layers on 19 points is 23. One example reaches 35,394 blocks.
In any full extension, at most 8 links on 20 points (improving 94)
and 1 on 21 points can have a nontrivial symmetry preserving the
central set. At 22 through 32 points that stabiliser is trivial.
A separate example reaches 33,154 blocks with 11 and 12 complete
colours on the two asymmetric links. General existence remains open.

**Asymmetric layers at 19 points** · [Theorem](ASYMMETRIC19.md) · [Certificate](asymmetric19.json) · [Direct check](verify_asymmetric_witness.py) · [Exhaustive search](verify_asymmetric19.py)

The new partial colouring has 16,754 blocks and 1,480 complete faces.
In each of two specified links, if seven colours each miss just one
triple orbit, at most 11 colours can be complete. Both links attain
11 together. The case without that restriction remains open.

**Ternary obstruction verified in Lean** · [Source](Steiner835.lean) · [Literature and short proof](TERNARY_FOLLOWUP.md) · [Portal review of the written proof](https://erdosproblemaday.com/submission/8n2wrv)

Lean 4.19.0 checks the exact transposition identity and the theorem
that three disjoint systems require the Catalan number to be divisible
by three. Run `lean -DwarningAsError=true Steiner835.lean` with Std.
The existence question in Erdős 835 remains open. The literature
note gives another proof using the classical null-design generators.

**Overlapping Steiner links at 20 points** · [Proof and results](OVERLAPS20.md) · [Enumeration](verify_overlaps20.py) · [Fractional certificates](verify_fractional20.py)

For the partial colouring below, at most 94 of the 455 links on
20 points can retain the prescribed translation in a full extension.
Some shift must fail on at least 458,752 blocks. Even five specified
starter rows suffice for this last bound. The three overlaps of the
seven prescribed links do admit simultaneous rational fractional
colourings. Integral extension and the general problem remain open.

**Local Steiner colourings and mixed parities** · [Proof and certificates](LOCAL_PARITIES.md) · [Local verifier](verify_local_parities.py) · [Cyclic search](verify_cyclic_star.py)

A partial colouring of 13,634 blocks gives 1,344 complete faces at
k = 16. In the numerical sign model, any fixed graph of odd colour
pairs can persist on the first 392. Each constant pair must then
occur with each parity at least 70 times on the next 952 faces for
the seven specified layers. The note also gives a sharp bound on
the number of cyclic links avoiding two-colour four-cycles.
Realizing all numerical counts by a full partition remains open.

**Simultaneous face parities** · [Proof for 17 colours](JOINT_PARITY.md) · [Verification](verify_joint_parity.py)

At k = 16, at least 11,315 faces must have at least three odd and
three even pairs at the same time, using the intrinsic signs from
the three-point counts. The conclusion also holds after any fixed
choice of which pair signs to reverse. For two disjoint systems
the lower bound for each parity rises to 27,008,525 faces.
Run `python -B verify_joint_parity.py` with Python 3.10+ and assertions
enabled. This is a necessary condition. Existence remains open here.

**Both parities are necessary** · [Proof for two systems](ODD_FACES.md) · [Verification](verify_odd_faces.py) · [Mixed signs and covers](SIGN_CUTS.md) · [Cut enumeration](verify_sign_cuts.py) · [Simultaneous tests](verify_mixed_signs.py)

For two disjoint Steiner systems and any skew sign matrix, both
parities of the number of negative triangle signs at a face occur
for every even k ≥ 8. At k = 16 each parity occurs at least
13,984,000 times, rising to 17,630,816 for a skew conference matrix.
This excludes constructions requiring six or eight negative signs
at every face. The existence question in Erdős 835 remains open here.

The companion note classifies covers by four balanced cuts and
gives a table passing the covering test at all 496 point pairs
but failing simultaneous assignment on a specified face. Run the
three linked Python scripts with Python 3.10+ and assertions enabled.

**Ternary obstruction and four points** · [Three disjoint systems](SUBMISSION_TERNARY.md) · [Double transpositions](FOUR_POINTS.md) · [Intersection checks](verify_transposition.py) · [Parity checks](verify_four_points.py)

José Bernabeu Navarrete · Partial results for Erdős 835 · 23 December 2026

Three disjoint systems require a digit 2 in the ternary expansion of
k for k > 2. At k = 16, for any two disjoint systems A,D, at least
52,080 of the 107,880 double transpositions of D give an intersection
with A of size 6 modulo 12. The second note gives the exact count
in terms of three-point data and a conditional result on a particular
choice of signs. Neither note resolves existence.

Run `python -B verify_transposition.py` and `python -B verify_four_points.py`
with Python 3.10+ and assertions enabled. Both notes also include
short self-contained checks. OpenAI GPT-6 (Codex) developed the proofs,
drafted these notes and ran the checks under José's direction.
No independent human verification or priority claimed.

**Twenty points** · [Marked links and the obstruction at 21](LINKS20.md) · [Simultaneous extension test](EXTENSION.md)

**Connectivity** · [Multi-colour connectivity and three-colour links](CONNECTIVITY.md) · [Certificate checks](check_connectivity.py)

**Separation** · [Separation and bicoloured components](TRADES.md) · [Verification code](verify_trades.py)

# Point symmetries of a hypothetical 17-colouring of J(32,16)

José Bernabeu Navarrete · Partial result for Erdős problem 835 · AI roles in RESEARCH.md

Does some integer k>2 admit a colouring of the k-subsets of a 2k-set
with k+1 colours such that the k-subsets of each (k+1)-set exhibit
all colours? Equivalently, adjacent sets (differing by one exchange)
must have distinct colours. In particular all extensions of a fixed
(k−1)-set also exhibit every colour exactly once.

**Correction and attribution (21 December 2026).** The original submission
x5xkzf had an erroneous factor 256 in the involution argument. The corrected
argument below uses transversals. The group order list was already obtained
in [earlier work by Nicolas Fernando Martini](https://erdosproblemaday.com/submission/cwgex5).
See also [Aleznox](https://erdosproblemaday.com/submission/qeqmx9) and
[another derivation](https://erdosproblemaday.com/submission/y8p5dn).
We withdraw any suggestion of novelty for this list.

**Theorem.** Suppose k=16 and let G consist of the permutations of the
32 points preserving the colouring up to a global permutation of colours.
Then the action on colours is faithful and

    |G| ∈ {1, 3, 5, 7, 15, 17, 21}.

These are necessary conditions only. We do not include complementation
as a point permutation. Since all colours occur, the induced permutation
is unique and defines a group action. In particular a prime-order element
of order p has F fixed colours with F congruent to 17 modulo p.

## Stable stars

Write r for the number of p-cycles and f=32−pr for the number of fixed
points. Whenever a stable 15-set consists of a cycles and b fixed points,
its extensions identify the colour action with the action on the points
outside it. Thus F=f−b for **every** feasible choice of a,b.

## Involutions

The odd-order conclusion at k=16 is already covered by
[Yi Yu, 2026](https://aixiv.online/abs/2612.00309). Here is a direct
argument to make the proof independent of that preprint.

For p=2 and 1≤r≤14, the feasible numbers a range from max(0,r−8)
to min(r,7), giving conflicting values of F. For r=15 or 16 partition
the points into the transposed pairs, pairing the two fixed points
together if necessary. Every colour occurs on a transversal (one point per pair).
Indeed let n_j count the 16-sets of a given colour containing exactly
j full pairs and N_j the corresponding total. Put A_j=17n_j−N_j.
Counting extensions of 15-sets with j full pairs and using the rainbow
star property yields

    (16−2j) A_j + 2(j+1) A_{j+1} = 0   (0≤j<8).

The coefficients count deletions of a singleton and of a paired point,
respectively. Thus A_j = (−1)^j binom(8,j) A_0 and A_8=A_0.
In particular n_0=n_8+(65536−12870)/17=n_8+3098>0.

Every 16-set has the colour of its complement. Indeed for any colour
write w(B)=17 times its indicator on B minus one. For each proper
subset S of a 16-set A the sum of w(B) over B containing S vanishes
by summing the star equations over 15-sets containing S and dividing by
16−|S|. Inclusion-exclusion over A therefore gives w(Aᶜ)=(−1)^16 w(A).

For r=15 the image of each transversal is adjacent to its complement
(the two fixed points form the exceptional pair), so every colour is
moved, contradicting F=1. For r=16 every transversal maps to its
complement, so every colour is fixed.

For r=16 fix a union of seven pairs. Colour each edge among the 18
remaining points by the colour of its union with that 14-set. Each
vertex sees every colour once, so each colour forms a stable perfect
matching of nine edges. Each needs a fixed edge by parity, but only
nine edges are fixed for 17 disjoint matchings. This excludes involutions.

## Odd prime orders

For p>17 the colours are fixed, yet 16 consecutive points of the cycle
and their translate are adjacent. For each smaller odd prime the star
test gives the following list before the last two exclusions.

| p | r | f | F |
|---|---|---|---|
|3|10|2|2|
|5|6|2|2|
|7|4|4|3|
|11|2|10|6|
|13|2|6|4|
|17|1|15|0|

For clarity, the following loop reproduces the test (verify.py checks
the full table). For each r from 1 to floor(32/p), start with all
F in [0,17] congruent to 17 modulo p. For each a from 0 to r with
0≤15−ap≤f retain only F=f−15+ap.

For p=11 or 13 put h=f/2, respectively 5 or 3. Adjoin one prescribed
p-cycle to every h-subset of the fixed points. These stable sets induce
a proper colouring with at most F=h+1 colours. On any h+2 fixed points
colour each edge by the colour of its relative complement of size h.
Each vertex sees h+1 different colours, making each colour a perfect
matching on an odd number of points, impossible.

All remaining rows have F<17. A nontrivial kernel would contain an
element of prime order, proving faithfulness.

## Combining orders

No remaining p has p² dividing |G|. Otherwise there is a subgroup of
order p² by Sylow theory. In the cyclic case a generator raised to p
would have a multiple of p cycles of length p, contrary to the table.
In the elementary abelian case Burnside's orbit count on points would be

    (32+(p²−1)f)/p²,

nonintegral for each remaining row since 32−f=pr and p does not divide r.

By the Feit–Thompson odd order theorem G is solvable. Hall's theorem
therefore gives a subgroup of order pq for any two distinct prime
divisors. For the pairs (3,17), (5,17), (7,17), (5,7) such a subgroup
is cyclic by Sylow's theorems (the smaller prime does not divide the
larger minus one). An element commuting with the 17-cycle preserves
its support and acts there by a power of that cycle. An element of
smaller prime order would thus fix at least 17 points, contradicting
the table. A 5-element commuting with a 7-element must fix all four
of its fixed points since it preserves that set, also impossible.
The remaining squarefree orders are exactly those in the theorem.

The proof leaves the asymmetric case and the listed nontrivial orders
undecided. No full solution or realization of these orders is claimed.
