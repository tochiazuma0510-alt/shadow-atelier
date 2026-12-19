# B4 6/158 A.18 semantic identity (v1)

## Scope and verdict

This lane audits the marked presentation, not a B4 A/B or Ihara claim.

The canonical direct object is
\[
 F_6=\langle X_{12},X_{13},X_{14},X_{23},X_{24},X_{34}\rangle,\qquad
 R_0=(r_1,\ldots,r_{18}),
\]
with the five current tail blocks
\[
 B_p=\rho^p(B_0),\quad B_0=(r_{19},\ldots,r_{46}),\quad 0\leq p<5.
\]
The literal A.18 rows are
\[
 A_\phi=\phi(B_0)
\]
for the five raw substitutions in the table below. Thus the two finite
presentations being compared are
\[
 N_{\rm cur}=\langle\!\langle R_0\cup B_0\cup\cdots\cup B_4\rangle\!\rangle_{F_6},
 \quad
 N_{\rm A18}=\langle\!\langle R_0\cup A_{123}\cup\cdots\cup A_{1,2,34}\rangle\!\rangle_{F_6}.
\]

Current result: the two normal closures are separated by a finite
Reidemeister--Schreier quotient.  Thus the semantic identity is rejected;
this is not an A/B or global GT conclusion.  The old K05 equality producer is
still useful as a diagnostic, but no future all-row equality receipt may
override the independently replayed finite separation below.

## Raw maps and independent free-word audit

The source-level substitutions are:

| A.18 name | X12 image | X23 image |
|---|---|---|
| 123 | [1] | [4] |
| 234 | [4] | [6] |
| 12,3,4 | [2,4] | [6] |
| 1,23,4 | [1,2] | [5,6] |
| 1,2,34 | [1] | [4,5] |

These are raw signed F6 substitutions, not labels or an inferred rho orbit.

The independent Python selftest reconstructs the source rows and obtains:

- 123 is literally block B0;
- 234 is literally block B2;
- 12,3,4, 1,23,4, and 1,2,34 match no complete current block;
- for 12,3,4, the second raw row is [2,4] repeated 18 times (length 36), whereas the second row of B2 is [4] repeated 18 times. Only one row happens to agree in that block;
- 1,23,4 starts with [5,6] repeated 18 times and 1,2,34 starts with [4,5] repeated 18 times.

The free mismatch alone would not prove that the normal closures differ, since
the differences might lie in the normal closure of the 18 K05 rows.  The
finite RS certificate below closes exactly that gap.

## Lossless finite separation certificate

`search/d972_b4_158_a18_rs_separation_v1.py` reconstructs the canonical
source (rather than importing a GAP receipt), builds the regular
\(C_2^5\) transversal with 161 Schreier generators, and rewrites all
\(32\times158=5056\) rows of the current presentation.  It then takes the
mod-3 exponent quotient of this RS kernel presentation.  The independent
`search/check_d972_b4_158_a18_rs_separation_v1.py` duplicates those routines
and replays every row from the JSON receipt; it does not import the producer.

The bounded selftests pass.  Their exact result is:

- all 5056 current RS rows are killed by the computed \(\mathbf F_3\) null
  functionals;
- all 140 current \(\rho^p(B_0)\) rows are killed;
- 41 of the 140 literal A.18 rows have a nonzero functional image;
- the first witness is map `12,3,4`, seed row 5, with the exact F6 word and
  RS word shown in the parent GHA audit; its computed mod-3 pairing is 1.

The shared first witness (zero-based map index 2, one-based seed row 5) is:

    F6 = [2,4,2,4,-6,-6,2,4,-6,-6,-4,-2,-4,-2,6,6,-4,-2,6,-4,-2,-6,-4,-2,-4,-2,-6,-4,-2,-6,2,4,6,6,-4,-2,6,-4,-2,-6,-4,-2,-4,-2,-6,-4,-2,-6]
    RS = [37,29,-161,-1,-101,-40,-29,-37,40,101,1,-111,-97,-40,-29,-37,-101,-147,-157,-1,40,101,1,-111,-97,-40,-29,-37,-101,-147,-157,-1]
    PC-image (parent receipt) = [0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0]

The producer receipt is intentionally scoped
`presentation_semantic_separation_only`, has `terminal_claim=false`, and
reports `b4_status=NOT_ESTABLISHED`.  The independent checker returns
`B4_A18_PRESENTATION_SEPARATED_BY_FINITE_RS_QUOTIENT_CROSSCHECKED`.

The parent also independently replayed the existing bounded PC receipt from
GHA run `31956732848` with
`search/check_d972_b4_a18_pquotient_v1.py`: both completed class-2 and class-3
rows have 47 nonidentity raw A.18 rows, and the first witness is the same
map/seed (`12,3,4`, row 5).  That checker rebuilds the 32-coset/161-generator
RS basis, checks every 5056 current rows, reconstructs all 140 raw A.18 rows,
and evaluates the stored PC relations independently.  The run artifact is
not treated as a repository source; the Python checker is the trust boundary.

The implication is one-sided but decisive.  Let \(N_\rho\) be the normal
closure of the current 158 rows and \(N_{A18}\) the normal closure of the 18
prefix rows plus all literal A.18 rows.  A raw A.18 witness \(a\) lies in
\(N_{A18}\).  Its RS image is nonzero under a functional which kills every
RS image of \(N_\rho\); hence \(a\notin N_\rho\).  Therefore
\[
  N_{A18}\nsubseteq N_\rho,
  \qquad N_{A18}\ne N_\rho.
\]
This is a finite quotient/noncontainment proof, not a claim that the reverse
inclusion fails, nor a claim about the global B4 core, cofinality, or Ihara.
The literal A.18 presentation must be used for any subsequent A.18 lane.

## Implementation

New files:

- search/d972_b4_158_a18_identity_v1.g
  - source and stage2 SHA gates, current-rho/legacy-rho gate: lines 43–53, 174–192;
  - loads only the stage2 prefix before its final marker: lines 149–159, 196;
  - checks K05 prefix rows, rho^5, and literal 28x5 tail: lines 209–239;
  - computes all five raw A.18 maps, a 5-by-28 exact equality matrix, unique
    block hits, and the bijection: lines 249–286;
  - records EQUAL_IN_K05_BY_EXACT_GROUP_REPLAY only when all five unique hits
    are present, while explicitly keeping free-F6 mutual inclusion MISSING:
    lines 293–319;
  - status is LOCAL_K05_A18_GROUP_REPLAY_CROSSCHECKED only; terminal_claim
    is always false.
  - contains no process-exiting GAP command, so it is safe to invoke under
    a generic Read(...) wrapper. The stage2 end marker is constructed as
    "QU","IT;" to avoid importing that command into the Read context.

- search/check_d972_b4_158_a18_identity_v1.py
  - independently parses the stage2 labels, sphere rows, and +3 Hurwitz shift
    to reconstruct current rho: lines 97–145;
  - independently recomputes the canonical source digest, all 158 rows, and
    current-rho tail: lines 148–187;
  - replays every raw A.18 row and checks every receipt equality matrix and
    status/scope guard: lines 219–345;
  - tiny static selftest: line 347 onward.

- search/d972_b4_158_a18_rs_separation_v1.py
  - finite RS/F3 producer; no GAP or external receipt dependency;
  - output is nonterminal and fails closed if any current row is not killed.

- search/check_d972_b4_158_a18_rs_separation_v1.py
  - independent producer-helper-free reconstruction and full receipt replay;
  - selftest requires no output path and passed with 41 separated A.18 rows.

The checker intentionally cannot recompute a GAP word equality from a JSON
boolean. It therefore requires the raw rows and equality matrix, checks every
free-word field itself, and treats the GAP equality as a separately labelled
K05 replay. It rejects a receipt claiming a free-F6 van-Kampen certificate,
B4 core normality, or any terminal status.

## Dispatch and checking

The parent can run the minimal lane with a generic GAP invocation:

    gap -q --quitonbreak -c 'Read("search/d972_b4_158_a18_identity_v1.g");'

Recommended explicit output variables are:

    D972_A18_OUTPUT=ci/out/d972_b4_158_a18_identity_v1.json
    D972_A18_INPUT=search/certs/d972_b4_p2_magnus_input_v2_20260816.json
    D972_A18_STAGE2=search/probe/hsp7_gap_v1/stage2_k05.g

Then run the independent checker on the downloaded receipt:

    python search/check_d972_b4_158_a18_identity_v1.py \
      --receipt ci/out/d972_b4_158_a18_identity_v1.json

The --selftest mode is local and light:

    python search/check_d972_b4_158_a18_identity_v1.py --selftest

No production GAP was run locally. No A/B conclusion is made.  The old
K05-equality route is now subordinate to the finite separation receipt: if a
future producer reports five exact block matches, it must be rejected or
debugged against this certificate before any normal-closure equality is
claimed.  B4/S4 core typing, the full B4 coface/fiber construction, and global
survival/cofinality remain separate gates.

## Versioned file hashes and light checks

At this handoff the new implementation hashes are:

    search/d972_b4_158_a18_rs_separation_v1.py
    5F160BDF4422674EF267431CDE93B150F16BC72DF188CE5F5896CA06C162C8B2
    search/check_d972_b4_158_a18_rs_separation_v1.py
    E9D1175D0348BC94F6DCD60A6BBDDE2F4BF9B941150AF7480B118BC2CA9D945A
    search/check_d972_b4_a18_pquotient_v1.py (existing GHA-receipt checker)
    F8BB54564819231148B1F84060040B4E208D884E9EA37AD295F463D54FE46122

Checks run without GAP:

    python search/d972_b4_158_a18_rs_separation_v1.py --selftest
    python search/check_d972_b4_158_a18_rs_separation_v1.py --selftest
    python search/check_d972_b4_a18_pquotient_v1.py --selftest
    python -m py_compile search/d972_b4_158_a18_rs_separation_v1.py \
      search/check_d972_b4_158_a18_rs_separation_v1.py

All passed.  Temporary receipts were written only under `%TEMP%`; no local
production GAP run was made.
