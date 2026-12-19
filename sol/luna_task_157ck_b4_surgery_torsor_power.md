# Luna task 157ck — B4 surgery × torsor × power compression

## Role

You are Luna, performing an independent hostile mathematical audit. Do not
implement, run GAP, use Git/GHA, or modify any file except the reply below.

## Question

Determine whether the repository's accepted surgery/TORSOR/SUBTOR machinery
can compress the current B4-B chief induction from “325 distinct typed lifts
at every stage” to “one authenticated outside typed lift at every stage”.

Read completely:

- `docs/notes/cex_structure_audit_v1.md`
- `docs/notes/set_surgery_vetting_v1.md`
- `docs/notes/surg_torsor_universality_note_v1.md`
- `docs/notes/triad972_canonical_addendum_v2.md`
- `sol/luna_reply_157ao_power_325_chief_induction.md`
- `sol/luna_reply_157bu_utl_group_theory.md`
- `sol/luna_reply_157bt_q5_premise_reconciliation.md`
- `sol/luna_reply_157bz_b4b_compactness_bridge.md`
- `sol/luna_reply_157ae_arithmetic_subgroup_recovery.md`

Use the accepted framework premises

```text
X = ML(M), |X|=972,
A = arithmetic image <= X, |A|=324,
for every isolated K<=M, A <= I_K := im(ML(K)->X) <= X.
```

## Required adjudication

1. Prove or refute the precise B4 torsor lemma: if a single fully typed
   `t in I_K \ A` exists, then the free left A-orbit `A*t` plus A forces
   `I_K=X`; state exactly which group/paper hypotheses are used and whether
   ordinary TORSOR/SUBTOR is needed or this is simpler group theory.
2. Decide whether this really replaces the 325 gate in the cofinal chief
   induction and finite-fibre compactness argument. Check fixed-root recovery,
   transition compatibility, and whether different outside seeds at different
   levels are harmless once each `I_K=X` is proved.
3. Audit whether the frozen marked structure
   `X=((C9^2) semidirect C6) x C2`, the canonical addendum, and the accepted
   arithmetic field data determine the actual subgroup A or at least an exact
   one-bit/crown/Frattini outside detector. In particular decide whether one
   may identify A with
   `(C9^2 semidirect <h^3>) x C2`, or certify `h^2 notin A`, without inventing
   an unproved normality or row-membership theorem.
4. State the exact combined finite chief-step target: what a power/norm
   construction must output to provide the one outside seed, including the
   literal A.18 typed gate. Separate what surgery/torsor supplies from what it
   cannot supply.
5. Give the shortest honest theorem chain to B4-B if the outside detector is
   available, and the smallest missing theorem/data if it is not.

Do not accept scalar counts as an explicit membership map, do not assume A is
normal merely from index 3, and do not call a candidate computation verified.

## Output

Write only:

- `sol/luna_reply_157ck_b4_surgery_torsor_power.md`

End with one exact token:

- `B4_SURGERY_TORSOR_POWER_PASS`, or
- `B4_SURGERY_TORSOR_POWER_CONDITIONAL`, or
- `B4_SURGERY_TORSOR_POWER_FAIL`.
