# Sol(max) Task624 reply: targeted primal/dual grade-two decision

## Decision

Yes, in the precise result-dependent sense below.  After an independently
accepted fresh residual \(\rho_2\in\mathbf F_3^{48384}\), an exact
counterexample-guided primal/dual algorithm can return either a literal
MEMBER ancestry or a separating functional without first constructing the
four complete primal \(H^{[2]}\) closures or the final Task565 physical
echelon basis.

There is **no uniform speedup theorem**.  A successful NONMEMBER certificate
must still exhaust all finite connection and defect-origin tests, and its
transpose orbits can be as large as the primal source spaces.  A capped run
which does not finish is `UNKNOWN_RESOURCE`, not NONMEMBER.

The mathematical core of current v472 is therefore usable, but the current
file is **PASS_AFTER_REPAIR**, not acceptable verbatim.  Sections 6 and 9
below give the finite load-bearing repairs.  With those repairs, the answer to
Task624 is `TARGETED_DUAL_PAPER_GO`.

No production phase, full closure, target decision, GHA, or git operation was
run in this audit.

## Audited inputs

| input | bytes | SHA-256 |
|---|---:|---|
| Task624 | 2,919 | `8125c8ef84ce4a3d441cbdc99f737ec0d3d41566f0e9cda92890e2e5df648a1f` |
| v451 | 8,050 | `3ec2d1351e16bf0fcde3abe8da346b8765b26c30796ff48e415c46ac51d933b4` |
| v452 | 12,975 | `754c5ae214ee48ad530948feb734a50395386e5bb1d8fe25daf0cedc6c3313c1` |
| v453 | 3,780 | `41390912a33b94d3c185acf022edcd62d1a1dcd077049cb9f172eed89cf37a2e` |
| Task568 reply | 22,018 | `7f2deaf56067f18131a62388b4b82fcd4c7c8fb180d2e750d630c1ac3e771680` |
| Task570 reply | 13,604 | `c7877c6b4c7bb5b6b396e6a40f5f86f5440b6684d84a60541bd6197bc2289318` |
| Task571 reply | 10,659 | `8e8af6cf3c8356318935316f7b72e1382bcaa19b0536e66e8d98df2148a1083b` |
| v471 | 8,819 | `38d271514baf838953b6003f954be60c689771f0fd1c9fec14de1dfc55daf99f` |
| Task565 producer | 145,917 | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |
| candidate v472 | 10,407 | `41a189bd4135b720acf374ceb952b040760c108a8f99eb93b2f9d747c9d8b53d` |

## 1. Exact typed decomposition of \(M_2\)

Let

\[
 k=\mathbf F_3,\qquad P=k^{48384},\qquad L=k^{32260}.
\]

For each source Fourier character \(a\), let

\[
 V_a=k^{36288}
   =k^{6\ \mathrm{tags}\times2\ \mathrm{Fox}\times6\ \mathrm{monomials}
        \times504},
\]

with the registered unsplit coordinate order.  Let \(T_{a,t}:V_a\to V_a\)
be the four exact associated-grade actor maps for
\(t=(x,x^{-1},y,y^{-1})\).  For each of the exactly
\(44+4(8059)=32280\) v451 defects \(\delta_o\), its lower-zero pure
degree-two character slice is \(d_{a,o}\in V_a\).  Put

\[
 H_a=\operatorname{span}\{T_{a,w}d_{a,o}:w\in F(x,y),\ 0\le o<32280\}.
 \tag{1}
\]

To remove an ambiguity in v472, define the physical map as an actual linear
map.  If \(\iota_a:V_a\to\bigoplus_bV_b\) is character-slot injection and
\(\operatorname{Agg}_2\) is the complete degree-two occurrence/PB3/physical
aggregation, then

\[
 B_a:=\operatorname{Agg}_2\circ\iota_a:V_a\longrightarrow P. \tag{2}
\]

The lower-zero assertion is a prerequisite for using (2), not a nonlinear
part of its type.  Thus all six occurrence contributions, prefixes, signs,
two Fox components, six monomials, and 504 positions remain coupled.

Now let \(E=k^{8059}\), with ordered basis \(e_i\).  The precision-two lift
and physical aggregation of the \(i\)-th v451 \(B_1\) row give linear maps

\[
 \ell:E\to L,\qquad g:E\to P,
 \quad e_i\longmapsto(\ell_i,g_i).                 \tag{3}
\]

Run the registered lower-first echelon only in the order \(i=0,\ldots,8058\).
For each accepted lower pivot \(j\), define its coefficient vector
\(u_j\in E\) recursively.  If offer \(i\) reduces against earlier accepted
pivots \(p<j\) with ordered coefficients \(q_{ip}\), is accepted as the next
pivot \(j\), and has normalizing scale \(\sigma_i\in\{1,2\}\), then

\[
 u_j=\sigma_i\left(e_i-\sum_{p<j}q_{ip}u_p\right). \tag{4}
\]

Consequently the stored lower row and its stored grade companion are exactly
\(\ell(u_j)\) and \(g(u_j)\).  If the lower remainder is zero, put

\[
 k_i=e_i-\sum_pq_{ip}u_p\in\ker\ell,
 \qquad c_i=g(k_i).                                \tag{5}
\]

The \(k_i\) from dependent offers form a basis of \(\ker\ell\): each has
coefficient one at its new offer index, ordered elimination spans every
relation, and their number is \(8059-\operatorname{rank}\ell\).  Hence the
canonical connection list \(\mathcal C=(c_i)\) satisfies

\[
 \operatorname{span}\mathcal C=g(\ker\ell).       \tag{6}
\]

Equations (4)--(6) prove, rather than merely declare, why every lower
reduction coefficient and every accepted-pivot scale is load-bearing.

### Proposition 1 (actual Task565 image)

The canonical grade-two correction image is

\[
 M_2=\operatorname{span}\mathcal C
       +\sum_{a\in\widehat{C_2^2}}B_a(H_a)\subseteq P.             \tag{7}
\]

**Proof.**  Task565 lines 2474--2524 perform (4)--(5); the dependent lower
offers are exactly the induced connection rows.  Lines 2525--2546 insert the
physical images of bases of the four orbit closures (1).  Gaussian
normalization and insertion order change bases but not spans.  Equations
(1), (2), and (6) therefore give exactly (7).  Conversely every generator
in (7) occurs in one of those two Task565 phases.  \(\square\)

This also fixes the notation collision in v472: \(\mathcal C\) is a finite
ordered list in \(P\), not the character group and not already a subspace.

## 2. Finite dual-orbit criterion

For \(\lambda\in P^*\), define the pullback

\[
 q_{a,\varnothing}=B_a^\vee\lambda:=\lambda\circ B_a,
 \qquad T_{a,t}^\vee q:=q\circ T_{a,t},             \tag{8}
\]

and let \(K_a(\lambda)\) be the least subspace of \(V_a^*\) containing
\(q_{a,\varnothing}\) and invariant under the four maps
\(T_{a,t}^\vee\).

### Theorem 2 (exact annihilator certificate)

For a physical functional \(\lambda\), the following are equivalent:

\[
 \lambda(M_2)=0,                                   \tag{9}
\]

and

\[
 \lambda(c)=0\quad(c\in\mathcal C),
 \qquad q(d_{a,o})=0
 \quad(q\in K_a(\lambda),\ a,\ o).                \tag{10}
\]

**Proof.**  If (9) holds, it kills every connection.  It also gives, for
every word \(w\),

\[
 (T_{a,w}^\vee B_a^\vee\lambda)(d_{a,o})
 =\lambda(B_aT_{a,w}d_{a,o})=0.
\]

Linearity gives (10).  Conversely (10) kills every generator in (1) after
applying (2), and kills (6); Proposition 1 gives (9).  \(\square\)

Each \(K_a\) has a finite exact certificate.  Starting from (8), maintain an
echelon basis, offer all four adjoint children of every accepted raw
representative, and finish only when the FIFO is empty and every child
reduces to zero.  At most 36,288 dual pivots are accepted per character.
Every accepted representative and every reduction is authenticated; every
representative is paired with all 32,280 ordered defects.

## 3. Transpose word order and the required raw representative

This is the first load-bearing repair to v472.  With a Task565 word tuple
\(w=(t_1,\ldots,t_m)\), define

\[
 T_{a,w}=T_{a,t_1}\cdots T_{a,t_m},
 \qquad q_{a,w}=B_a^\vee\lambda\circ T_{a,w}.       \tag{11}
\]

This is the convention implemented by the reverse letter loop at Task565
lines 733--740.  Right extension in the dual queue is therefore

\[
 q_{a,wt}=T_{a,t}^\vee q_{a,w},                    \tag{12}
\]

and a failed pairing emits the primal row

\[
 B_aT_{a,w}d_{a,o},                                \tag{13}
\]

evaluated with that same tuple, not with the chronological dual-loop letters
silently reversed.

An echelon-normalized dual pivot is generally a linear combination of
several \(q_{a,w}\); it cannot be labelled as one word.  The minimal exact
implementation keeps two objects per accepted pivot:

1. a normalized row used for reduction; and
2. the unreduced raw independent representative \(q_{a,w}\), with its exact
   word, used for defect pairings and child generation.

The raw accepted representatives are still a basis of \(K_a\).  If instead
an implementation pairs a normalized combination
\(q=\sum_w\alpha_wq_{a,w}\), the counterexample must be the matching
combination \(\sum_w\alpha_wB_aT_{a,w}d_{a,o}\), not the single row (13).
Current v472 step 5 must say one of these two things; otherwise the asserted
nonzero pairing and the strict-rank-increase proof do not follow.

## 4. Counterexample-guided exact decision

Maintain a packed physical echelon span \(S\subseteq M_2\), with a raw origin
and insertion reduction/scale for every accepted row.  It may start empty or
with any already generated prefix of \(\mathcal C\).  Repeat:

1. Solve exactly, in fixed coordinate order,
   \(\lambda(S)=0\) and \(\lambda(\rho_2)=1\).
2. If inconsistent, back-substitute the same transcript to express
   \(\rho_2\in S\), expand every raw origin as in section 5, independently
   replay the equality, and return MEMBER.
3. Otherwise take the canonical \(\lambda\).  Stream every not-yet-certified
   connection and then, character by character, exhaust the four closures
   \(K_a(\lambda)\) and all defect pairings in Theorem 2.
4. If every test finishes at zero, return NONMEMBER with \(\lambda\), its
   connection cursor, and all four closed dual transcripts.
5. At the first nonzero test, append the corresponding raw connection or
   exact row (13) to \(S\), and repeat.  A safe batching variant may append
   all linearly independent violations found in the pass.

### Theorem 3 (correct dichotomy and finite termination)

Let \(r_0=\dim S_0\).  In unlimited exact arithmetic, the loop makes at most

\[
 48384-r_0+1                                             \tag{14}
\]

separator solves and returns exactly one valid terminal.

**Proof.**  A failed certificate supplies a row \(g\in M_2\) with
\(\lambda(g)\ne0\), while the same \(\lambda\) kills the current \(S\).
Thus \(g\notin S\), so every failed pass raises \(\dim S\) strictly.  There
can be at most \(48384-r_0\) such failures.  On the next pass either the
separator system is inconsistent, which over a finite-dimensional field is
equivalent to \(\rho_2\in S\), or Theorem 2 accepts a functional killing all
of \(M_2\) but taking value one on \(\rho_2\).  These cases are disjoint and
give MEMBER and NONMEMBER respectively.  \(\square\)

The bound (14) in v472 is correct; it depends on the strict counterexample
origin repair in section 3.

## 5. MEMBER ancestry is not optional

For each physical row inserted in \(S\), retain:

- for a connection: the original lifted-\(B_1\) offer, ordered \(q_L\), every
  recursively used lower-pivot \(\sigma_L\), and its v451 lift/DAG literal;
- for an orbit row: character, exact defect ID (seed or transition), the
  exact actor word in convention (11), and the complete defect expression;
  if a combined dual counterexample is used, all its coefficients and words;
- for the physical echelon insertion: the ordered prior reductions and its
  normalization scale.

At MEMBER, back-substitution first expands the physical echelon, then (13),
then each defect through the 44 seed/four-actor v451 presentation and its
degree-two lifts, and finally each connection through (4)--(5).  The checker
must independently evaluate the resulting literal instruction tree and
compare all 48,384 coordinates with \(\rho_2\).  A coefficient vector over
anonymous generated rows, a digest-only DAG, or a span equality without the
lower companion scales is not a MEMBER certificate.

## 6. Exact adjoints, not sampled canaries

This is the second load-bearing repair to v472.  Paired inner-product
canaries are useful regression tests but cannot prove that an arbitrary
implemented map is the transpose on all 36,288 or 48,384 coordinates.

The forward and adjoint implementations must be generated from, or compared
entry-for-entry with, the same complete authenticated sparse coordinate map:

\[
 \langle T_{a,t}^\vee q,v\rangle
   =\langle q,T_{a,t}v\rangle,\qquad
 \langle B_a^\vee\lambda,v\rangle
   =\langle\lambda,B_av\rangle                     \tag{15}
\]

for all coordinates.  An independent checker reconstructs the maps from the
pinned quotient/action/occurrence data and verifies their complete
permutation, scalar, prefix, sign, character, tag, component, monomial and
PSL indexing.  Full-coupled canaries may then supplement, but not replace,
that structural proof.

## 7. Why this is genuinely targeted

No row oracle is allowed to build a Task565 character block or the physical
module internally.  The charged primitive calls are only:

- construct one requested defect slice \(d_{a,o}\);
- apply one \(T_{a,t}\) or \(T_{a,t}^\vee\);
- apply one \(B_a\) or \(B_a^\vee\);
- advance the ordered lower-first connection stream by one lifted-\(B_1\)
  offer; and
- perform exact packed reduction/pairing.

Every call, dependency expansion, accepted pivot, offer cursor and byte
receipt is counted.  A MEMBER may stop when the target enters the generated
physical span.  A NONMEMBER may stop with small transpose-orbit ranks even
when the corresponding primal \(H_a\) ranks are large.  This is a real
result-dependent saving over materializing every \(H_a\).

There are two unavoidable qualifications:

1. A successful NONMEMBER must reach EOF on the complete connection stream
   and test every accepted dual-basis representative against the complete
   ordered defect roster.  Sampling either list is invalid.
2. Since later connection rows depend on earlier lower pivots, requesting a
   connection advances a canonical prefix; `connection(i)` is not a
   cost-free random-access oracle.  In the worst case all 8,059 lifted
   \(B_1\) pairs are processed.  This is still not the four source orbit
   closures or the physical \(M_2\) basis.

Krylov or black-box linear algebra is permitted only if it emits the same
exact finite certificates.  A probabilistic rank result, an unexhausted
orbit, or an oracle which secretly constructs all of \(M_2\) is not a
NONMEMBER proof.

## 8. Minimal authenticated implementation interface

A future Luna implementation needs exactly the following semantic inputs.

1. The independently accepted Task623 residual: exactly 48,384 trits / 12,096
   canonical packed bytes, its packed and sparse digests/support, coordinate
   order, v471 lower-zero receipt, and complete parent chain.
2. The full authenticated v451 grade-one split presentation: all 8,059 rows
   in canonical old-then-new order, 44 seed reductions, all four transitions
   per row, normalized nonzero bases, actual leads, prior-only DAG edges,
   scales, global offsets, and literal roots.
3. A streaming precision-two lift/defect constructor implementing v451
   (2.4)--(2.7): exact 44 seeds, the complete \(44+4(8059)\) roster, v453
   direct character slices only after the lower-zero gate, and all six
   monomials in one row.
4. The six occurrence substitutions and crossed cochains, signed kernel
   action including \(u_i\mapsto2u_j+u_j^2\), the PB3 normal/boundary maps,
   both PB4 blocks, prefixes/signs, normalized exponents, character/monomial
   order, and the exact physical aggregation table.
5. The forward maps \(T_{a,t},B_a\), exact adjoints satisfying (15), the
   sequential connection transducer (4)--(5), and packed echelon/pairing
   primitives with authenticated transcript/EOF receipts.
6. A genuinely independent checker implementation and explicit wall, RSS,
   transcript-byte and iteration caps.

The current Task565 file is useful as a specification of the forward
operators: `associated_degree2_actor` is at lines 712--730,
`aggregate_precision2`/`aggregate_pure_degree2` at 918--988 and 2441--2450,
the lift/defect formulas at 1627--1907, and the lower-first connection loop at
2474--2524.  It does **not** provide the interface above without repair:

- it has no accepted complete transpose implementation;
- `run_merge_core` does not expose the connection prefix independently of
  completed source blocks;
- its nested coefficient objects, repeated dense decoding and old per-defect
  word-projector loop retain the Task568 resource blockers; and
- its shared-floor independence issue remains.

Not consuming stored Task565 \(H^{[2]}\) blocks or its physical module does
bypass the false-rank/forward-DAG holes **for those omitted artifacts**.  It
does not bypass the analogous structural obligation on the upstream
grade-one \(B_1\) presentation and lift DAG used to generate (3) and the
defects.  Current v472's broader bypass sentence must be narrowed
accordingly.  The old Task565 MEMBER-join hole alone is legitimately bypassed
when, and only when, Task623 independently authenticates \(\rho_2\).

Thus current Task565 cannot simply be called as a trusted oracle.  A narrow
streamed operator/adjoint adapter plus the independent structural gates above
is a finite implementation task; no new mathematical closure universe is
needed.

## 9. Fail-closed terminal and honest bounds

Let \(c=|\mathcal C|\le8059\), let \(R\) be the number of failed separator
passes, and let \(k_{j,a}=\dim K_a(\lambda_j)\le36288\).

- Outer failures satisfy \(R\le48384-r_0\).
- In pass \(j\), character \(a\) has at most
  \(1+4k_{j,a}\le145153\) dual offers.
- A direct complete pairing implementation performs at most
  \(32280k_{j,a}\) defect/basis pairings per character.  At the absolute
  four-character ceiling this is 4,685,506,560 dense dot products in one
  pass; block multiplication changes constants, not the exact obligation.
- Connection testing is at most \(c\) physical pairings per pass, after at
  most 8,059 ordered lower-prefix offers have been constructed.
- Naively rebuilding four maximal dual closures over many outer passes can
  be much slower than the full primal closure.  Measured \(R\), each
  \(k_{j,a}\), scanned origins, and generated dependencies are required
  before claiming an actual speedup.

Raw packed row ceilings are

\[
 48384^2/4=585252864\ \mathrm{bytes}\quad(S),
 \qquad36288^2/4=329204736\ \mathrm{bytes}\quad(K_a),
\]

with only one character dual basis resident.  Storing every possible
connection adds at most
\(8059(48384/4)=97481664\) bytes; it may instead be streamed.  Producing the
canonical connections can additionally require the v452 lower-basis and
companion stores, whose raw maxima total 650,393,860 bytes, but those stores
can be released before dual closure.  These are row-byte bounds, not an RSS
promise.  Sparse reductions/origins may be quadratic and require independent
durable byte caps; Python pair lists are outside every displayed bound.

The only legal terminals are:

- `MEMBER` after exact target reduction, full ancestry back-substitution and
  independent 48,384-coordinate replay;
- `NONMEMBER` after the connection EOF, all four dual-orbit EOFs/invariance
  checks, all defect pairings, and \(\lambda(\rho_2)=1\); or
- `UNKNOWN_RESOURCE` on any wall, RSS, disk/transcript, iteration,
  dependency, or checker exhaustion.

An exhausted cap, an unsuccessful search for a small \(\lambda\), or a
partially closed Krylov space is never NONMEMBER.

## 10. Finite repairs required in current v472

1. Repair its serialization.  The exact audited bytes contain eight carriage
   returns produced by malformed `\\rho` escapes, visibly splitting
   \(\rho\), and several lost inline-math delimiters/backslashes.
2. Add the typed definition (2) and the lower-first proof (3)--(7), rather
   than treating the connection set and `after lower-zero` map as an opaque
   `module_ready` contract.
3. Apply the raw-representative/combined-counterexample repair of section 3,
   and state the exact right-extension/word-evaluation order (11)--(13).
4. Replace "paired canaries proving adjoint identity" by complete structural
   transpose derivation/checking as in (15); keep canaries only as regression
   tests.
5. Expand MEMBER back-substitution to include the physical insertion scales,
   connection \(q_L/\sigma_L\), defect/lift ancestry and exact terminal row
   replay.
6. Narrow the Task568 bypass claim as in section 8 and charge construction of
   the complete connection prefix and all successful NONMEMBER origin scans.

These are finite theorem/interface repairs.  The iteration bound itself is
correct.  They require no row-36, 648-label, Task601, unrelated A4, or full
Task565 closure re-audit.

## Claim boundary

This reply proves only an exact finite decision method conditional on the
authenticated inputs above.  It supplies no fresh residual and runs no
grade-two decision.  It makes no grade/A0/COMMON/cofinal/fake/Ihara claim and
is not Lean verification.

`TARGETED_DUAL_PAPER_GO`
