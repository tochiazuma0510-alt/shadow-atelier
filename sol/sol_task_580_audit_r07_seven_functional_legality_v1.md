# Task 580 — independent audit of v457 seven-functional legality

Role: Sol(max), adversarial mathematical auditor. Do not implement, run a
large search, edit v457, or alter any file except the designated reply.

Read completely:

- `sol/proof_r07_first_rung_seven_functional_legality_v457.md`
  (7,682 bytes, SHA-256
  `dbf122928e2e766893d49ef24d22465249a502754641e34ad66af936d92b808b`);
- v399, v444, the repaired v456, Task578, Task540 F3/F4/F6, Task575 F9,
  Fable v2 errata R2/R3, and v160's augmented-echelon warning.

Audit every claim, with special attention to:

1. whether projection from \(\operatorname{im}(J,\nu)\) to \(J(\Omega)\)
   really has kernel canonically \(E_2=\nu(\ker J)\);
2. whether the pinned compact exponent rows prove \(\nu:\Omega\to k^2\) is
   onto at this exact source;
3. well-definedness, surjectivity, and kernel of
   \(\bar\nu_2:K_2\to k^2/E_2\), including the multiplicative/additive
   translation in the proof of \(S_2=J(\ker\nu)\);
4. whether five \(\tau_2\) rows plus \(2-e_2\) extended normalized rows cut
   out exactly \(S_2\) in all of \(Z_2\), rather than only an isomorphic
   quotient;
5. the identification of the full precision-six v444 module with
   \(\operatorname{im}(J,\nu)\), and whether its dimension is the sum of the
   sealed old rank 2,014 and all six transition-defect ranks;
6. whether each positive transition block is legitimately bounded by the
   repaired v456 liftable-cycle grade, so every \(\delta_d\) is nonnegative;
7. all arithmetic:
   \(\dim K_2=54,428\), later cap sum 46,374,
   later actual sum \(46,369+e_2\), and total deficit \(5-e_2\);
8. whether the lower bound 12,090 on grade two follows from only the global
   deficit budget;
9. whether the NONMEMBER use of a constrained Cayley-cycle dual is exact
   without seed ancestry, and whether MEMBER still correctly requires a
   word-bearing conversion.

Do not infer \(e_2=2\) from rank \(\nu=2\); v160 explicitly forbids that.
Try to construct a counterexample to every short exact sequence and to the
precision-rank telescoping. Measured rank agreement may be used only where
v457 explicitly invokes the sealed source ranks, never as proof of v456.

Write only:
`sol/sol_reply_580_audit_r07_seven_functional_legality_v1.md`.

Give PASS, PASS_AFTER_REPAIR, or FAIL; state exact minimal repairs and whether
the 3..5 deficit budget and 5..7 functional theorem survive. No A0, COMMON,
compatible lift, fake, Ihara, or Lean verification may be promoted.

`verified=false`.
