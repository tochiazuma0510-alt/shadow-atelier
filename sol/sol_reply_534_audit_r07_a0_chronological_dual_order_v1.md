# Sol(max) reply 534 -- A0 chronological dual-order audit

## Verdict

`DUAL_ORDER_SOUND`

The 45 adjacent pivot inversions do not invalidate this dual.  Reverse
chronological order is the universally safe back-substitution order for a
generic chronologically reduced incremental echelon, but the present owner
has a stronger invariant: every stored pivot is the least coordinate in its
normalized row.  That invariant makes descending lexicographic pivot order
another valid reverse topological order.  No dual-order repair is
mathematically necessary.

## F1. Exact linear-algebra ruling

Write the stored rows in insertion order as `r_i`, with distinct pivots
`p_i`.  Lines 80--88 of the exact v12 owner first reduce a candidate through
`self.order`, then set `p_i=min(w)`, normalize its coefficient to one, and
append `p_i`.  Inductively this gives:

1. `r_i[p_i]=1`;
2. `r_i[p_j]=0` for every earlier row `j<i`;
3. `r_i[k]=0` for every coordinate `k<p_i`, because `p_i` is the minimum of
   its support.

Chronological reduction is therefore sound.  Eliminating `p_i` cannot
reintroduce an earlier pivot, since every later stored row was itself reduced
through all earlier pivots.  A nonzero final remainder has every pivot
coordinate zero and cannot lie in the row span; a zero remainder carries the
explicit reduction expression and is in the span.  Thus the target
remainder/zero test is sound independently of pivot monotonicity.

For a nonzero remainder `w`, `dual` initializes the one nonpivot coordinate
`q=min(w)` by `d[q]=1`.  In the equation for row pivot `p`, every off-pivot
coordinate smaller than `p` is absent.  Any pivot coordinate larger than `p`
has already been assigned by
`sorted(self.order, reverse=True)`, and nonpivot values were fixed at the
start (one at `q`, zero elsewhere).  The assignment

```text
d[p] = - sum_{k != p} r_p[k] d[k]  (mod 3)
```

therefore makes `d(r_p)=0`.  Later assignments occur only at coordinates
smaller than `p`, which `r_p` does not contain, so the equality remains true.
This proves that the produced dual annihilates every stored chronological
basis row.  Also `d(w)=w[q]` is nonzero; the subsequent scalar normalization
preserves all annihilation equations and makes the target pairing one.

For a generic incremental echelon possessing only item 2, the safe order is
`reversed(self.order)`.  Descending pivot order would be unsound without item
3.  For example over F3, declare chronological pivots `b,a` for

```text
r_b = b + a,       r_a = a + c,       target remainder = c.
```

Descending pivot order `b,a` produces `d(c)=1,d(b)=0,d(a)=2`, hence
`d(r_b)=2`.  Reverse chronology `a,b` produces
`d(c)=1,d(a)=2,d(b)=1` and annihilates both rows.  This is not an admissible
counterexample to the current code: its first row would receive pivot `a`,
not `b`, because the owner uses `min(w)`.

A smallest admissible inversion illustrates the difference.  Inserting
`r_1=b+c` and then `r_2=a+c` gives chronological pivots `[b,a]`.  Current
`dual(c)` is `{c:1,b:2,a:2}` and its two row pairings are `[0,0]`.
Repository-local code was not changed.  A bounded exhaustive F3 check over
all ordered pairs of nonzero rows on three coordinates found 624 rank-two
states, including 156 with a pivot inversion.  Across all 16,848 state/target
pairs, current `Echelon`, current `PackedEchelon`, and an independently coded
reverse-chronological solve agreed; all 11,232 nonzero duals annihilated both
basis rows.  This is candidate test evidence, not Lean verification.

## F2. Actual rank143 consequence and claim boundary

The inspected rank143 checkpoint is exactly 126,377 bytes /
`dff9cb181ae40abfac23ccba1b7c819ad353ecbec3825e5922e944dbe4b41b4c`.
It has 100 distinct accepted pivots, all `Q/block1/b`, and exactly 45 adjacent
lexicographic inversions.  Its rank/count/cursor are `143/100/106`; its final
dual and remainder digests are
`dcc4828c1c6ddec817bdad9c2c3f7e2f33db131593e70437e2ca14ac441123e4`
and `9eed8114d9e3172c7a11153d9c5cd6e5fc2e5184a8d6e3681cce5c82a83b4326`.

Those rows were rebuilt from the rank-43 base and inserted only through the
exact owner v12, 51,884 bytes /
`3016b6a21d9fafbf037dbb5384dcca81f49e1fa44ae45a466ff16f1fd13948b3`.
The proof above applies to every intermediate state, including the base and
all 100 appended rows.  Hence actual rank143 annihilation is not UNKNOWN;
the final dual is guaranteed to annihilate the complete generated basis even
though the checkpoint does not store enough public data for a cheap direct
final dot-product sweep.

The optional large rank43 profile checkpoint was read only for identity and
header metadata: 695,382,832 bytes /
`bc129172ad2471c5daebeb3d821f963b01c750febc3fcd606cedd8bde3032594`,
43 physical pivots with 14 adjacent inversions, and dual support 24.  Its
695 MB row payload was not materialized because the general proof makes that
heavy check unnecessary.

The exact claim boundary is:

- Each accepted literal row remains genuine and rank-raising under
  chronological reduction.  Task530's independently reconstructed literal
  rows and successful single-add gates keep the 100-row/rank-143 span prefix
  cross-checked.  Even a hypothetical bad selector dual would affect the
  search choice, not invalidate a literal row that independently reduced to
  a new pivot; no such dual defect was found here.
- The target remainder/zero decision is sound by the reduction invariant.
  The rank143 artifact has a nonzero remainder and makes no positive claim.
- The stored dual/profile and dual-guided selector are mathematically sound:
  the dual annihilates the current span, so a genuine row with nonzero direct
  pairing cannot already lie in that span.  This audit does not promote any
  result to verified status.

Thus the cross-checked rank143 prefix is not demoted.  There is no A0,
COMMON, NONMEMBER, compatible-lift, fake, or Ihara promotion.

## F3. What the two checker chains actually check

Run `33579991982` used the exact v7 checker, 3,653 bytes /
`e1b80c586985f5113b300508f6bc78d055a37243e3fd6795b8f81148b0988de1`,
through its pinned v7-to-v2 chain.  The v3 layer reconstructs every literal
row, calls the same `P["phys"].add`, calls `P["phys"].dual` through `update`,
and compares pre/post dual and remainder digests, pivots, ranks and profiles.
The v4--v7 layers add resource and frozen-prefix gates.  None iterates over
all physical rows to test the new dual's pairing after an append.

Run `33630254997` at exact head
`22eec63821ec4b64e5030b7a48dcb28480c910e8` uses v10, 33,455 bytes /
`36db2a4e5eafb9a2c6a23d0ec9d280f22503b033fcf098f1c2ee19f32db5dd78`.
V10 independently rebuilds its selector/formula/literal row, but delegates
state updates to the same pinned v3 checker layer and therefore the same v12
`PackedEchelon.dual`.  It too checks reconstructed digest/state equality and
single insertion, not an independent all-basis annihilation sweep after each
row.

Accordingly, the two checker PASS paths reproduce the dual state but do not
independently cross-check this particular linear-algebra invariant with a
non-shared implementation.  That is an evidence-coverage limitation, not a
counterexample: the short invariant proof and exhaustive bounded falsifier
show the shared routine is sound.  No change to `sorted(self.order,
reverse=True)` is required.  Replacing it by `reversed(self.order)` would be
semantics-preserving on valid owner states, but is not a mathematically
necessary repair.

## Commands and limitations

Representative bounded/read-only commands were:

```text
Get-FileHash -Algorithm SHA256 <owner/checkers/checkpoints>
python -B - <rank143 pivot metadata audit>
python -B - <complete three-coordinate F3 rank-two order/dual falsifier>
Select-String <exact v2--v7 and v10 checker chain> -Pattern dual/order
```

No implementation, GHA, git, release, claim ledger, or artifact was mutated;
no full task445/rank143 replay or heavy local production was run.  The active
lazy run is not adopted merely by this code-order ruling.

`DUAL_ORDER_SOUND`
