# 152 A.18 bad-prime direct p-quotient harness v1

## Scope and audit result

I audited the existing `search/d972_b4_u_a18_anupq_v1.g`.  It is a
Schreier-kernel p=3 experiment: it first passes to the regular `C2^5`
kernel and then calls `PQuotient` on that kernel.  A p-quotient of the
kernel is not automatically invariant under the six-generator ambient
action.  Consequently its `normal_closure_status=NOT_RUN_BOUNDED` is a real
semantic limitation: a nonzero D-tilde there is not, by itself, an ambient
finite image of the raw A.18 presentation.

This task adds the direct ambient harness
`search/d972_b4_u_a18_direct_p_v1.g`.  It forms

```text
H_A = F(a18_1,...,a18_6) / <the 158 canonical raw A.18 relators>
```

and calls `PQuotient(H_A,p,class,4096,...)` directly.  The six images in an
emitted receipt are therefore images of the original six generators of
`H_A`; no Schreier-core or normality assumption is needed.  The receipt also
contains the complete 158 signed relators and complete 972 signed D-tilde
words, not merely a first-defect word.

The independent checker is
`search/check_d972_b4_u_a18_direct_p_v1.py`.  It reconstructs the canonical
presentation and D-tilde ledger from the two frozen input artifacts, checks
all six PC images against all 158 relators, and independently re-evaluates all
972 D-tilde words from the PC power/conjugacy contract.

## Frozen input and semantic gates

The harness rejects drift in all three relevant frozen objects:

```text
presentation (18 K05 + 140 literal A.18)  783d7d80f472fbf6abc8a2f58454048de361e95774c76ce1c511982bb44eb305
972 D-tilde words                           32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef
source relator artifact                     c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
word-key artifact                           564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

The direct route is a legitimate finite raw-A.18 image because the quotient
is taken from `H_A` itself.  If a class row has `dtilde_bad_count>0`, the
receipt gives a bona fide finite homomorphism of `H_A` in which a declared
D-tilde word is nonidentity.  This proves only finite non-forcing of that
D-tilde identity in the fixed raw presentation.  It does **not** prove the
global B4-A alternative, a cofinal obstruction, or an Ihara counterexample;
all those implications require the separate typed/refinement bridge.

## Preregistered bad-characteristic ranges

The no-adaptation campaign is:

```text
p=2: classes 1,2,3,4, order cap 4096
p=5: classes 1,2,3,   order cap 4096
```

The class list is recorded in every receipt and may only be narrowed or
explicitly overridden by the GHA preamble; the checker rejects classes
outside the corresponding preregistered range.  The ranges are deliberately
short: p=2 is the only prime with a nonzero mod-p abelianization in this
presentation, while p=5 has no class-1 seed and higher p=5 classes cannot
start without H_1(-;F_5).

An independent integer-matrix/mod-p row reduction of the 158 relators gives

```text
                  rank mod p       dim H_1(H_A; F_p)
    p=2                 1                    5
    p=5                 6                    0
```

Thus the p=2 class-1 quotient can see the expected `C2^5` abelian image.
For p=5, the finite p-quotient is forced to be trivial already at the
abelianization stage (and hence all p=5 bounded rows, if ANUPQ emits them,
are expected all-pass with order 1).  This is a mathematical preflight, not
a GAP result.

## Static checks

No local GAP, ANUPQ, or other compute process was run.  The following passed:

```text
python -m py_compile search/check_d972_b4_u_a18_direct_p_v1.py
python search/check_d972_b4_u_a18_direct_p_v1.py --selftest
    D972_B4_U_A18_DIRECT_P_CHECKER_SELFTEST_PASS
git diff --check -- search/d972_b4_u_a18_direct_p_v1.g search/check_d972_b4_u_a18_direct_p_v1.py
```

No GHA dispatch, commit, or push was performed by this Luna task.

Current local file SHA-256 values (for the parent commit gate) are:

```text
search/d972_b4_u_a18_direct_p_v1.g              6a29112d56b48017b48ac3d46f90d18aa2d1d4216a6e3f4c00680aba9b8249a3
search/check_d972_b4_u_a18_direct_p_v1.py       2c774b61e917ed03a3610b4de1dfeaa1e3752c1f16166df00016c7857496afb5
```

## Quote-safe GHA dispatches for the parent broker

After the parent commits/pushes the two versioned files, run the default p=2
campaign with no preamble:

```text
gh workflow run gap-run.yml --ref <commit> -f script=search/d972_b4_u_a18_direct_p_v1.g -f out_dir=ci/out -f timeout_min=60 -f with_pquot_packages=true
```

For p=5, pass one plain GAP assignment as the only preamble (the script
selects classes 1..3 from the prime):

```text
gh workflow run gap-run.yml --ref <commit> -f script=search/d972_b4_u_a18_direct_p_v1.g -f preamble='D972_B4_A18_DIRECT_P:=5;;' -f out_dir=ci/out -f timeout_min=60 -f with_pquot_packages=true
```

The producer's final marker is
`D972_B4_U_A18_DIRECT_P_V1_FINAL`.  A checker-confirmed direct defect is
`DIRECT_FINITE_OBSTRUCTION_CANDIDATE`; `UNKNOWN_DIRECT_P_BOUNDED` includes
all-pass and resource-unknown rows and must not be promoted to A/B.
