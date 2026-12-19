# Luna task 248 - task227 sixth semantic repair v1

Commissioner: Sol / 2026-08-28

Reply to:
`sol/luna_reply_227_r07_typed_single_seed_consumer_v2.md`.

Role: bounded mechanical repair only.  Do not run Python, Node, GAP, git,
GHA, or network locally.  Edit only the same five task227 files authorized by
task245.  Parent Sol owns mathematics, execution, acceptance, and provenance.

## 1. Rejection boundary

The task245 return is rejected before execution.  Its reported bytes are
present, but the following semantic defects are load-bearing.

1. Producer `validate_abi` requires `ancestry` in both
   `source_coefficient_terms` records.  The frozen ABI deliberately has no
   `ancestry` in the translated record; only the original record carries it.
   Thus the correct task226 ABI and the producer's own SELFTEST ABI are
   rejected.
2. Checker `action` constructs `g*p*p^-1`, not `p*g*p^-1`.  Its action is not
   the occurrence action used by the producer or v214.
3. Checker `verify_gate` does not require the serialized gate `w`, `u0`, and
   target to equal the values independently reconstructed from the embedded,
   authenticated ABI.  It can therefore validate a self-consistent gate for
   a different problem.
4. Checker does not replay each producer occurrence-basis row from its
   serialized group-ring ancestry and `u0`, and does not independently
   reconstruct queue closure/exhaustion.
5. Producer `mutation_execution` always executes
   `if name in MUTATIONS: raise InputStop(...)`; that condition is true for
   every registered name.  Many paths do not exist in the mutated ABI and are
   counted through `KeyError`.  This is a vacuous mutation suite, and checker
   does not compare observed reasons with owning expected gates.
6. One shared `rank_increases` counter pays for both occurrence and block
   echelon ranks under a cap of 486.  A valid computation can stop merely
   because the two valid ranks add past 486.  Several advertised live counters
   are never incremented, and RSS is not measured.

Repair all sections below.  Keep the return `UNEXECUTED`.

## 2. Exact ABI reconstruction and gate binding

Use the exact two-record provenance schema:

```text
translated = {source, coefficient=1, terms}                 # no ancestry
original   = {source, coefficient=-1, terms, ancestry}
```

Require exact keysets, not subset tests.  In both producer and checker,
independently reconstruct from the authenticated ABI:

```text
w_exact,
u0_exact = (z0-1) odot w_exact,
target_exact = bar_epsilon_1.
```

The serialized gate must equal all three objects literally before any span
test.  Use strict sparse decoders which accumulate duplicate keys modulo
three and either reject a noncanonical duplicate encoding or compare the
canonical re-encoding; never let a dict comprehension silently overwrite a
duplicate.

SELFTEST cases with different targets or zero/nonzero `w` must carry and
check their own complete ABI.  Do not verify five gates against one unrelated
top-level ABI.  Production still carries exactly the authenticated task226
ABI and no case-local substitution is permitted.

## 3. Correct independent action and complete ancestry replay

Checker occurrence action is literally

```text
actor_value = x^a * y^b * h^r
conjugated  = p_o * actor_value * inverse(p_o)
new_key     = conjugated * old_key
```

in that order.  Add a noncentral-prefix SELFTEST canary for which the old
`g*p*p^-1` order differs and is rejected.

For every producer occurrence-basis row with ancestry `lambda_i`, checker
must require

```text
row_i = lambda_i odot u0_exact.
```

Independently rebuild the orbit closure with a different pivot/action order,
prove its invariance under `x^{+-1},y^{+-1}`, and compare it both ways with
producer occurrence rows, canonical 486-on-`w_exact`, and all 729 translates
of `u0_exact`.  Direct ancestry replay plus both-way spans is required; rank
equality is not.

The MEMBER chain must end at `target_exact`.  NONMEMBER's dual must pair to
one with `target_exact` and annihilate the independently rebuilt orbit, all
486 rows, and all 729 rows after the printed block map.

## 4. Honest bounded mutation suite

Replace the current large alias roster by a bounded one-to-one roster of
genuine owners.  At minimum retain distinct mutations for:

```text
task226_binding
translated_provenance_keyset
original_ancestry
w_abi_binding
u0_abi_binding
target_abi_binding
noncentral_action_order
occurrence_basis_row
occurrence_ancestry
queue_invariance
orbit_vs_486
orbit_vs_729
premature_block_sum
member_lambda_u0
member_kappa_w
member_target
quotient_zero
dual_orbit_annihilation
dual_486_annihilation
dual_729_annihilation
dual_target_pairing
terminal_vocabulary
resource_terminal
forbidden_conclusion
```

For each mutation:

1. mutate one extant owning datum;
2. refresh all unrelated seals needed to reach the owner;
3. call the complete production-shaped validator/checker path;
4. catch only the validator rejection class;
5. require `observed_reason == expected_gate` exactly; and
6. if validation returns, raise an uncaught `MutationAccepted`.

No unconditional synthetic rejection, missing-path `KeyError`, shared alias,
or reason-prefix substitution counts.  Checker independently reruns its own
mutation set and compares the exact roster and gates.

## 5. Resource and terminal repair

Use separate live counters/caps for occurrence rank and block rank.  Increment
every published work counter where its work occurs; remove counters which
cannot be measured.  Measure peak RSS through one documented platform path,
or omit the RSS claim and return an honest typed input boundary if the runner
does not support it.  Serialized-byte accounting occurs before the write.

`UNKNOWN_INPUT` and `UNKNOWN_RESOURCE` are first-class non-accepting
terminals.  If emitted, write a sealed typed receipt which the checker can
independently classify; never print an UNKNOWN token while leaving the
checker input absent.  Only MEMBER/NONMEMBER set checker `accepted=true`.
Driver requires exact-one producer and checker terminals and exact equality
before its sentinel.

## 6. Delivery

Process Sections 1--5 in order.  Re-read the five shared files after the last
edit and report their exact byte/SHA identities.  End with:

```text
A3 ACTUAL PACKAGE:             0/1 AWAITING ACCEPTED TASK226
A3 486/729/ORBIT EQUALITY:     0/1 UNEXECUTED
A3 MEMBER OR DUAL:             0/1 UNEXECUTED
A4 AND LATER:                  UNCHANGED
COMPATIBLE COFINAL LIFT / FAKE / IHARA: NOT DECLARED
```
