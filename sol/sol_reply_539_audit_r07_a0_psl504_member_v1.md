# Verdict

`PSL504_MEMBER_CORE_PASS_PAYLOAD_REPAIR`

The exact current inputs give a sound, independently reconstructed quotient
result

```text
PSL504_FLOOR_MEMBER
```

of rank 505.  This is only membership in the projected PSL(2,8) correction
image.  The durable Task538 output does **not** contain the coefficient/DAG
payload needed to construct a literal correction, so it is not presently
sufficient, without rerunning and capturing new data, to construct a Q0
correction or the ensuing order-2,916 residual.

## F1. Convention and finite model

Both implementations use the required zero-based convention

```text
pmul(a,b)[i] = b[a[i]].
```

The producer validates the two full degree-36 permutations before restricting
to points 1 through 9.  Its right-BFS and the checker's independently ordered
left/stack enumeration both obtain 504 elements.  With `a=q01`, `c=q02`, and
`b=(c*a)^-1`, both check `a*b*c=1`.  This is exactly the first-orbit quotient
and PB3 marking in v437.

The six tags, in storage order, are exactly

```text
fxy(x,y), fxz(x,x^-1 y^-1), fyz(y,x^-1 y^-1),
fux(y^-1 x^-1,x), fxy(x,y), fuy(y^-1 x^-1,y).
```

Positive Fox letters are recorded at the old left prefix and negative letters
at the new prefix after multiplying by the inverse.  The `a` component is
then sent to

```text
e_zaug - (h*a)e_b - (h*a*b)e_c,
```

while the source `y` component is the regular `e_c` component.  Thus each tag
has `1+504+504=1009` coordinates and the combined occurrence ambient has
`6*1009+2=6056` coordinates.

All 44 current relators contain only `x^+-1,y^+-1`, are divisible by 18 in
both exponent sums, and relator 44 is the registered empty row.  The stored
roster digest is
`7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8`.
The normalized coordinates are formed by integer division by 18 followed by
reduction modulo 3.  They are fixed by all actors and copied to physical
coordinates 2018 and 2019.  In particular, the first two normalized seed
pairs are `(1,0)` and `(2,2)` modulo 3; they are not folded into the Fox
relation-module bound.

For each of the four letters `x,x^-1,y,y^-1`, one source letter is passed
through all six substitutions.  Both regular coordinates in each tag are
left-translated by that tag's substituted image, while `zaug` and the two N
coordinates are fixed.  Hence the action is correlated, not six independent
translations.

The aggregation is also exact:

```text
H1 = J_fxy - left(g_yz) J_fxz + left(g_yz) J_fyz,
H2 = -left(g_uy*g_xy^-1) J_fux
     -left(g_uy)          J_fxy
     +left(g_uy)          J_fuy.
```

Both programs independently check all 44 occurrence identities, both base
hexagon identities, and all 44 identities between this aggregation and the
direct `physical(g760*r_i)-physical(g760)` calculation.  The code does not
literally generate and test the two complete PB3 relation-boundary rows; it
checks `abc=1` and hard-codes the displayed normal map.  Static comparison
with v437 discharges that map for these exact sources, but the omitted
executable boundary-row gate is a packaging defect.

All arithmetic used in the result is genuinely over F3.  Sparse operations
reduce after every addition.  Dense elimination converts `uint8` rows to
`int16` before subtraction; coefficients and entries are at most 2, so no
overflow is possible.  Signed aggregation first converts operands to Python
integers.  Scaling a normalized row reaches at most 4 before `% 3`.  The actor
is a coordinate permutation.  I found no unsigned-underflow or ordinary
integer-arithmetic leak.

## F2. Exhaustion and core MEMBER

Every rank-raising seed is normalized and enqueued once.  Every rank-raising
actor child is likewise normalized and enqueued once, and the loop ends only
when that queue is empty.  There is no depth, word-length, state, attempt, or
time cutoff.  The observed accounting is

```text
seed rank                         21
action rises                     484
exhausted combined rank          505
action attempts             4 * 505 = 2020
total insertion attempts     44 + 2020 = 2064
physical image rank                407
target remainder nonzeros            0
target remainder digest
  4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
```

Thus all 505 retained rows were processed under all four actors.  Rank 505 is
below the safe combined bound 507; 2,020 is the exact action-attempt count,
not a truncation threshold.  Queue emptiness therefore proves invariant-span
exhaustion.

The checker imports neither the producer nor a new shared helper.  It changes
the group traversal, multiplication side/order used during enumeration,
actor order, and pivot direction, and reconstructs the group, six rows,
closure, aggregation, target, and all 44 direct identities.  Its numerical
terminal agrees in every reported core field.  Although much low-level
formula structure is necessarily parallel, this is independent enough for
the bounded core membership result.  It does not independently check the
producer's positive certificate.

Consequently the exact current quotient statement is cross-checked
`PSL504_FLOOR_MEMBER`, with `verified=false`.  It has no converse upstairs.

## F3. Positive payload

The producer's newly captured JSON body contains

```text
member_coefficients nonzero terms     269
image_expressions nodes               407
basis_expressions nodes               505
```

I adversarially checked its references.  Every member coefficient names an
image node; every image term names a retained occurrence-basis node; every
seed leaf is in `1..44`; every action edge names an existing basis node and
one of `-2,-1,1,2`; and every scalar is 1 or 2.  A dependency elimination
resolves all 505 basis nodes (no missing reference, self-edge, or cycle).
Composing `member_coefficients` with `image_expressions` leaves 278 nonzero
occurrence-basis roots.  The implementation of `Echelon.add` scales the
symbolic expression exactly when it scales its row and subtracts an older
expression exactly when eliminating that row.  The image echelon does the
same.  Therefore the captured three-level object is an acyclic algebraic
recipe in principle; I found no internal DAG-direction defect.

That does not validate the delivered payload:

1. The designated Luna reply persists none of the 269 coefficients, 407
   image expressions, or 505 basis expressions.  Repository search finds
   their field names only in the producer source.  There is no result JSON,
   certificate path/hash, literal correction, or Q0 residual in Task538's
   durable output.
2. The independent checker neither accepts nor replays a producer result.  It
   recomputes only the core rank and membership, so `replayable:true` is not
   independently certified.
3. Luna's phrase "407 image-basis coefficients" is imprecise: there are 407
   image-basis expression nodes but only 269 nonzero target coefficients.

Accordingly, `replayable:true` is defensible as a property of the captured
JSON together with the frozen roster and actor semantics, but it is false if
read as a claim that the current Task538 deliverable contains a replayable
certificate.  Repair requires persisting that JSON (or a smaller composed
DAG), pinning it by hash, independently replaying the projected equation, and
then materializing/evaluating the literal normal product in Q0.  The audit's
temporary capture is not a replacement for such a deliverable.

Answer to Task539 item 5: **No.**  Task538 as handed to this audit is not
sufficient, without a rerun and new capture, to construct the literal Q0
correction and hence is not sufficient to compute the order-2,916 residual.

## F4. Preconditions and mutation gates

The current files themselves have the expected hashes, and the Task537 reply
really has verdict `PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR`.  Thus the
load-bearing descent premise is true for this audited run.

The executable gates do not establish that premise robustly:

- The producer pins only the words JSON, GAP data, and coarse-convention file.
  It merely records dynamic hashes for Fable, v436, and v437.
- For Task537 it checks only `is_file()`.  It does not pin the accepted hash or
  inspect the verdict/content, yet sets `descent_precondition=true`.
- The checker merely computes dynamic hashes for all seven dependencies and
  also sets the descent flag without checking Task537's content.
- Neither file contains the requested mutation suite.  In particular, the
  checker accepts no producer claim/certificate to mutate, so it cannot test
  mutations of claimed group/rank, target, actor, dual, or premature queue
  termination as Task538 requested.

The missing synthetic mutation scaffolding does not change the reconstructed
current-input MEMBER.  The missing Task537/content and frozen-hash gates are
load-bearing reproducibility defects; this audit discharges them only for the
exact hashes below.  They, together with the absent durable/replayed positive
payload, prevent the unqualified PASS verdict.

## Reproduction actually performed

After confirming that no other local Python process was running, I ran these
sequentially:

```text
python -u search/d972_r07_a0_psl504_occurrence_floor_v1.py
python -u search/check_d972_r07_a0_psl504_occurrence_floor_v1.py
```

The producer exited successfully.  Its JSON body was captured outside the
repository as UTF-8 without a final LF: 3,799,820 bytes, SHA-256
`0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2`.
The clean checker run exited successfully; its similarly normalized JSON body
is 1,512 bytes, SHA-256
`122e6344dbecb9a6b7009f7cfb099854a5f9a6c966238cd3d6857440ede10cc6`.
Both returned the fields in F2 and terminal `PSL504_FLOOR_MEMBER`.

For completeness, an earlier invocation of the same checker command was
operator-stopped without a terminal when an unrelated Python process started
after it; that discarded attempt supplied no evidence.  The successful clean
run above began only after the host was clear, and the two successful Task538
programs did not overlap.

## Exact audited file ledger

```text
bytes   sha256                                                            path
2518    bc30ccf6e2d629c8d2c79c159360680b998199b73151badff326224ad11ead65  sol/sol_task_539_audit_r07_a0_psl504_member_v1.txt
9007    4671e1f46e5489355b850e7f2c04d73d36d96d7eca1feadde199b56ae273e3d6  sol/proof_r07_a0_psl504_occurrence_floor_v437.md
11015   b331fea766aef5287f52dad25b01b70711b658c54294b5217afe2e1c0d79d002  sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md
6876    b00c91871ba3d35926e72d2ec950fa1f6fd91abbb70676f4443328001dbf25f4  sol/luna_task_538_r07_a0_psl504_occurrence_floor_v1.md
2568    ab8e9541aa7470b9ff9364bed320bb2cb578253e4bcfd66ff4b708b3536ae00c  sol/luna_reply_538_r07_a0_psl504_occurrence_floor_v1.md
18884   101dfc5ef7fa91d0f035200946b17153ff16f4536571bea41afaef1207350abe  search/d972_r07_a0_psl504_occurrence_floor_v1.py
7266    e8428b5642040c4cd6b38886088b050e6bf95284d5191622c8a8f1929a267d36  search/check_d972_r07_a0_psl504_occurrence_floor_v1.py
115928  90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893  scratchpad/a0_paper_words_v1.json
4709    625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba  scratchpad/fuda1_a0_rmax_data.g
12267   d2844ed315b6e7702a841ccd06a210d6f2e90b956161a2c132bf4d9a66daacd8  scratchpad/a0_paper_coarse_v2.py
27097   24ce12d320b56e732f84f97c781f335e8f338af8d3f83dbe33f51131fef471c9  sol/fable_reply_r07_a0_paper_closure_v1.md
6956    8313658565f6cd29d49f8ce910e86f7867674fdbf14693f03414d7f3cb6785ed  sol/proof_r07_a0_seed12_coarse_obstruction_live_bridge_v436.md
```

No A0 COMMON/NONMEMBER, compatible lift, fake, Ihara statement, or Lean
verification follows from this MEMBER result.
