# Luna Task 545 — bounded canonical/checker repair of the PSL504 literal payload

Role: Luna implementation only. Process every numbered section. Do not change
files outside the four designated outputs. Do not commit, push, dispatch GHA,
use es7ops, rerun the Task538 closure, or run in parallel with another local
Python computation.

## 1. Inputs and exact scope

Read in full:

1. sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md
2. sol/luna_reply_541_r07_a0_psl504_member_payload_lift_v1.md
3. search/d972_r07_a0_psl504_member_payload_lift_v2.py
4. search/check_d972_r07_a0_psl504_member_payload_lift_v2.py
5. search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json
6. scratchpad/a0_v2_floor.py, especially fox_abc and coarse_class
7. scratchpad/a0_v2_words.json

Pin the v2 certificate exactly at 9,701 bytes and SHA-256
29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2.
Pin a0_v2_words.json at 106,133 bytes and SHA-256
fb191e30d269b5392acbebfce914905eeb0d10ed4292eac31bbbc928ae62612.
This task repairs only durable canonicalization/checker gates. Task543 already
found the underlying 553-term equation mathematically sound.

## 2. Canonical v3 producer

Create search/d972_r07_a0_psl504_member_payload_lift_v3.py.

Consume the pinned v2 certificate. Freely reduce every conjugator path,
combine equal (seed,reduced_conjugator) terms over F3, discard zeros and sort
lexicographically. Task543 predicts 388 surviving terms; derive rather than
hard-code this count. Record both the raw 553-term input digest and the new
canonical digest.

Rebuild the marked PSL504 and degree-36 Q0 actions and require:

- all 44 compact seeds under all six occurrences are Q0 identities;
- all canonical literal conjugates under all six occurrences are Q0
  identities;
- the direct PSL504 six-occurrence aggregate equals the target;
- normalized exponent is recomputed coefficient-by-coefficient, with exact
  divisibility by 18 before reduction, and equals (0,0);
- the Q0 residual has support 82,965, the same coefficient distribution and
  SHA-256 922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa;
- its literal projection to PSL504 is zero.

Add an explicit top-level terminal, frozen hashes and all downstream false
flags. Do not retain the misleading claim that unreduced paths are canonical.

## 3. PB3 boundary gate

Using the two literal PB3_original_relations from the pinned
scratchpad/a0_v2_words.json, independently evaluate their three-generator
Fox gradients at a,b,c in Q0 and apply the exact Tietze coarse map

  v_a,v_b,v_c -> (v_b-v_a*a, v_c-v_a*a*b, aug(v_a)).

Require both base relation rows to map to zero. State and encode the
equivariance implication that every left translate is then zero. Merely
checking a*b*c=1, or duplicating that assertion, is not this gate.

## 4. Independent v3 checker

Create search/check_d972_r07_a0_psl504_member_payload_lift_v3.py. It must not
import either producer or any new shared helper. Independently rebuild all
group, word, target, identity, exponent, PB3, PSL replay and Q0 residual
checks in sections 2--3.

Implement one real validation function against independently reconstructed
expected values. After one full reconstruction, mutations may reuse those
independent expected values so they remain cheap. Require actual rejection
of at least:

1. one literal coefficient;
2. one conjugator letter;
3. one frozen capture hash;
4. the Q0 residual digest;
5. the top-level terminal;
6. one downstream flag.

Do not use predicates that only say a mutant differs from the unmutated
certificate. Each mutated object must be passed to the validator and reach a
named rejection gate. No broad mutation campaign or repeated closure.

## 5. Receipt and claim boundary

Create sol/luna_reply_545_r07_a0_psl504_payload_canonical_repair_v1.md.
Report commands, wall times, sizes and SHA-256 values, raw/canonical term
counts and digests, all identity counts, normalized exponent, PSL replay,
PB3 two-relation gate, residual/projection, and six mutation rejection
labels.

The correct terminal scope is:

- PSL504 MEMBER core and canonical literal correction: cross-checked machine
  result subject to the already completed Sol audit;
- full-Q0 residual: materialised problem only;
- order-2016 and above: not decided here;
- A0, COMMON, compatible lift, fake, Ihara and verified: false/not declared.

## 6. Designated outputs only

1. search/d972_r07_a0_psl504_member_payload_lift_v3.py
2. search/check_d972_r07_a0_psl504_member_payload_lift_v3.py
3. search/certs/d972_r07_a0_psl504_member_payload_lift_v3.json
4. sol/luna_reply_545_r07_a0_psl504_payload_canonical_repair_v1.md

On mismatch, stop with UNKNOWN_SEMANTIC and preserve false downstream flags.
