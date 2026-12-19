# Luna task 157bn — close the minimal theorem premises for q5 direct terminal A

## Role / objective

You are Luna, an independent adversarial mathematics auditor.  Audit and, if
possible, close the **minimal semantic/theorem bundle** needed to promote a
checker-PASS q5 zero row from the current exact Burau tuple scan to terminal
B4-A.  This task is deliberately narrower than the older typed-refinement
audits: read `sol/luna_reply_157bk_q5_direct_obstruction_reaudit.md` first.

The direct argument does **not** need an isolated PB4 source, raw 158, a
complete 324-row membership list, or prior knowledge that the failed row is
outside arithmetic.  Do not reintroduce those stronger requirements.

## Claims to prove or refute, one by one

1. `build_roof()` in `search/d972_b4_burau_fiber_v4.py` is the exact marked
   quotient map `r:F2 -> PB3/M` for
   `M=K^(9) intersection N_S4`, with generator/orientation conventions bound
   to the paper and frozen construction—not merely a group of the same order.
2. The 972 frozen `(m,key)` rows are exactly the elements of the relevant
   target group `X=GT^heart(M)` (or the exact notation actually justified),
   with no duplicate/omission and with the row's `f` coordinate equal to the
   roof value used by v4.  Distinguish finite enumeration/cross-check from a
   theorem identity.
3. The five displayed A.18 substitutions followed by the unreduced Burau
   representation are literal finite homomorphisms of the profinite PB4
   pentagon, with the v4 defect orientation equal to the identity forced by
   a genuine `widehat GT` element.
4. For `I=im(widehat GT -> X)` and the arithmetic Galois image `A`, establish
   exactly what is already theorem-level about `A <= I <= X`, `I` being a
   subgroup, `|X|=972`, and `|A|=324`.  Revisit
   `sol/luna_reply_157ae_arithmetic_subgroup_recovery.md` and
   `sol/luna_reply_157ah_arithmetic_key_bridge.md`: explain whether their
   missing explicit 324-key list blocks this **order-only** index-3 argument.
   It should not be demanded unless the inclusion/order theorem itself also
   lacks proof.  A q5-zero row is automatically outside `A` if `A<=I`, so no
   row membership oracle is needed.
5. If all four pass, write the exact short proof:

   ```text
   one complete q5 fiber has no identity pentagon image
   => its target t is not in I
   => I != X
   => A <= I <= X and [X:A]=3 imply I=A
   => all 648 non-arithmetic shadows are fake (B4-A).
   ```

   If any premise fails, name the **first irreducible missing theorem/data**
   and the smallest non-heavy repair.  Do not substitute metadata digests.

## Sources / rigor

- Read the relevant definitions and theorem statements in the original PDF
  using page images whenever a formula is decisive; text extraction is only
  for search.
- Audit current `provenance/CLAIMS.md`, `docs/week1-定義ノート.md`, current
  `sol/sol_reply_152_pushback.md` (especially section 13.3), and all cited
  roof/K9/S4 enumeration certificates/replies.
- Keep the distinction candidate / cross-checked / Lean-verified.  This is a
  paper theorem audit; do not call it Lean-verified.
- No local GAP, heavy producer, Git, push, or GHA.

## Allowed output

Only `sol/luna_reply_157bn_q5_terminal_premise_closure.md`.  Do not modify
other files.  End with exactly one of:

```text
Q5_TERMINAL_PREMISE_BUNDLE_PASS
Q5_TERMINAL_PREMISE_BUNDLE_BLOCKED_<short_reason>
```

Include exact page/equation/file-line citations and SHA256 of the reply.
