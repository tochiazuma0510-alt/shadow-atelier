# Sol 869 -- hostile audit of grade-two Violation materializer v1

## Ruling

**FAIL.**  The bounded seed/actor fixtures run, but the public producer and
checker do not implement the v531/v534 J2 primitive.  Four load-bearing
failures suffice: the lower-zero gate is fabricated, the actor word is
materialized in the wrong composition order, the scalar `Violation` is not
joined to its scalar-scan authority, and the physical owner does not
authenticate or preserve the rank of current `S`.  These are ordinary public
path failures, not helper-name or reporting defects.  `verified=false`.

No production P1/Task554 artifact, GHA, git, credential, workflow, inverse
physical map, full closure, A4, desired MEMBER, fake, or Ihara path was used.

## Exact blockers

### F869-1 -- the 96,776-coordinate zero gate and four projectors do not exist

Producer `reconstruct_source` creates fresh zero arrays
`lower_direct=np.zeros(96776)` and `lower_reduced=np.zeros(96776)`, then tests
those arrays (`search/d972_r07_grade2_violation_materializer_v1.py:1205-1219`).
It never reconstructs either precision-one side from Task554/P1.  The checker
independently repeats the same defect by allocating one zero array
(`search/check_d972_r07_grade2_violation_materializer_v1.py:768-778`).  The
reported counter and zero digests therefore attest to allocated constants,
not to the v531 defect.

Likewise, the producer constructs an already selected character-supported
degree-two row, records `resolution=[0,1,2,3]`, and increments one counter
(`producer:1184-1219,1246-1263`); neither side evaluates and compares the four
projectors or reconstructs their exact 145,152-trit resolution.  The public
launch additionally requires `character == 0` (`producer:1573-1578`; checker
`:913-927`).  Thus it cannot meet the commissioned all-character gate or the
pre-projection lower equality.

Smallest repair: consume the accepted Task554 precision-one origin and every
referenced P1 truncation, form both dense 96,776-coordinate sides and compare
all entries before projection; then execute the fixed four projectors and
check their resolution while retaining the exact selected 36,288-trit bytes.
Bind the actual instruction/origin records needed for v518, including the
direct actor basis root, rather than only their hashes.

### F869-2 -- the nonreversed raw-dual tuple is applied backwards

For a stored path `(t1,t2)`, the raw-dual replay constructs
`q=T_t2^* T_t1^* B^* lambda` (`producer:1081-1103`).  Hence v534/v518 require
the primal row `B T_t1 T_t2 d`, i.e. the callable actor maps must be executed
from the last stored letter to the first.  Instead both materializers loop
over the stored tuple from first to last (`producer:1232-1242`; checker
`:828-840`), producing `B T_t2 T_t1 d`.

The genuine accepted Task712 tables expose the error.  On the bounded seed-2
source and path `(1,2)`, the correct and implemented physical rows differed in
1,501 coordinates:

```text
correct B*T1*T2 packed SHA-256       63a8f0c01693088050ba4751f1898da6bd83663e42e4383dfb907a110f4d8bad
implemented B*T2*T1 packed SHA-256   42275d9aff5f3c678f6a07a02e13a4da81f8883fe22573bc9686eec6937e26e6
```

At separator coordinate 1 the honest scalar was `1` while the implemented
row paired to `0`, so the public producer rejected the honest launch at
`scalar_equality`.  At coordinate 695 both pairings happened to be `2`; the
public producer and checker both exited `0` and accepted the wrong full row.
Thus a scalar collision cannot replace exact row replay.  The permanent
fixture `(1,-1)` is an inverse/commuting pair (its two orders agreed on the
tested vector), and its reversed-edge test merely breaks parent topology; it
is not the required noncommuting reversal control.

Smallest repair: retain the v534 nonreversed tuple but execute its forward
operators in reverse traversal order, and add an ordinary-public-validator
`(1,2)` control that compares the complete row plus a coherently rebuilt
reversed-path mutation.

### F869-3 -- no authenticated scalar-parent join

`validate_violation` checks only a caller-recomputable self-hash and digest
shapes (`producer:1009-1024`; checker `:669-678`).  Neither public path
recomputes or compares `scalar_prefix_digest`.  I replaced it by 64 zeroes,
resealed the `Violation`, and ran both ordinary CLIs; producer and checker
both exited `0` and issued PASS.  The two direct pairings later recompute the
chosen row's scalar, but they do not prove that this was the scalar scan's
first named violation or its complete prefix.

There is also no exact parent dialect that can currently reach J2.  This
implementation accepts only its private 16-row fixture boundary
(`producer:420-521`; checker `:287-307`), requires all branch fields with null
placeholders, and requires a raw chain with `children=[]`.  The v13/v14 scalar
owner emits branch-specific `Violation` keys and a four-child scalar chain;
v14 also has a different schema.  Independently, Task867 concluded
`VERDICT=FAIL` because that scalar parent did not replay general DualPivot
reductions.  Task865/Task867 therefore do not discharge the conditional
parent premise, and the fixture cannot promote it.

Smallest repair: after an accepted scalar-parent successor exists, consume
its exact sealed result/envelope without redialecting it, authenticate the
complete raw-dual/child/pivot roster, and recompute the rolling scalar prefix
through the named v531 origin.  A caller-generated replacement seal must not
be an authority.

### F869-4 -- current-S rank and committed prefix are unauthenticated

The separator is hard-coded to two rows and retains only packed rows plus a
rolling digest; there is no ordered physical-pivot transcript, no increasing
unique/normalized lead check, and no rank proof (`producer:1140-1181`; checker
`:759-765`).  `row_reduce` consequently assumes without checking that every
stored leading scalar is one (`producer:1284-1295`).

I supplied two identical normalized rows: actual rank one, declared rank two.
The public producer and checker both exited `0`, reported `rank 2 -> 3`, and
accepted the pivot, although the actual span rank can only change `1 -> 2`.
Separately, after a normal producer run I changed a byte in the committed
old-S prefix, recomputed the state-row receipt and manifest, and ran the
ordinary checker.  It exited `0`: checker `:895-899` checks only the prefix's
length, not equality with authenticated current `S`.

The three fixed-path `os.replace` calls are also sequential rather than one
atomic state transition (`producer:1337-1345`); the permanent stop is injected
only before any replacement and does not exercise a partial publish.

Smallest repair: accept a general file-backed current-S parent with its
ordered pivot transcript; replay every prior reduction, normalized lead,
rank, generation and head; byte-compare the committed prefix to that parent;
recompute raw and scale-adjusted lambda equalities; and publish through one
atomically switched authenticated HEAD after durable payload preparation.

## What did pass, conditionally

The two files do not import one another.  On their private fixture they
authenticate the selected Task712 table bytes/transposes, replay the raw q
bytes, apply one forward `B`, and recompute both displayed scalar pairings
rather than trusting the supplied scalar.  Packed 36,288- and 48,384-trit
payloads are reopened by the checker.  Those facts do not cure F869-1--4.

The advertised source receipts match:

```text
search/d972_r07_grade2_violation_materializer_v1.py
bytes=98247 LF=1677 CR=0 sha256=d76bbc95cb58496856dfa9ea99bebf7e63b477ed168dab1b6f69d95644a9fc1d

search/check_d972_r07_grade2_violation_materializer_v1.py
bytes=87135 LF=1073 CR=0 sha256=875ca7b385e45117bad190813687bfdda4afaa31bbbb655a68b031cd5000c409
```

External-pycache bounded compile and both selftests exited `0`; the checker
selftest itself only builds/validates parents and does not call
`check_launch` (`checker:1030-1049`).  All attacks above were then taken
through `--violation-step` / `--check-violation-step`.

```text
VERDICT=FAIL
J2_MATERIALIZATION/PIVOT_PRIMITIVE_ACCEPTED=no
ACTUAL_VIOLATION_MATERIALIZED=false
ACTUAL_PHYSICAL_PIVOT_INSERTED=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

`R07_GRADE2_VIOLATION_MATERIALIZER_V1_AUDIT_FAIL`
