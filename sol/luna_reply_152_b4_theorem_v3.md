# Luna report: B4 universal K theorem lane (v3, dispatch-ready)

Date: 2026-08-16 (JST)

## Result

There is no A/B result in this checkout.  The existing universal receipts are
`UNKNOWN_GAP_RUNTIME` / finite-image-construction-only, and no finite all-pass
was promoted.  I did not run the 12880+972 KBMAG calculation locally.

I added a versioned GHA-only terminal wrapper which keeps the exact raw
Reidemeister--Schreier presentation and forces the same-job GAP replay:

```text
search/d972_b4_u_metabelian_kbmag_v3.g
search/d972_b4_kbmag_bootstrap_metabelian_v2.g
```

SHA-256 (current checkout):

```text
59550a670c6fffc7f63e5aabcb9db8311e7f5fab3e6af7a9c1bc21895b7a8578  search/d972_b4_u_metabelian_kbmag_v3.g
004196f8941da0133d997ae52dfb14ebcc38c7b969cc607c70cd20d5cfe4ee0  search/d972_b4_kbmag_bootstrap_metabelian_v2.g
b0f7390661ed16cb78b2f07e3cb767b74f51b968e5feccc271a2a814de19b30e  crosscheck/check_d972_b4_u_metabelian_kbmag_v2.py
```

The wrapper pins the current raw producer at
`a3972236122dac32e74c6c8527d8dec8c8adc61e7f4dabb107af7660bc039dac`.
It patches only the current v1 JSON-builder line-ending syntax trap in a
TEMP copy (`),",` at expression-boundary end-of-line); the canonical input,
raw-RS constructor, 5056 relators, and 972 rows remain SHA-authenticated.
It then requires the independent GAP replay receipt, its producer-receipt
hash, both complete ledgers, the three Gp* gates, and matching ledger digests
before writing the v2-compatible v3 receipt.  The existing Python checker is
independent of the GAP producer/replay: it reconstructs the 161/5056 RS data,
all 972 norm rows, and the integer SNF.

Light checks completed:

```text
B4_U_METABELIAN_V3_SELFTEST_PASS source_sha256=a397... replay_forced=true canonical_receipt=true
B4_U_METABELIAN_V2_SELFTEST_PASS
CHECKER_AST_PASS
```

No full receipt exists yet.

## Exact theorem implication

Let `U=F_6/N` be the pinned 158-relator presentation and let
`pi:U -> C2^5` send the six generators to the frozen masks
`[1,2,4,8,16,31]`.  The canonical ordinary RS construction has 32 cosets,
161 raw kernel generators, and 5056 raw relators, so it presents
`K=ker(pi)` (index 32).  The independent SNF is

```text
K_ab = C9^10,   |K_ab| = 9^10 = 3,486,784,401.
```

`AutomaticStructure=true` together with `GpGenMult=true`,
`GpCheckMult=true`, and `GpAxioms=true` makes `ReducedForm` a sound normal
form for this finite presentation.  Therefore:

* If any exact norm row reduces nontrivially, that word is nontrivial in `K`
  and hence in `U`; this is a sound B4-A witness without assuming K abelian.
* If all 12880 pairwise commutators of the 161 raw generators reduce to one,
  then `K'=1`.  Hence `K=K_ab=C9^10`; the exact extension has
  `|U|=32*9^10=111,577,100,832`.
* If, in addition, all 972 norm rows reduce to one, every roof norm is
  trivial in U: B4-B terminal.

Any missing automaton/axiom/replay gate is `UNKNOWN`, never A or B.  A finite
quotient all-pass (the existing Magnus/finite-image receipts) gives no
universal conclusion and is not used in this theorem.

## Parent dispatch

Use the existing `gap-run` workflow (`.github/workflows/gap-run.yml`) with
`timeout_min=180`, `out_dir=search/certs`, and `with_pquot_packages=false`.
The script is the new bootstrap shim.  Preserve this numeric/quote-free
preamble exactly (the bootstrap builds the pinned KBMAG package and reads the
v3 target):

```text
D972_B4_KBMAG_BOOTSTRAP_MODE:=1;;
D972_B4_KBMAG_BOOTSTRAP_GAPROOT:=List([47,104,111,109,101,47,114,117,110,110,101,114,47,103,97,112],CharInt);;
D972_B4_KBMAG_BOOTSTRAP_PACKAGE_DIR:=List([47,104,111,109,101,47,114,117,110,110,101,114,47,103,97,112,47,112,107,103,47,107,98,109,97,103],CharInt);;
D972_B4_KBMAG_BOOTSTRAP_TARGET:=List([115,101,97,114,99,104,47,100,57,55,50,95,98,52,95,117,95,109,101,116,97,98,101,108,105,97,110,95,107,98,109,97,103,95,118,51,46,103],CharInt);;
D972_B4_KBMAG_BOOTSTRAP_OUTPUT:=List([99,105,47,111,117,116,47,100,57,55,50,95,98,52,95,107,98,109,97,103,95,98,111,111,116,115,116,114,97,112,95,109,101,116,97,98,101,108,105,97,110,95,118,50,46,106,115,111,110],CharInt);;
D972_B4_METABELIAN_V3_OUTPUT:=List([115,101,97,114,99,104,47,99,101,114,116,115,47,100,57,55,50,95,98,52,95,117,95,109,101,116,97,98,101,108,105,97,110,95,107,98,109,97,103,95,118,51,95,50,48,50,54,48,56,49,54,46,106,115,111,110],CharInt);;
```

After the run, check the downloaded receipt with the independent checker:

```text
python -B crosscheck/check_d972_b4_u_metabelian_kbmag_v2.py \
  search/certs/d972_b4_u_metabelian_kbmag_v3_20260816.json \
  --output ci/out/d972_b4_u_metabelian_kbmag_v3_check.json
```

Acceptance is the checker PASS with either `B4_A_TERMINAL` (a first norm
defect and its exact row) or `B4_B_FINITE_ORDER_TERMINAL` (all commutators and
all norms empty, SNF `[9]*10`, and `u_order=111577100832`).  Until that GHA
receipt and checker output exist, the disposition remains UNKNOWN; no A/B
claim is made here.

## Audit blockers found

The older `d972_b4_universal_v2` receipt is `UNKNOWN_GAP_RUNTIME`; its finite
abelian image has relation rank one and was explicitly not evaluated on the
972 roof.  The older metabelian v2 draft was not used because its source pin
and receipt schema were being revised concurrently, and its output omitted
the canonical word-artifact digest required by the live independent checker.
The new v3 wrapper is intentionally pinned and fail-closed around that moving
draft.  A GHA dispatch plus receipt/checker run is still required for the
requested actual A/B decision.
