# R07 A0: exact finite-roster external-owner cap for the running grade-one merge (v462)

Author: Sol / 2026-09-03

Status: candidate resource/interface theorem for the already sealed Task554
grade-one inputs. It shows that the slow Python merge is a fixed 8,059-row
elimination admitting a small packed external owner; it is not an A0
terminal, an implementation, or a GHA launch. verified=false.

## 1. The sealed finite universe

The authenticated Task554 prepare and four exhausted character blocks have

    old lower ranks:       505, 503, 503, 503       (sum 2,014)
    new block ranks:     1,509, 1,512, 1,512, 1,512 (sum 6,045)
    joint physical offers:                              8,059

The v3/v4 merge visits these rows once in this registered order. It does not
run an unbounded closure in the merge step. Its physical grade width is

\[
 W_1=24,192\ {\rm trits}=6,048\ {\rm packed\ bytes}.        \tag{1.1}
\]

Therefore every insertion-order physical echelon occurring in this merge has

\[
 \operatorname {rank}\le 8,059.                            \tag{1.2}
\]

This is an exact cap from the sealed roster, not a runtime estimate.

## 2. Sixteen-bit ancestry is still lossless

Retain the v455 reduction-pair encoding

\[
 \operatorname {code}(i,a)=2i+(a-1),\qquad a\in\{1,2\}.    \tag{2.1}
\]

For (1.2), the largest possible accepted pivot is 8,058 and hence

\[
 2(8,058)+1=16,117<2^{16}.                                 \tag{2.2}
\]

Thus little-endian uint16 remains lossless. The v455 value rank less than
4096 was a deliberately narrower cap for its later-grade per-character
service; it is not an algebraic limit of (2.1). A grade-one service must pin
rank_cap=8059 (or reject any larger caller) rather than silently reuse the
v455 configuration guard.

## 3. Exact live and durable ceilings

With every offer independent, the physical grade basis occupies at most

\[
 8,059\cdot6,048=48,740,832\ {\rm bytes}.                   \tag{3.1}
\]

There is no synchronized companion in this owner: ordered reduction pairs
are enough to reconstruct each grade DAG node. Even in the pessimistic case
where offer \(j\) uses every earlier pivot, all compact pair payloads together
occupy

\[
 2\sum_{j=0}^{8058}j=8,059\cdot8,058
 =64,939,422\ {\rm bytes}.                                 \tag{3.2}
\]

Adding one 56-byte record header per offer, 8-byte EOF offsets, and one
16-byte lead/opaque-ID record per accepted pivot gives the exact worst-case
grade-owner durable ceiling

\[
 114,324,982\ {\rm bytes}.                                 \tag{3.3}
\]

The lower-first phase is smaller. It has 2,014 offers, packed primary width
2,017 bytes and packed synchronized grade companion width 6,048 bytes.
Its accepted pair of matrices is at most 16,242,910 bytes and its complete
analogous durable ceiling is 20,458,220 bytes. Thus both owners together
have a worst-case durable payload

\[
 134,783,202\ {\rm bytes},                                 \tag{3.4}
\]

before ordinary small manifests and logs. Live bases need not coexist at
their maxima: after all old rows have been reduced, the lower owner can be
closed and freed before the four new blocks are offered to the grade owner.

## 4. The correct finite-roster service mode

The packed arithmetic and transaction rules of v455 apply unchanged, but its
actor-closure final equation does not. This merge owns a fixed finite input
roster. Let \(\ell\) be the final rank of the physical lower owner. The exact
logical-roster and per-owner counters are

\[
 \boxed{
 \begin{aligned}
  \mathit{global\_roster\_cursor}&=8,059,\\
  \mathit{lower\_owner\_offers}&=2,014,\\
  \mathit{grade\_owner\_offers}&=6,045+(2,014-\ell)=8,059-\ell.
 \end{aligned}}                                             \tag{4.1}
\]

Thus the two owners together receive \(10,073-\ell\) transactions; 8,059 is
the adapter-level logical cursor, not the completion counter of either owner.
Logical input IDs are bound in order to the 2,014 old rows followed by the
6,045 block rows. Each old row is sent lower-first and is sent to the grade
owner only when its lower remainder is zero. A checkpoint advances the global
cursor only after this routing is complete and binds both owner prefixes,
their accepted bases and ordered reductions. On resume each service loads its
accepted rows once, the producer regenerates only the next and later
deterministic logical inputs, and no committed offer is re-eliminated. No
origin-count plus four-times-accepted cursor is used here; finite mode instead
uses an authenticated expected schedule/count for each owner.

For the lower owner, the returned companion remainder is exactly the v4
grade_remainder after the same primary reduction coefficients. An accepted
response normalizes primary and companion by the same leading coefficient.
For the grade owner, the response's ordered reductions and accepted packed
row reproduce the existing physical_grade_dag; opaque IDs identify whether
the source is an old connection or a block pivot. Hence this ownership
change alters neither row order, pivot order, member predicate, separating
dual nor literal ancestry.

## 5. Consequence and bounded next implementation

The existing v8 worker can become a grade-one merge backend after exactly two
interface changes, versioned separately:

1. admit the pinned rank cap 8,059 while retaining the checked uint16
   inequality (2.2); and
2. add the finite-roster logical-cursor and per-owner schedule rule (4.1),
   without weakening the actor-closure mode used by later grades.

The production adapter then consumes the already sealed v3 prepare and block
artifacts; it must not rebuild them. An independent checker must regenerate
all 8,059 deterministic logical inputs, verify the lower-first routing, check
each owner's separate offer count and transcript, and compare the terminal
MEMBER coefficients or NONMEMBER dual exactly. A compiler benchmark is needed
before making any wall-time claim, but (3.1)--(3.4) eliminate the former
multi-gigabyte memory concern and the Python per-pivot dispatch overhead.

## 6. Claim boundary

    SEALED GRADE-ONE INPUT ROSTER:        EXACTLY 8,059
    PACKED PHYSICAL BASIS CEILING:       48,740,832 BYTES
    UINT16 REDUCTION CODE:               LOSSLESS (MAX 16,117)
    TOTAL WORST DURABLE OWNER PAYLOAD:   134,783,202 BYTES
    PREPARE / FOUR BLOCKS RECOMPUTED:    NO
    EXTERNAL GRADE-ONE ADAPTER:          NOT YET IMPLEMENTED
    GRADE-ONE MEMBER/NONMEMBER:          NOT DECIDED HERE
    A0 / COMMON / COFINAL / FAKE/IHARA: NOT DECLARED
    verified:                            false

R07_GRADE1_FINITE_ROSTER_EXTERNAL_OWNER_CAP_V462_PAPER_CANDIDATE
