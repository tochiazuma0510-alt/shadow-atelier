# Luna task 157bb — exact deletion naturality or finite obstruction

Act as Luna.  Continue from the addendum in
`sol/luna_reply_157ay_isolated_nested_pair.md`, but do not assume its missing
condition (D).  Decide (D) by an explicit algebraic derivation.

For a charming B4 shadow represented by `(m,f)`, use the primary formulas for
`T^(PB4)`, the six pure generators, and the four ordered strand-deletion maps
`d_i: PB4 -> PB3`.  For every `i`, compute

```text
d_i o T^(PB4) : PB4 -> PB3/(induced kernel)
```

on all six pure generators.  Determine whether it kills `ker d_i` and, after
factoring through `d_i`, equals a genuine/charming PB3 shadow map
`T^(PB3)_(m_i,f_i)` up to a fully specified automorphism or conjugation.  Do
not infer this from operadic coface naturality: deletion is a different
direction and is only defined on pure braids here.

Apply the result specifically to

```text
C_Q = intersection_i d_i^(-1)(N_Q),  Q in {P=PSL(2,8), E},
```

where the product maps are expected to be onto.  If universal naturality is
false, give the first explicit generator-level defect and decide whether the
finite quotients P and E kill it for every charming shadow at `C_Q`.  A finite
repair may enumerate exact pair classes, but it must cover *all* charming
shadows, replay the equations, and may not use a raw representative-only
test.  Do not launch local GAP, Git, or GHA.  Small helper-independent
symbolic Python outside the repository is allowed if useful.

If (D) is proved for Q, combine it with B3 isolatedness to give the complete
kernel argument proving `C_Q` isolated.  State separately whether an isolated
ambient 972 B4 roof is still missing.

Write only `sol/luna_reply_157bb_delete_naturality_exact.md` and end with one
of:

```text
PASS_DELETE_NATURALITY_AND_CORE_ISOLATION
PARTIAL_DELETE_NATURALITY: <exact Q and remaining finite gate>
BLOCKER_DELETE_NATURALITY: <first explicit defect or missing datum>
```
