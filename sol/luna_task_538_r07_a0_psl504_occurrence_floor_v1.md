# Luna Task 538 -- exact PSL(2,8)-504 occurrence floor for R07 A0

## Role and objective

You are Luna.  Implement and run the smallest exact finite quotient test
described here.  This is a bounded mechanical computation, not a redesign of
the physical A0 owner.  The objective is to decide the full correction-image
membership after projecting Fable's `Q0` floor further to its 9-point simple
quotient `G` of order 504.

Write your report to
`sol/luna_reply_538_r07_a0_psl504_occurrence_floor_v1.md`.

## Frozen inputs

- `scratchpad/a0_paper_words_v1.json`, SHA-256
  `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893`;
- `scratchpad/fuda1_a0_rmax_data.g`, SHA-256
  `625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba`;
- `scratchpad/a0_paper_coarse_v2.py`, SHA-256
  `d2844ed315b6e7702a841ccd06a210d6f2e90b956161a2c132bf4d9a66daacd8`,
  for conventions only; do not import it as a helper;
- `sol/fable_reply_r07_a0_paper_closure_v1.md` and
  `sol/proof_r07_a0_seed12_coarse_obstruction_live_bridge_v436.md`;
- `sol/proof_r07_a0_psl504_occurrence_floor_v437.md`, which is the precise
  paper specification and proves Fox rank at most 505 and combined
  Fox-plus-N rank at most 507;
- Task537's audit reply is a mathematical precondition.  If it does not say
  that all five Nielsen actions descend through the same characteristic
  order-2916 kernel, stop claims-false and report the exact obstruction.

## Files in scope

Create only:

1. `search/d972_r07_a0_psl504_occurrence_floor_v1.py` (producer);
2. `search/check_d972_r07_a0_psl504_occurrence_floor_v1.py` (independent
   checker, no import of the producer and no shared new helper);
3. the designated Luna reply.

No workflow/driver is wanted unless the bounded run actually proves too
large locally.  Do not touch the old A0 owners, checkpoints, CI workflow, or
Fable artifacts.

## Mathematical model

Parse the two degree-36 generators `q01,q02` and restrict them to points
`1..9`.  With zero-based Python permutations and Fable's product convention,

```text
pmul(a,b)[i] = b[a[i]].
```

Enumerate `G=<q01,q02>` exactly by BFS and require `|G|=504`.  The source
letters are `x -> q01`, `y -> q02`.  PB3 has

```text
a=A12 -> q01,
b=A13 -> (q02*q01)^-1,
c=A23 -> q02,
z=abc -> 1.
```

Use the six separately tagged PB3 occurrences, in this order:

```text
H1: fxy, fxz, fyz
H2: fux, fxy, fuy
z=x^-1 y^-1,  u=y^-1 x^-1.
```

For a source kernel word `c`, form in each occurrence the left-prefix Fox
gradient of the substituted word embedded by `x->a, y->c`, then apply the
coarse PB3 normal form

```text
h e_a -> e_zaug - (h*a)e_b - (h*a*b)e_c,
h e_b -> h e_b,
h e_c -> h e_c.
```

Call the resulting six-tag vector `J_G(c)`.  Append the two normalized
exponent keys `(exp_x(c)/18, exp_y(c)/18) mod 3`.  Require divisibility by 18
for every registered seed.

For each source letter `s in {x,x^-1,y,y^-1}`, define `rho(s)` on a tagged
row by left translating each occurrence's `b,c` group keys by the image of
`sigma_o(s)`; its `zaug` and both exponent keys are fixed.  Close the 44
registered seed vectors under these four actions by the exact invariant-span
queue: enqueue every rank-raising seed; apply four actions only to a retained
basis/frontier vector; insert every rank-raising child and continue to
exhaustion.  There must be no depth, word-length, state-count, or time
truncation in a positive/negative terminal.

The six Fox components factor through a 505-dimensional relation module,
but normalized exponent is a separate two-dimensional map: seed 1 is zero
in that mod-3 relation module while its normalized N value is nonzero.
Therefore the safe combined rank bound is 507 and a valid exhausted run has
at most `44 + 4*507 = 2,072` insertion attempts. Treat a larger rank as an
invariant failure, not as a reason to build a larger engine.

The fixed aggregation `L_g` from tagged occurrence rows to the two physical
coarse blocks is:

```text
H1 = + J_fxy
     - left(g_yz) J_fxz
     + left(g_yz) J_fyz;

H2 = - left(g_uy * g_xy^-1) J_fux
     - left(g_uy)            J_fxy
     + left(g_uy)            J_fuy.
```

Here `g_o` is the image in `G` of the corresponding substitution of the
frozen word `g760`.  `L_g` carries the two exponent keys unchanged.

Before closing the orbit, require for all 44 identity seeds that this
occurrence formula agrees entry-for-entry with the direct Fable-style
difference

```text
physical_G(g760 * r_i) - physical_G(g760),
```

computed independently inside the producer.  Also require both base hexagon
words evaluate to identity, PB3 boundary rows die, and all seed occurrence
words evaluate to identity in `G`.

After occurrence closure exhausts, apply `L_g` to every retained occurrence
basis row, build its complete image span, and test the projected target
`-physical_G(g760)` including both zero target exponent keys.

## Required terminal and certificate

- If target is outside the exhausted image, return
  `PSL504_FLOOR_NONMEMBER` plus a normalized sparse dual.  Directly check the
  dual on the target, every image-basis row, and the 44 seed columns.  This is
  a candidate exact A0 NONMEMBER separator pending independent checker.
- If target is inside, return `PSL504_FLOOR_MEMBER` plus coefficients in the
  image basis and a source seed/conjugation/product DAG whose direct expansion
  replays the projected equation.  This is only a quotient MEMBER and not A0.
- Resource/interruption before invariant-span exhaustion is
  `UNKNOWN_RESOURCE`, with every A0/COMMON/NONMEMBER/fake/Ihara flag false.

The result JSON printed by both programs must include: all frozen hashes,
group size, occurrence ambient key count, seed rank, exhausted correction
rank, number of action attempts and rises, physical image rank, target
pair/remainder digest, terminal, and explicit downstream claim flags.

## Independent checker

The checker must reparse the two frozen inputs and rebuild the group,
substitutions, Fox rows, four actions, invariant closure, aggregation and
membership without importing producer code or accepting its echelon/dual.
Use a different group enumeration and/or pivot order.  It must reject at
least mutations of: one seed letter, one occurrence sign, one actor, one
target coefficient, claimed group size, claimed closure rank, one dual
coefficient, and a premature queue stop.

Run producer and checker locally as one process each.  This quotient should
be small; do not add multiprocessing, a large SELFTEST layer, checkpointing,
or GHA transport unless measured necessity forces it.

## Claim boundary

A checker-confirmed `PSL504_FLOOR_NONMEMBER`, together with Task537's
descent theorem, is an exact finite obstruction to the full A0 equation and
may be reported as cross-checked `A0 NONMEMBER` (not Lean-verified).  It is
not by itself a fake/Ihara witness.  A floor MEMBER has no such promotion.
