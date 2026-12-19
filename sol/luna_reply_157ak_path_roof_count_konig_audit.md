# Luna audit 157ak: path-roof cardinality and König bypass

## Verdict

The proposed path-roof lemma is correct under its stated hypotheses.  It is a
conditional compactness bypass, not a consequence of a raw power-image count.
The exact terminal ruling is:

```text
PATH_ROOF_COUNT_BYPASS_VALID_CONDITIONALLY
```

No implementation, GAP, git, push, or GHA was used.

## 1. Proof of the path-roof lemma

Assume `A` is an authenticated subset of the same finite roof set `X`, with
`|A|=324`.  For any depth `j` in the cofinal tail,
`|r_j(T_j)|>324=|A|` implies

```text
r_j(T_j) is not a subset of A.
```

Therefore there is a `P` in `T_j` whose roof is outside `A`, so `S_j` is
nonempty.  If `P` is in `S_(j+1)`, its actual truncation `pi_j(P)` is in
`T_j` by the path-validity/prefix hypothesis and

```text
r_j(pi_j(P)) = r_(j+1)(P) notin A.
```

Thus truncation maps `S_(j+1)` into `S_j`.  More generally, a node at any
depth `i` below a sufficiently deep nonempty level is obtained by truncating a
deep outside node, so all earlier levels are nonempty even if the strict
inequality was stated only on an unbounded cofinal subsequence.

Use the actual finite paths as vertices, with these truncations as parent
edges.  Each level is finite, hence each vertex has finitely many children.
The resulting tree has arbitrarily large (indeed, after the first outside
level, every required) height.  König's lemma gives an infinite compatible
branch.  Equality of the roof under every truncation makes the roof of every
vertex on that branch one fixed `x in X\\A`.

Dead prefixes do not invalidate the argument: they simply have no children
and are not on the branch selected by König.  What is essential is that the
tree contains all actual truncations and that deeper vertices retain their
valid prefixes; unrelated terminal witnesses cannot be substituted for this
tree.

## 2. Why `|P_n(X)|>324` is not the path condition

The raw set

```text
P_n(X) = {x^n : x in X}
```

counts powers of every roof element of `X`.  It says nothing about whether a
powered element is the roof of a valid path, extends the current retained
prefix, or has any valid child.  The global image may be large while every
output over a particular prefix is in `A`, fails a typed gate, or has no
compatible reduction.  It can also count outputs from unrelated terminal
objects.

The weakest useful count is the number of **distinct roof values** in the
actual valid output set, not the number of source paths, words, arithmetic rows,
or witnesses.  For each required depth (or each depth of an unbounded cofinal
subsequence), the producer must establish a checked set `Y_j` satisfying

```text
Y_j is a subset of r_j(T_j),
|Y_j| > |A| = 324.
```

Equivalently, it may enumerate `r_j(T_j)` itself and prove its distinct
cardinality exceeds 324.  Duplicated paths with the same roof count once, and
an image-size assertion without lossless canonical roof equality is not enough.

For a fibrewise moving-power strategy, the stronger per-prefix condition is
needed: for every retained valid prefix `P`, some permitted compatible
arithmetic prefix `alpha` must have a set of distinct powered roofs from valid
extensions of `P` of size greater than 324.  A global `Y_j` count does not imply
this per-prefix child condition.

## 3. Gates needed to prove `Y_j subset r_j(T_j)`

Every counted output must be a complete depth-`j` actual path, not merely a
roof permutation or a terminal residual.  The producer/checker must bind and
replay, for every output and every retained prefix:

1. Full typed A.18 data: all five cofaces with the literal pentagon derivative,
   both hexagon residuals, correction/gauge cells, and the relation/syzygy
   conditions.  A single scalar defect or an untyped residual is insufficient.
2. Source/target and loop typing at every object, together with the actual
   reduction maps and their compatibility at each edge.
3. Marking and all already-settled relations, including preservation of the
   chosen generators/marked maps under reduction and powering.
4. Onto/charming (and any required heart/source conditions), rather than only
   a formal solution to the equations.
5. Representative and representative-independence gates, so the roof is the
   value of the certified object and not an artefact of a selected word or
   correction representative.
6. Path-prefix gates: every truncation of the powered candidate is itself a
   valid prefix, and the candidate is attached to the current prefix by the
   actual reduction relation.  Powering a valid terminal object does not imply
   this automatically; the powered path must be re-certified.

The roof operation, multiplication/power convention, and canonical encoding
must also be authenticated, and the checker must independently deduplicate and
count the resulting roof values.  A producer assertion that an output “came
from” a path is not a subset certificate unless these gates and the path data
are replayable.

## 4. Arithmetic labels and normality

Individual arithmetic row labels are not needed for the pigeonhole step.  Once
the following are authenticated, the proof uses only cardinality:

```text
A is a subset of the same finite X,
|A|=324 exactly,
Y_j is a set of distinct elements of X,
|Y_j|>324.
```

No output needs to be identified with a particular arithmetic row, and no
membership list for `A` is needed to infer that some element of `Y_j` lies
outside `A`.  Nevertheless, the scalar 324 must be bound to the actual
arithmetic image in this same roof universe; an unbound producer assertion
that some unrelated set has size 324 is not the lemma's premise.

Normality of `A` is also unnecessary for this cardinality/König argument.  The
inclusion `Y_j not-subset-of A` follows for any subset of `X` of size 324.  A
subgroup or normality assumption becomes relevant only for separate algebraic
operations such as translating an outside source, quotient/coset tests, or
power/norm arguments.  It is not needed to form `S_j` or to apply König.

## 5. Exact compactness and profinite hypotheses

The count alone does not supply the following required structure:

* Each `T_j` must be finite after all correction/representative witnesses are
  quotiented or canonically encoded.  An infinite set of auxiliary words over
  one finite shadow object would destroy finite branching.
* The adjacent truncations must be total actual reductions on valid paths,
  with composable/functorial maps across skipped depths.  Validity and
  outside-ness must be prefix-stable, and the roof equality must be literal in
  one fixed finite `X`, not merely equality up to a changing label or orbit.
* The strict count must hold at every level of a cofinal tail, or at least at
  an unbounded cofinal sequence with the intervening truncation maps available.
  A finite collection of arbitrarily deep but mutually unrelated witnesses is
  not enough.
* To promote the branch to the intended profinite B4 object, the finite
  objects must form a typed inverse system of finite-index (normally isolated,
  normal where the construction requires it) B4 refinements.  Reductions must
  preserve marking, A.18 settlement, charming/onto data, representative
  independence, and all source/object typing.
* The chosen levels must be cofinal in the full isolated refinement poset (or a
  separately proved equivalent cofinal system), not merely a pure-power or
  selected-prime subchain.  The inverse-limit comparison and transition
  surjectivity needed to identify the branch with the intended profinite/common
  field object must be proved independently.

Under those hypotheses König supplies a point of the actual inverse limit with
one fixed outside roof.  Without cofinality it supplies only a branch in the
restricted inverse system; without finite actual path sets it supplies no
compactness conclusion; without roof invariance it supplies no fixed outside
root.

## Final ruling

The proposed correction is a valid conditional bypass of the dead-prefix
problem.  It replaces the invalid raw condition `|P_n(X)|>324` by a distinct
roof-value count over actual, fully certified path outputs.  It does not remove
the typed A.18, path-prefix, finite-branching, or profinite-cofinality gates.

PATH_ROOF_COUNT_BYPASS_VALID_CONDITIONALLY
