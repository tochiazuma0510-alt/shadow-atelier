# Luna task 162: 616-letter E4 onto and affine-RHS rebuild v2

Date: 2026-08-26

Role: Luna implementation / finite computation.  Heavy production and all
large Python work must run once on GHA, not in parallel on the local machine.

Requested reply:
`sol/luna_reply_162_r07_e4_onto_affine_rhs_v2.md`

## 1. Objective

Starting from the exact 616-letter signed word

\[
w_{23}=w_2(w_3^{-1}w_2)^8,
\qquad
\operatorname{SHA256}=3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90,
\]

build the first **fresh**, base-specific input for the relative-Frattini-3
successor computation.  Close the finite E4 onto gate using v88 and rebuild
the initial affine Fox/membership right-hand sides at the 616 base.  Do not
inherit the old 20-letter inverse tuple, target-6 RHS, fixed B1 block, dual,
or stable hashes.

This task prepares and, if resources permit, executes the first 616-specific
registered-family solve.  It does not claim that the registered family is the
full \(J_H/J_\Phi\), and it does not claim cofinality or an Ihara witness.

## 2. Read and pin

Read completely and bind exact SHA/bytes for:

- `sol/luna_reply_162_r07_relfrat3_actual_class_v1.md` and its producer,
  checker and receipt;
- `sol/proof_r07_literal_basechange_retarget_v86.md`;
- `sol/proof_r07_goursat_nakayama_onto_v88.md`;
- `sol/luna_reply_157dl_b345_relfrat3_fox.md`;
- `sol/luna_reply_157em_b345_target6_dual_colgen.md` and its producer/checker;
- the authenticated q3 artifact and the independent p2/p3 run
  `32808165839`.

Existing versioned files are immutable.  New producer/checker/driver/receipt
paths must contain `r07_616` and a new version.

## 3. Literal E4 onto certificate

Construct the six printed source words \(S_i(w_{23})\) on the frozen side and
evaluate them in the actual matched E4 object.  Output all of:

1. all eleven PB4 relators evaluated at \((S_i)\), with exact identity
   values and hashes;
2. a fresh subgroup-generation certificate for their Q4 projections;
3. the explicit matrix of their images in
   \(\Pi_4[3]/\Phi(\Pi_4[3])\), its basis convention, rank and full-span
   certificate;
4. the authenticated direct-product binding
   \(E_4=Q_4\times\Pi_4[3]\) and \(|Q_4^{ab}|=32\);
5. the v88 conclusion `E4_source_endomorphism_automorphism=true` only if
   items 1--4 pass.

The 27 exponent-seven ST/TS scan from v1 is an optional compact positive
certificate.  An empty registered 27-family must not fail the v88 path.
Do not require the inverse to be of GT-shaped `source_words_m0(g)` form.

## 4. Fresh affine problem

With the same 616 base and source tuple, regenerate rather than patch:

- every literal hexagon/coface target word in the registered 33-target order;
- the initial target values and raw left-Fox gradients;
- the six source roots, parents, sections and recovery manifest;
- B0 and the first complete 11-relator D2 block B1;
- all 109 base/direction rows for the registered 108 seed family;
- target names, target boundaries, multiplication side, inverse/sign order,
  and every dependent digest.

Target 6 is exactly `hexagon_1_coface_0`, component 4; it is not the ordered
pentagon.  Keep the left-Fox membership complex distinct from the literal
arity/coface A.18 map.  Separately output the literal two-hexagon residual and
ordered A.18 value at E4, and state explicitly whether the v72 normalized
Brunnian class can already be typed.  Do not call a Fox dual an A.18 class.

First compare the freshly rebuilt registered target-6 system against the old
one and require at least one base-dependent digest/value to differ, in accord
with v86.  Equality is an integrity stop unless losslessly explained by a
proved chain conjugacy.

## 5. Solve and completeness discipline

If the fresh system is ready, run the registered 108-family target-6 solve
with complete-D2 column generation, reusing only the generic sparse reducer,
correlation and transaction algorithms.  Producer and checker must rebuild
the 616 data independently.

- A consistent result must materialize coefficients and a correction word,
  then directly replay target 1 through target 6, the R07 mark, p2/p3 settled
  values, the E4 onto certificate and all currently available side gates.
- A full-D2 separator excludes only the registered 108-dimensional family at
  target 6 for this pinned prefix.
- Resource exhaustion is `UNKNOWN`.
- No empty registered-family result is a full \(J_H/J_\Phi\) obstruction.

Do not proceed silently to targets 7--33.  If target 6 is solved, serialize a
clean handoff which makes the next target ordinal explicit.

## 6. Independence and execution

Provide a producer, an independent checker importing no producer helper, and
a GHA driver which emits exactly one final marker.  Required mutations:

- one PB4 relator;
- one Q4 generator image;
- one \(\Pi_4[3]/\Phi\) matrix entry;
- one coface sign/order;
- multiplication side;
- the 616 signed-word hash;
- one target-6 raw gradient;
- one p2/p3 settled value.

Only syntax/compile/selftest/preflight may run locally, serially.  The parent
Sol session will commit the exact files and dispatch production on GHA.

Use exclusive terminals:

```text
R07_616_E4_ONTO_AFFINE_RHS_READY
R07_616_TARGET6_REGISTERED_CORRECTION_PASS
R07_616_TARGET6_REGISTERED_FULL_D2_SEPARATOR
R07_616_E4_NOT_ONTO_ONE_PREFIX
R07_616_AFFINE_UNKNOWN_RESOURCE
R07_616_AFFINE_INPUT_STOP
```

Every terminal must include `full_JH_over_JPhi_complete=false` unless a new
independent finite-presentation proof actually proves otherwise.

