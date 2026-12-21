# A simultaneous two-point extension test for Erdős 835

This note records an exact reduction for all even k≥4, including colourings
without any nontrivial component cut. It is not a solution of the existence
problem. Bipartition tests in related Steiner extension problems predate
this work, e.g. [Baartmans, Blake and Tonchev (1993)](https://digitalcommons.mtu.edu/math-fp/167/).
See also the [one-point reduction](https://erdosproblemaday.com/report/835).
We make no priority claim for the bipartition idea.

Put n=k−1. On a labelled set V of 2n points suppose the (n−1)-sets
are partitioned into n+2 Steiner systems S(n−2,n−1,2n) with labelled
colours. Call this the seed. Each (n−2)-set has one extension of each
colour. For each n-set U, its n faces of size n−1 have different colours.
Write M(U) for the two colours missing.

Build a graph with vertices (U,a) for a in M(U). Join the two vertices
over U. Also join (U,a) to (W,a) if U and W differ by one exchange.
The seed extends over two prescribed new points to a colouring in
Erdős 835 exactly when this graph is bipartite. If it has h components
and is bipartite, the number of labelled extensions is exactly 2^h.

## Proof

Fix a seed block T and a colour a distinct from its colour. Of the n+1
extensions of T by one point, exactly n−1 contain an a-coloured face.
Indeed for each deletion from T, the remaining (n−2)-set has a unique
extension of colour a, necessarily by a point outside T. Two deletions
cannot use the same point since then two a-faces would be adjacent.
Thus exactly two extensions U,W of T have a missing. This gives one
graph edge of colour a per such T and each vertex has degree n+1.

Choose one side of each bipartite component. On V plus a point x colour
each n-set containing x by the seed colour after removing x. Colour
every other n-set U by the unique a with (U,a) on the chosen side.
Every (n−1)-set now sees every colour once among its extensions.
For one containing x this follows from the seed. For one inside V it
follows from the edge joining the two possible extensions for each
remaining colour. Conversely such a colouring must choose a missing
colour for each U and exactly one end of every edge, so determines
the chosen sides.

Add a second point y. Colour every (n+1)-set through y by its n-set
after removing y, and all others by their complements. For each colour
on the intermediate n-sets, let f be n+2 times its indicator minus one.
The sum through every set of size below n is zero by the extension
equations and double counting. Inclusion-exclusion over U gives

    sum of f(W) over n-sets W disjoint from U = (−1)^n f(U) = −f(U).

There are n+1 such W, so the colour occurs among them once if absent
at U, zero times otherwise. Thus disjoint n-sets have different colours.
This is exactly what is needed for adjacent blocks across the two
halves of the doubled colouring. Adjacencies within either half are
already proper. Conversely every final colouring is complement-invariant
by the same centred inclusion-exclusion calculation with k even on 2k
points. Restricting successively through y and x recovers the intermediate
colouring and seed. This also proves the count for a fixed seed.

## A necessary size test

For k≥16 assume the simultaneous graph is bipartite. Keep only the
vertices and edges of one colour a, omitting the edges that join two
different colours. Every connected component of this single-colour
graph has at least (17/16) 2^k vertices, conditional on the
[separation theorem in this project](TRADES.md).

Indeed flip just that component for a. This need not preserve a partition,
but it preserves all extension equations of the individual intermediate
system of colour a. The same doubling argument works for its indicator
alone. The two resulting Steiner systems on 2k points have symmetric
difference exactly twice the component size, proving the bound.
A simultaneous component contains vertices from at least two colours.

## Small test and obstruction

Run python extension_graph.py. At k=4 the seed is the round-robin
factorization of the complete graph on 6 vertices. The five individual
layers are bipartite, but the joint graph has an odd cycle of length
seven. In particular testing colours separately can miss an obstruction.
At k=2 the program also checks the elementary boundary case with a
single empty seed block, outside the stated theorem.

To settle the problem negatively by this route one must rule out every
bipartite seed graph at every remaining k. The test takes a seed as input.
It does not produce one, nor show why an odd cycle must always occur.
