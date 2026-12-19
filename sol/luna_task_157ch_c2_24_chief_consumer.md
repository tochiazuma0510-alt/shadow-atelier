# Luna task 157ch: C2^24 B4-chief/action consumer for the 325-lift induction

## Role and scope

You are Luna. Prepare the smallest exact, versioned consumer needed to turn the
in-flight `d972_d972core_c2six_intersection_v1` receipt into a usable B4 chief
factor/action certificate. Do not run GAP, heavy local enumeration, Git, or
GHA. You may write only:

- `search/check_d972_c2_24_chief_v1.py`
- `.github/workflows/d972-c2-24-chief-v1.yml`
- `sol/luna_reply_157ch_c2_24_chief_consumer.md`

If a sound consumer cannot be implemented from the declared receipt fields,
omit the code/workflow and write an exact BLOCKED report instead.

## Inputs

Audit the existing producer/checker/workflow sources for
`d972_d972core_c2six_intersection_v1` and the prior reports 157cb/157bz. The
production receipt is still running; design the consumer against its exact
schema and source hash, without inventing missing fields or claiming a run.

## Required output contract

The consumer must independently validate/reconstruct, or fail closed on:

1. a marked 24-dimensional F2 basis of `C_P/C_E ~= V^4`;
2. the action matrices of chosen B4/Artin generators, including stabilizer
   twists and coordinate permutations, braid relations, image order/kernel;
3. the full B4-stable composition/chief factors (test the conditional
   24-dimensional irreducibility claim; do not substitute 6+12+6 unless the
   actual action proves it);
4. for every relevant action matrix T, exact minimal polynomial/order and the
   least n with `I+T+...+T^(n-1)=0`, plus a uniform exponent;
5. an explicit equivariant comparison to the literal five-coface A.18
   obstruction module, including kernel/cokernel. If the current receipt has
   no data that determine this map, label this gate MISSING and do not promote
   norm data to a 325-lift theorem.

The workflow may consume a parent-pinned artifact ID/run/name/SHA only after
the parent supplies them; provide clearly marked placeholders that fail closed
or a workflow_dispatch input contract, never a floating latest artifact.

Return `C2_24_CHIEF_CONSUMER_READY` only if all implemented claims are
independently checkable; otherwise `C2_24_CHIEF_CONSUMER_BLOCKED` with the
smallest missing receipt fields.
