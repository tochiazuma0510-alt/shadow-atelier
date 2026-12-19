# Luna task 157cl — recover the marked B4 arithmetic Frattini detector

## Role and priority

You are Luna.  This is the highest-priority mathematical/data audit for the
current B4-B route.  Do not run local GAP, Git, or GHA.  You may use small
read-only Python/Node checks outside the repository.  Modify only the reply
file named below.

## Context

The accepted finite roof has

```text
X = ML(M), |X|=972,
Phi(X)=3V, |Phi(X)|=9,
A=arithmetic image <= X, |A|=324,
A <= I_K <= X for every isolated K<=M.
```

Task 157ck proves that one literal-A.18 typed `t in I_K\A` replaces the old
325-lift gate, but the repository does not yet have an authenticated marked
outside detector.  Since `Phi(X)<=A`, it is enough to recover

```text
A/Phi(X) <= X/Phi(X),  orders 36 <= 108,
```

or equivalently the marked coset action `rho_A:X->S3` with its distinguished
stabilizer point.  Scalar order data are not enough.  The previously proposed
`A=(V semidirect <h^3>) x C2` is false under the accepted full cyclotomic
projection, and 157ck proves `h^2 in A`.

## Read completely

- `docs/研究目的.md`
- `docs/week1-定義ノート.md`
- `docs/notes/triad972_canonical_addendum_v2.md`
- `docs/notes/cex_structure_audit_v1.md`
- `sol/luna_reply_157ae_arithmetic_subgroup_recovery.md`
- `sol/luna_reply_157ah_arithmetic_key_bridge.md`
- `sol/luna_reply_157bt_q5_premise_reconciliation.md`
- `sol/luna_reply_157bu_utl_group_theory.md`
- `sol/luna_reply_157ck_b4_surgery_torsor_power.md`
- every directly referenced canonical 972 certificate/schema and the relevant
  primary-paper pages needed to identify the arithmetic restriction map

Do not read the Desktop file `立上設計まとめ.txt`.

## Required adjudication

1. Determine whether existing authenticated field/canonical data already
   determine the marked subgroup `A/Phi(X)` or the marked `S3` coset action.
   Trace exact coordinate conventions and cite file fields/pages/lines.
2. Resolve the apparent `W_+` versus `W_-` Kummer-line ambiguity.  Check
   whether a signed Kummer relation, chosen roots, restriction map, or braid
   marking already selects one line.  Do not infer it from degrees alone.
3. If recoverable, give an explicit lossless Boolean membership algorithm on
   canonical 972 roof keys, reduced if possible to the 108-element Frattini
   quotient.  State an independently replayable certificate contract.
4. If not recoverable, identify the smallest exact missing datum/theorem and
   the cheapest rigorous way to obtain it (paper extraction, exact field
   computation, or a sealed GHA computation).  Give a finite implementation
   plan and expected state size; do not merely say “compute A”.
5. State whether the B5 embedding/stabilization method can transport this
   detector without losing the distinguished arithmetic stabilizer, and cite
   the exact functoriality hypothesis required.

Separate proved facts, authenticated data, candidate inferences, and UNKNOWN.
Do not call anything verified unless Lean-checked.

## Output

Write only:

- `sol/luna_reply_157cl_b4_arithmetic_frattini_detector.md`

End with exactly one token:

- `B4_ARITH_FRATTINI_DETECTOR_RECOVERED`
- `B4_ARITH_FRATTINI_DETECTOR_CONDITIONAL`
- `B4_ARITH_FRATTINI_DETECTOR_MISSING`
