# Luna task 157o - power iteration versus the joint A.18 defect

Role: independent mathematical co-designer/adversarial auditor. No GAP,
heavy local computation, implementation/workflow edits, git, push, or GHA.

Allowed write only:

- `sol/luna_reply_157o_power_joint_norm.md`

Read the exact group law for GT-shadows, Appendix A.18, and at least:

- `sol/luna_reply_152_b4_chief_obstruction_v2.md`
- `sol/luna_reply_152_b4_joint_cocycle_audit_v1.md`
- `sol/luna_reply_157i_power_tower_audit.md`

Develop or refute this proposed B4-B mechanism.  For a fixed outside shadow
`x=(lambda,f)`, iterate/compose it `n` times and linearize lifting across one
minimal normal elementary-abelian chief factor `V`.  Derive from the actual
composition law (not analogy) the operator replacing
`1+T+...+T^(n-1)`.  Then derive how the *joint* three-component A.18 defect
and its single correction variable transform.  Determine whether a choice of
`n` compatible with preserving the nonarithmetic/outside class can force the
obstruction class to vanish.

Separate honestly:

1. primes not dividing 30;
2. primes 2, 3, and 5;
3. nonabelian chief factors;
4. the legitimacy of normalizing `lambda` using an arithmetic element;
5. pointwise powering (invalid as a homomorphism in general) from iteration
   inside the GT-shadow group and from verbal power subgroups.

The desired output is an exact lemma with hypotheses sufficient for all
finite stages, or the smallest explicit obstruction/countermodel showing why
this route cannot close B.  Do not replace the joint image condition by three
separate norm-surjectivity claims.  Return verdict, equations, source pins,
and terminal impact.
