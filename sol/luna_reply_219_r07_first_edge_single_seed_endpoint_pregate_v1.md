# Luna reply 219 - R07 first-edge single-seed endpoint pre-gate v1

Date: 2026-08-28
Role: bounded mechanical implementation and static audit.  I did not run
Python, Node, GAP, git, GHA, or network.

## 1. Scope and frozen universe

The implementation is restricted to characteristic three, the first matching
relative Frattini edge, D1 = H2(Z/9), h=[x,y], c=h^3, and R0=<c>.
The producer creates only the occurrence-space seed

  u0 = (c-1) odot w

and closes its span under x, x^-1, y, y^-1.  It applies the non-equivariant
block map only after occurrence closure.  No 486-row producer roster and no
357,128,352-state roster is used.  The checked-in toy uses H2(Z/3), eleven
tagged positions, a repeated value at positions 1 and 5, inverse-oriented
positions, and seven distinct block labels.

## 2. Authorized files and identities

Only the five task219 files were created:

| file | bytes | SHA-256 |
|---|---:|---|
| [producer](../search/d972_r07_first_edge_single_seed_endpoint_pregate_v1.py) | 26181 | 450269daf95c168352368b2925f05f9669311586379dcb948d2ffafeb06854cb |
| [checker](../crosscheck/check_d972_r07_first_edge_single_seed_endpoint_pregate_v1.py) | 14854 | d81ca94f8f3b2bdab084238bfbe7192990a71542f8562a51887fc21726f10ef6 |
| [GAP driver](../search/d972_r07_first_edge_single_seed_endpoint_pregate_gha_driver_v1.g) | 5171 | b2871e7b14e00f7bcea6b46b015bebc99f963ee7f456035d43f509cbce1cece4 |
| [SELFTEST fixture](../search/certs/d972_r07_first_edge_single_seed_endpoint_pregate_selftest_v1_20260828.json) | 941 | 49cb1d4d0e2676c91dc170e4d35df324151b5acc9faf4ff5ad7d2f7e5f594d5a |
| [reply](../sol/luna_reply_219_r07_first_edge_single_seed_endpoint_pregate_v1.md) | parent/out-of-band | intentionally not self-pinned |

The four identities above were measured with read-only PowerShell
Get-Item/Get-FileHash.  All implementation and JSON files are ASCII.

## 3. Production authentication contract

Production consumes these guarded paths:

  ci/in/d972_r07_normalized_exact_common_word_cached_v3.json
  ci/in/d972_r07_normalized_exact_common_word_cached_v3.member.json
  ci/in/d972_r07_normalized_exact_common_word_cached_v3.manifest.json
  ci/in/d972_r07_seven_context_roof_presentation_v1.json

The task192 receipt must be a positive, sealed v3 receipt with the exact
nonempty exact_direct_replay.replay.corrected_word, artifact run/head/id/name
and ZIP identity, canonical member and manifest byte/SHA identities, and a
task192 checker attestation (path, bytes, SHA, exact line).  The task198 receipt
must be a sealed ROOF_BRIDGE_ISOMORPHISM receipt with a complete eleven-row
ledger, ten-index order [0,1,2,3,0,4,5,6,7,8,9], typed E3/E4 C21
distinction, eleven actual occurrence_values, fixed_residual, and executable
v188 bindings for eval/multiply/inverse/source_section/action/cocycle.
The ABI must bind literal replay to both the common word and occurrence-value
digests.  Labels, receipt coordinate numbers, or a synthetic word are rejected.

The producer independently normalizes H2(Z/9) as x^a y^b h^r with
xy=yx h, checks inverses and the commutator convention, exhausts 729 states,
checks h order 9, c order 3 and centrality, and checks 243 transversal cosets.
The checker uses a different y^b x^a h^r model and reverse pivot ordering.
Both preserve all occurrence tags, signs, orientations, prefixes, and
ancestry.

## 4. Arithmetic and terminal schema

Producer schema:
  d972-r07-first-edge-single-seed-endpoint-pregate/v1

SELFTEST schema:
  d972-r07-first-edge-single-seed-endpoint-pregate/v1/selftest

Mathematical terminals:
  PROJECTED_MEMBER_SEED
  PROJECTED_NONMEMBER_DUAL

Nonmathematical terminals:
  UNKNOWN_INPUT
  UNKNOWN_RESOURCE

On membership the receipt carries literal single-seed ancestry, a sparse
coefficient in F3[D1](c-1), target replay after C, and a coefficient record.
On nonmembership it carries a complete separating dual with nonzero target
pairing and zero pairing on every closed block row.  Positive membership is
never called mu1, an exact PB endpoint, a lift, a fake, or an Ihara witness.

The producer resource envelope is one invocation-wide meter with caps:
input_bytes 500000000; word_steps 10000000; fox_steps 10000000;
sparse_support 5000000; orbit_actions 1000000; rank_increases 486;
pair_work 100000000; serialized_bytes 2000000000;
checker_work 100000000; wall_seconds 21600; rss_bytes 6442450944.
Resource stops are typed UNKNOWN_RESOURCE and never converted to
nonmembership.

## 5. Independent checker and SELFTEST controls

The checker shares no producer import or helper.  It independently reconstructs
the toy occurrence values, one-seed orbit, post-closure block sum, member
target, nonmember augmentation dual, and the 729/243 group facts.  The toy
requires a non-equivariant C, at least two rank increases, queue exhaustion,
member ancestry, and nonmember pairing/annihilation.

The fixture registers 36 distinct mutation controls.  They cover task192
word/member/head/artifact, task198 presentation/ABI/context values, Malcev
product/inverse/commutator and c=h^3, occurrence tag/repetition/prefix/sign/
orientation, early C, orbit generator, queue exhaustion, pivot ancestry,
member coefficient, quotient-zero claim, dual pairing/annihilation, every
resource phase/cap/value/limit, SELFTEST-for-PRODUCTION, traversal/stale
paths, all false cofinal/fake/Ihara flags, literal replay, and epsilon
residual.  The SELFTEST envelope records attempted=rejected for all 36.
This is a fixture and static contract only; no mutation run was claimed.

## 6. Driver and dependency cone

The GAP driver is serial and fail-closed, rejects stale outputs, exposes only
quoted SELFTEST and PRODUCTION modes, redirects producer/checker logs,
requires exactly one mode-specific marker, compares exact producer/checker
terminals, and writes a nonempty sentinel only after equality.  It declares
conservative one-process GHA estimates of 21600 wall seconds and 6442450944
RSS bytes.  It does not modify a workflow.

The authenticated dependency cone is the five v214/v216/v217/v189/v213
proof contracts plus v188/v198 endpoint contracts, the task192-v3 producer,
checker, driver, fixture and reply, the task197 adapter contract/reply, and
the task198 producer, checker, driver, fixture, task198/task198b contracts and
replies.  Runtime production also requires the four guarded ci/in inputs
listed in Section 3.  No predecessor source was edited.

## 7. Exact missing production ABI and frontier

The current tree has no ci/in directory and therefore no task192-v3 positive
receipt, canonical member, canonical manifest, checker attestation, or
task198 production receipt.  In addition, the current task198 producer receipt
schema does not serialize the following fields required by this task:

1. bridge.occurrence_values[11] (literal exponent-nine values);
2. bridge.fixed_residual (the actual bar_epsilon_1);
3. evaluator.literal_replay_binding, namely literal_replay=true,
   replay_word_sha256, and occurrence_values_sha256; and
4. bridge.source_word_ancestry[11] and bridge.fixed_residual_ancestry;
5. the task192 checker-attestation object containing path, bytes, SHA-256,
   and exact accepted line.

This is the smallest exact missing-field/path list for the current ABI.  No
toy, g760 prefix, Jennings projection, receipt label, or fabricated residual
was used as production data.

Static readiness: files and fail-closed contracts are present.
GHA SELFTEST: not executed by Luna.
Actual task192/task198 production inputs: absent.
Projected first-edge pre-gate: not executed.
Later task193/v188 pointed joint gate: not attempted.
Exact PB endpoints: not computed.
Cofinal lift: not constructed.
Fake: not constructed.
Ihara: not constructed.

FIRST-EDGE SINGLE-SEED PRODUCER:                STATIC READY / NOT EXECUTED
FIRST-EDGE SINGLE-SEED CHECKER:                 STATIC READY / NOT EXECUTED
GHA SELFTEST:                                   NOT EXECUTED BY LUNA
ACTUAL TASK192/TASK198 INPUTS:                  ABSENT
PROJECTED PRE-GATE:                             NOT EXECUTED
LATER POINTED JOINT GATE:                       NOT ATTEMPTED
EXACT PB ENDPOINT / COFINAL LIFT / FAKE / IHARA: NOT DECLARED
