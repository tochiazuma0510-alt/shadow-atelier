# Root R07 P1 v4 launch and v507 scope result

Date: 2026-09-04

## Canonical P1 launch

- Task784 verdict: `PASS_CANONICAL_P1_LIFT_V7_INPUT_SIZE_REPAIR`.
- Released commit:
  `af6df45eba857234d5b6576e4bd0d0b86eac2181`.
- Fire token:
  `[fire-r07-canonical-p1-degree2-lift-v4]`.
- Actual workflow run/attempt: `33829243641/1`.
- Actual job: `100888477356` (`canonical-degree2-lift`).
- URL:
  `https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/33829243641`.

At recording time the job had passed setup, source authentication, bounded
selftest, and accepted-checker staging, and was downloading the exact prepare
parent.  No canonical P1 terminal is claimed before the actual producer and
receipt gates finish.

## Paper scope repair

Task783 passed the direct full-signature target factorization (v500) and the
separate precision-two factorization (v471), but required restricting the
emitted representative section to the nonzero support of the fixed source
vector.  The repair is recorded in
`proof_r07_signature_bucket_source_ancestry_split_v507.md`:

\[
 qj_\mu=\iota_\mu,\qquad
 D_*j_\mu=\overline D_*\iota_\mu,\qquad
 D_*\mu=D_*j_\mu(q\mu).
\]

The representative is target-computational only.  The immutable exact source
vector and authenticated ancestry must remain a separate track.  The exact
origin/path-to-legal-literal compiler and same-owner materializability remain
open finite gates; no A4, compatible lift, fake, or Ihara conclusion follows
yet.

```text
P1_V7_INPUT_SIZE_REPAIR_AUDIT=PASS
P1_V4_ACTUAL_RUN=33829243641/1
P1_V4_ACTUAL_JOB=100888477356
P1_V4_HEAD=af6df45eba857234d5b6576e4bd0d0b86eac2181
P1_CANONICAL_LIFT_TERMINAL=pending
V507_TARGET_FACTORIZATIONS=PASS_WITH_SUPPORT_SCOPE
SOURCE_TO_LITERAL_COMPILER=open
SAME_OWNER_MATERIALIZABILITY=open
FAKE_IHARA=not_claimed
verified=false
```
