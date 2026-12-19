# Luna 159k — P5 representative-closure producer

Date: 2026-08-23  
Role: producer only  
CAMPAIGN_STATUS: `P5_LITERAL_NOT_RUN_EXTERNAL_DATUM_REQUIRED / X2_PRODUCER_OBSERVATION_PENDING_CHECKER`

## 0. Terminal result

```text
P5-REP-STOP-MISSING-CANONICAL-SINT-IOTA-TANGENT
```

The full 159k mail was processed in its stated order.  I froze the inventory,
routes, stop rules, twelve-prime boundary, and output schema before observing an
outcome.  Execution revalidated all 16 pinned inputs byte-for-byte.  There is no
sound finite closure of the literal equality `u0=uS4` from the present
repository data, so the producer stopped fail-closed:

- `p5_literal_closed=false`;
- status `NOT_RUN`, not a negative theorem about the existence of a suitable
  normalization;
- no equality was manufactured;
- route (c) was not promoted from a necessary-condition candidate;
- observed Frobenius rows: `0`;
- `cross_checked=false`, `verified=false`.

The accepted §18.2–§18.5 inventory/row schema, twelve-prime preregistration,
alias correction, and fifth LINS source remain frozen background.  This
producer changed none of them.  The mail's final B-lane and dovetail-cron status
lines belong to the parent Sol assembly, not to this producer artifact.

## 1. Exact P1–P5, `ds4`, and `u_meas` inventory

| card | current ledger status | relevance to literal P5 |
|---|---|---|
| P1: TB1–TB4 | Framework ground is pinned/reconciled.  `ds4` does not independently prove it. | Not the first representative-normalization blocker. |
| P2: `Z18-link` | Historical card item; the later link-free bridge removed it as a mathematical prerequisite. | No representative-level datum is supplied by it. |
| P3: C1′(S4) | The exact model/quotient-dessin to intrinsic marked S4-dessin binding and P5′ package are in force at theorem-candidate grade. | It fixes the marked finite dessin and invariant Kummer subgroup, but not a tangent scalar. |
| P4: `A_S4` full pullback | The full-pullback claim itself remains OPEN; it was removed from the minimum cardinality premise. | It is not the first literal-P5 blocker.  The receipt's phrase “outside this literal representative audit” is a scope statement, not a CLOSED ruling. |
| P5′, the invariant statement | `⟨[u0^-1]_9⟩ = ⟨[uS4^-1]_9⟩`; the existing certificate explicitly has `representative_equality_claimed=false`. | Available and not reopened here. |
| strong/literal P5 | `u0=uS4`, or an equivalently oriented representative identification. | Unconfirmed and not presently invariant without an additional normalization record. |

The exact measured side is pinned to

```text
C: y^2=(x^3-x/5)^2-512/421875
s_meas=1/x at the labelled index-9 cusp
u0^-1=-1423828125/256=-3^6*5^9*2^-8
ord([u0^-1]_9)=9
[u0^-1]_3=[2]
QUAR=false
```

The existing closure package supplies only

\[
s_{\rm meas}=\gamma s_{\rm int}(1+O(s_{\rm int})),\qquad
u_0=u_{S4}\gamma^{-9},
\]

up to the recorded orientation/unit ambiguity.  Replacing
`s_int` by `a*s_int` changes the raw `uS4` representative by `a^-9` while
preserving its Kummer class.  Thus the finite marked-dessin data determine the
class/generated subgroup, not the missing raw coefficient.

The exact first missing external datum is:

> An explicit intrinsic Q-model with a canonically frozen Q-rational local parameter `s_int` at the labelled index-9 cusp, together with an exact marked Q-cover isomorphism `iota_C` from model C and the exact tangent scalar `gamma=lim(s_meas/(s_int o iota_C))`; the loop orientation/unit must be frozen in the same datum.

This is the one-line external-data request.  Merely declaring
`s_int:=s_meas` would define a new normalization; it would not independently
measure the requested equality.

## 2. Preregistration and the three finite routes

The outcome-free preregistration was written before the producer execution:

| artifact | bytes | SHA256 |
|---|---:|---|
| `search/certs/d972_p5_representative_closure_preregistration_v1_20260823.json` | 5,850 | `90ef0301c38cfebfe6fdd0a25a343e12a2f55831495ed56463e9457a13a1ca27` |

It contains no terminal value or observed row and freezes `cross_checked=false`
and `verified=false`.  The execution applied its stop rules as follows.

| route | producer disposition | exact reason |
|---|---|---|
| (a) independent marked-S4 `u` versus model C | `BLOCKED_NOT_RUN` | There is no independently normalized intrinsic-side local parameter and no exact numeric `uS4` representative.  The only exact raw coefficient is `u0` in model-C coordinates. |
| (b) finite marked-triple isomorphism witness | `BLOCKED_NOT_RUN` | The marked dessin is pinned, but no explicit Q-cover local-ring map and no exact tangent scalar `gamma` are serialized.  A permutation conjugator can control finite marking/orientation; it cannot recover a cotangent scalar. |
| (c) twelve-prime factor-pattern comparison | `NOT_RUN_CANDIDATE_ONLY` | Such agreement is at most a necessary monodromy/coset condition and cannot determine a raw local coefficient.  Independent marked-S4 decomposition rows for the frozen twelve primes are also absent. |

Therefore none of (a)–(c) is a sound finite representative-level closure with
the current inputs.

## 3. Consequence that is already available, and the Frobenius gate

P5′ together with `[u0^-1]_3=[2]` already fixes, up to inversion, the nonzero
cubic subgroup and the field
`Q(zeta3,cuberoot(2))`.  This distinguishes the beta-2/beta-3 alternatives at
the sign-free subgroup/field level.  It does **not** fix the oriented generator,
the canonical marked row, or the mod-9 `k` normalization.

Because the mail makes automatic Frobenius execution conditional on literal-P5
success, that branch was not activated.  No beta verdict or NN-09/12 selection
was emitted, and the frozen observed-row count is zero.

## 4. Optional P-c: `X2=GT(N_S4)`

I did run the optional finite measurement from the 54 settled S4 witness
permutations.  The producer reconstructed 54 distinct affine pairs and the
generated group of order 54:

```text
X2 = AGL(1,Z/9) = Hol(Z/9)
|[X2,X2]| = 9
X2^ab = C6
mod-3 reduction: kernel order 9, image order 6 and nonabelian
image = S3
```

Thus an S3 quotient exists at producer-observation grade.  This optional result
is `cross_checked=false`, `verified=false`, and pending an independent checker.
It does not supply the missing arithmetic orientation or tangent scalar.

One implementation defect was caught before the final receipt was frozen.  An
initial execution stopped with `STATE_STOP X2_NOT_AFFINE_Z9` because it selected
an arbitrary order-9 affine element rather than the distinguished translation
subgroup.  The selector was repaired to use the certificate-pinned order-9
centralizer/translation subgroup.  The final execution and deterministic
replay both succeeded; no failed receipt was handed off.

## 5. Frozen producer artifacts and independent-checker handoff

| artifact | bytes | SHA256 |
|---|---:|---|
| `search/d972_p5_representative_closure_producer_v1.py` | 21,253 | `ef806819bdcd3664ba74394aaa82b916d416e2899d60bb31c478a77cb9cf2c6c` |
| `search/certs/d972_p5_representative_closure_preregistration_v1_20260823.json` | 5,850 | `90ef0301c38cfebfe6fdd0a25a343e12a2f55831495ed56463e9457a13a1ca27` |
| `search/certs/d972_p5_representative_closure_receipt_v1_20260823.json` | 5,579 | `9f15d5176d8e10217ebda048100a4049986f262be2f15ecadccb9610f369e444` |
| `search/certs/d972_p5_representative_closure_execution_manifest_v1_20260823.json` | 4,259 | `9330ff8780582ee892cfdc04334b28f9c74da7e69e49ba4fc4e3c9d8f9e06808` |

Strict checker handoff is limited to these two immutable files:

```text
search/certs/d972_p5_representative_closure_receipt_v1_20260823.json
  bytes=5579
  sha256=9f15d5176d8e10217ebda048100a4049986f262be2f15ecadccb9610f369e444

search/certs/d972_p5_representative_closure_execution_manifest_v1_20260823.json
  bytes=4259
  sha256=9330ff8780582ee892cfdc04334b28f9c74da7e69e49ba4fc4e3c9d8f9e06808
```

The producer did not open or import checker source.  A checker must use only the
receipt and manifest above as new producer material; the producer source and
preregistration are not handoff inputs.

Replay:

```powershell
python -B search/d972_p5_representative_closure_producer_v1.py --preregister
python -B search/d972_p5_representative_closure_producer_v1.py --execute
```

The second command deterministically emits the same blocker and leaves both
frozen outputs byte-identical.  No git operation, GHA/workflow dispatch,
es7ops, Lean claim, or external action was performed.
