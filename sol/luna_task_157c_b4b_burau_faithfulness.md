# Luna task 157c — exploit/audit the new Burau-faithfulness theorem for B4-B

The local primary source is:

- `C:/Users/81905/Desktop/2607.05283v1.pdf`

The target is the current D972 roof `M=K^(9) intersect N_S4` and the exact
B4-B obligation recorded in `sol/sol_reply_152_pushback.md` sections 6, 7,
10, and 10.1.  Also read:

- `sol/luna_reply_152_b4_global_proof_v1.md`
- `sol/luna_reply_152_b4_joint_cocycle_audit_v1.md`
- `sol/luna_reply_152_b4_absorption_literature_v1.md`

Write only `sol/luna_reply_157c_b4b_burau_faithfulness.md`.  Do not edit code,
run GAP, commit, push, or dispatch.  Use PDF page images (not text extraction
alone) for every theorem/formula on which the conclusion depends.

## Exact question

The paper proves faithfulness of the Burau representation of B4 and uses the
standard embedding B4 into B5 plus a correcting point-push.  Decide whether
this can close the D972 B4-B proof, not merely strengthen a finite filter.

Audit these possible implications separately:

1. Does faithful generic Burau imply that kernels of finite specializations
   are cofinal among finite-index B4-normal subgroups below M?  State the
   precise congruence-subgroup/topology theorem that would be needed.  Do not
   confuse residual separation (`intersection kernel = 1`) with cofinality
   (`for every K exists C <= K`).
2. Can the paper's B4-to-B5 correcting push-map be transported to the five
   A.18 cofaces so as to solve the simultaneous typed hexagon/pentagon chief
   correction at every refinement?  Check typing, marking, onto/charming,
   representative independence, and whether the correction depends on an
   individual braid rather than a finite extension/shadow.
3. If a bad refinement exists, can one rigorously derive a zero-identity
   fiber in some finite Burau specialization?  Conversely, can all finite
   Burau fibers nonempty imply survival at every finite refinement by
   compactness?  Identify the exact missing implication if not.
4. Determine what the current q=3,4 calibrations and proposed q=5 a=2,4 tests
   can legitimately conclude in light of the new theorem.
5. Search the paper's cited Long/Moody/Long-Paton results as stated in the
   paper for any normal-subgroup theorem strong enough to replace cofinality.

Give one of:

- `CLOSES_B4_B`, with a complete theorem chain whose hypotheses are checked
  for D972; or
- `DOES_NOT_CLOSE_B4_B`, with the earliest exact missing lemma and the
  strongest new unconditional consequence.

This is proof reconnaissance for Sol adjudication, not permission to claim
A/B from a finite all-pass.
