# D972 dovetail-v2 campaign audit and one A-bridge

Date: 2026-08-17.  This is a static audit only.  No local GAP or heavy
enumeration was started, and no A/B result is claimed.

## Verdict on run 31954113424

The reported source is commit `a422175b3b66b91dfbd54188e5b7688569b6936e`
(`a422175b`), and “step 12” is a whole-process DMTCP slice number, not a
mathematical value of (k).  No run artifact is present in this workspace, so
the run is presently `UNKNOWN/RESUME`; a live log line or a checkpoint image
does not constitute a mathematical receipt.

The frozen campaign is an A-semidecision over the universe named in
`search/d972_dovetail_manifest_v2.json`: finite marked B3 extensions over the
chosen (Q_0=PB_3/M), with (k=|H|\geq3).  It is not an enumeration of all
PB4/B4 finite-index normal subgroups and it does not emit B.

The actual finite cell is soundly typed as follows.

* `search/d972_dovetail_worker_v1.g:253-345` rebuilds a marked finite B3
  quotient (P=B_3/L), with an exact factor map to the fixed base quotient,
  the braid relation, marked generation, and the pure-order gate.  Thus an
  accepted cell supplies a finite-index normal (L\leq M), provided the
  fixed (M) typing gate has separately been established.
* `search/d972_dovetail_worker_v1.g:1120-1207` checks the full marked cell,
  not merely its kernel table.  Lines `1210-1279` enumerate every registered
  charming (m) and every element of the derived subgroup, test both literal
  B3 hexagons and onto-ness, and record a lossless source row and target key.
* Lines `1292-1367` define `isolated`, the 324/972 image gate, uniform fibers,
  the 972-entry fiber vector and its digest.  The independent replay in
  `search/check_d972_dovetail_v1.py:860-1035` recomputes those rows and the
  zero set.  This is a valid finite B3 shadow/fiber classification when all
  receipts agree.
* It is not yet a B4 receipt: the worker does not construct a PB4 finite-index
  normal subgroup/core, does not prove that the fixed (M=K^{(9)}\cap N_{S_4})
  is the induced PB3 object of a typed B4 roof, and does not evaluate the
  unconditional A.18 pentagon defect \(\widetilde D\).  It also does not
  attach arithmetic/outside labels to the 972 keys.  The checker’s terminal
  branch (`search/check_d972_dovetail_v1.py:1566-1631`) currently recognizes
  only `image_size == 324` plus a nonempty `zero_keys`; it has no outside-row
  gate.  Therefore `A_WITNESS_CROSSCHECKED` is a local campaign A witness,
  not by itself `B4_A_ZERO_FIBER`.

The current run must be read only through these artifacts:

| artifact | required independent facts |
|---|---|
| `.d972-runtime/state.json` | hash-chain validity; `status.code`; `state_kind`; `cursors.producer == checker == agreed` and `exact_equal`; `enumeration.engine_status`; `k_ledger`; `receipts.enumeration_progress`; last worker/shadow receipt |
| `artifacts/producer-classification-ledger.jsonl` | complete hash chain, one terminal representative/duplicate record per cell, raw extension payload, full shadow receipt |
| `artifacts/producer-ledger.jsonl` | canonical candidate, exact (P), factor map, source/fiber digests, zero indices/keys |
| `checker/checker-ledger.jsonl` | independent source-row replay and checker digest for every producer candidate; `terminal_witness` if any |
| `final-v2-completion.json` | required postcheck seal; absence makes a claimed terminal unusable |
| `pending-envelope.json` and `ckpt/g*/` | any pending/in-flight envelope means `UNKNOWN/RESUME`; DMTCP images prove only resumability |

The progress cursor to report is
`k`, `kernel_index`, `automorphism_pair_index`, `defect_index`, and
`lift_pair_index` from `receipts.enumeration_progress`/`cursors`, not the
external slice number.  A cell is A-eligible only when its full source rows,
fiber vector, `isolated`, uniform 324-image condition, producer/checker
agreement, and a separately checked outside label are all present.  A finite
prefix, timeout, or all-pass remains `UNKNOWN_NOT_GLOBAL_B`.

## One additional route: Proposition-3.9 zero-fiber transfer

This is not a new theorem claimed here.  It is the one unimplemented,
non-overlapping campaign bridge: apply the paper’s PB3-to-PB4 refinement
construction to an already found exact dovetail zero fiber.  It uses neither
finite (p)-class, truncated Magnus, 7-adic/verbal, first twisted Alexander,
KBMAG normal forms, nor a finite singleton shelf.

Let (s) be an independently checked outside target row and let
(L=\ker(B_3\to P)\leq M) be an accepted isolated cell.  Write
(X_L(s)) for the exact source fiber represented by the campaign’s
`source_rows` and `target_key` map.  If `zero_keys` contains (s), then

\[
                 X_L(s)=\varnothing .
\tag{A0}
\]

The required finite B4 refinement is supplied by the paper, not guessed from
the order of (P):

1. Start with the checked permutation map \(\pi:PB_3\to S_d\) having kernel
   (L).  On the six pure PB4 generators use the paper’s construction
   (2008 paper, Proposition 3.9(A), text `:2553-2605`, printed pp. 33--34):
   \(
   \widetilde\pi(x_{12})=\pi(x_{12}),
   \widetilde\pi(x_{23})=\pi(x_{23}),
   \widetilde\pi(x_{13})=\pi(x_{13}),
   \widetilde\pi(x_{14})=\widetilde\pi(x_{24})=widetilde\pi(x_{34})=1.
   \)
   Replay every PB4 relation (A.3) in the finite permutation group; this is
   the finite certificate that \(\widetilde\pi\) is a homomorphism.
2. Put \(\widetilde N=\ker\widetilde\pi\).  The paper’s equation (3.11)
   gives \((\widetilde N)_{PB_3}\leq L\).  For an explicit B4-normal object,
   use lifts of the finite (S_4=B_4/PB_4) cosets in the finite quotient core
   \[
     N=\bigcap_{\sigma\in S_4}\widehat\sigma\widetilde N\widehat\sigma^{-1}.
   \]
   It is finite-index and normal in (B_4), and still satisfies
   (N_{PB_3}\leq L).  An isolated subcore is optional for the one-witness
   non-survival argument; requiring it would add an unnecessary gate.
3. By Corollary 2.7 (`:936-952`) and Proposition 2.10 (`:1327-1367`), a
   B4 GT-shadow at (N) restricts to an onto B3 GT-shadow at
   (N_{PB_3}).  Reduction along (N_{PB_3}\leq L\leq M) gives a B3
   shadow at (L) with the same (m\bmod18) and the same (F_2/M_{F_2})
   target key.  Consequently (A0) implies that (s) does not survive into
   (N).
4. Once the roof is genuinely typed as an object (M_4\in
   NFI_{PB_4}(B_4)), with ((M_4)_{PB_3}=M), and (s\in GT^\heartsuit(M_4)),
   replace (N) by (N':=N\cap M_4).  Then (N'\leq M_4) is still finite-index
   and B4-normal, while (N'_{PB_3}\leq L).  Corollary 3.13
   (`:3014-3029`) turns the resulting single non-survival into a
   genuine/fake obstruction: (s) is fake, hence the finite B4-A witness
   required by the campaign dichotomy.  The route does not turn an untyped
   B3 row into a B4 row.

The final “648 outside rows are A” promotion is a separate theorem gate: the
typed image (A_{\rm ar}\leq P\leq X), ([X:A_{\rm ar}]=3), and the outside
ledger must already be certified.  This route proves one finite non-survival
obstruction, not that index-three dichotomy by itself.

The last qualification is decisive.  The raw A.18 158 input must first carry
an independent roof certificate: the six K(0,5) generators, all five A.18
cofaces, the 18+5\(\times\)28 relator provenance, a finite-index B4-normal
kernel whose induced PB3 subgroup is exactly the current (M), and the
unconditional
\[
\widetilde D(f)=f(x_{45},x_{34})^{-1}f(x_{12},x_{15})^{-1}
f(x_{23},x_{34})f(x_{45},x_{51})f(x_{12},x_{23})
\]
 / onto / charming checks for (s).  The current
dovetail input carries none of these, so a zero fiber from run 31954113424
must currently be labelled `A_BRIDGE_BLOCKED_ROOF_TYPE`, not terminal A.

## Minimal certificate/checker for the bridge

The producer may reuse the already checked dovetail candidate, but a new
postcheck must contain:

1. the raw (P=B_3/L) permutation images, exact kernel/order/marked-generation
   receipt, the factor map proving (L\leq M) (not merely an order or abstract
   isomorphism match), full 972 source rows, target-key and zero-fiber digests;
2. the six \(\widetilde\pi\) images, a replay of all PB4 (A.3) relations, the
   (S_4)-core word/permutation construction, and an independently recomputed
   (N_{PB_3}\leq L) inclusion;
3. the raw-A.18 roof certificate and an independently derived
   arithmetic/outside ledger (not a self-declared field);
4. a reduction-preservation replay showing that every hypothetical B4 source
   row at (N) maps to one of the exact L source rows with the same 972 key.

The checker can be pure Python: finite permutation composition, PB4 relation
replay, finite core construction, and free-word/A.18 evaluation.  GAP may
produce a candidate, but no GAP normal-form or success message is an authority.
If any roof, A.18, outside, or source-completeness field is absent, the
postcheck returns `UNKNOWN`; it never upgrades the local `A_WITNESS_CROSSCHECKED`
state.

This route is an A semidecision only.  It gives no B implication: all-pass in
one candidate/refinement or all completed finite cells still does not establish
cofinal compatible survival.  The global B side remains the unresolved
all-refinement theorem from the 2008 Corollary 3.13 framework.
