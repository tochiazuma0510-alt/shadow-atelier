# Luna task 157bz — B4-B one-lift compactness bridge

## Objective

Support the active B4-B proof route independently of the finite-obstruction
campaign.  Because the accepted chain gives

`A <= I <= X`, `|A| = 324`, `|X| = 972`,

one rigorously constructed lift of any frozen row in `X \ A` already forces
`I = X`.  Determine the exact finite-stage statement needed to construct such
a profinite lift by compactness along a nested cofinal family of characteristic
subgroups/refinements.

Reconcile this with the current “325 actual lifts / chief factor / obstruction
module / power map” proposal.  In particular decide, without handwaving:

1. what the finite nonempty sets are and what their transition maps are;
2. whether mere nonemptiness at every stage suffices, or whether compatible
   bonding/surjectivity must be proved;
3. how 325 lifts at one stage forces a nonarithmetic lift there, and precisely
   what must be repeated at the next chief stage;
4. which first chief factor/module and which braid power substitution is the
   strongest currently supported candidate;
5. what finite certificate a GHA computation would have to emit so Sol can
   prove the inverse-limit conclusion.

Use only primary-paper statements and accepted repository ledger/notes.  The
recent B4-to-B5 paper mentioned in the project literature may be used only
after checking the actual PDF statement; do not infer a theorem from a memo or
filename.  Do not assert that finite all-pass observations prove B.

## Deliverable and discipline

Write only `sol/luna_reply_157bz_b4b_compactness_bridge.md`.  End with exactly
one of `B4B_COMPACTNESS_BRIDGE_READY` or `B4B_COMPACTNESS_BRIDGE_BLOCKED`.
No implementation, GAP, GHA dispatch, git operation, or other file change.
