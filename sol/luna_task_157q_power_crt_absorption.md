# Luna task 157q - CRT refinement of power absorption

Role: independent mathematical auditor. No GAP, heavy computation,
implementation/workflow edits, git, push, or GHA.

Allowed write only:

- `sol/luna_reply_157q_power_crt_absorption.md`

Read `sol/luna_reply_157o_power_joint_norm.md` fully. Audit the following
strictly stronger proposal, which is not the rejected claim that the joint
Jacobian is surjective.

Let an upper-level shadow `y` reduce at the fixed D972 roof to an outside
element `x` of finite order `d`. Across one elementary-abelian p-chief step,
assume the *actual joint A.18 obstruction class* `[beta(y)]` is well-defined
in an equivariant cokernel and is fixed by the action induced by `y`. If
`p` does not divide `d`, choose `n` by CRT with

    n == 1 (mod d),    n == 0 (mod p).

Then `y^n` still reduces to exactly `x`, while the power norm acts as
multiplication by `n` on the fixed obstruction class and hence kills it.
In a finite chief chain one may replace the upper lift by such a power at
each step; paths at different terminal depths need not agree if the
compactness/Konig lemma is later used.

Prove or refute this lemma from the exact shadow law. Check in particular:

1. whether the obstruction *class*, not an arbitrary residual triple, is
   necessarily fixed by the shadow action;
2. whether killing its class really produces a lower GT-shadow with all
   five A.18, marked, onto, charming, and representative conditions;
3. whether repeated powering preserves the exact base element `x` and yields
   a genuine finite compatible path;
4. what changes for nonsemisimple action, p dividing d, and nonabelian chief
   factors;
5. the strongest theorem obtained if one can choose an outside D972 element
   whose order has minimal prime support (especially order 3).

Do not fall back to the older separate-norm countermodel without testing the
CRT hypothesis: in the central model and p not dividing d, n divisible by p
and congruent to 1 mod d kills the class while preserving x. Return an exact
verdict, proof/counterexample, missing hypotheses, and terminal impact.
