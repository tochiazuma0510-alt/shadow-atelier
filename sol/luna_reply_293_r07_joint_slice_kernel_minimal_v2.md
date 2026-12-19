# Luna reply 293 - R07 joint-slice kernel minimal v2

Only the five authorized task293 v2 paths were created. Task291 v1 and all
other paths were left untouched. No Python, Node, GAP, GHA, network, or git
command was executed; status is UNEXECUTED.

## Final identities

```text
producer  9717  ca98d40e5b1d0fda1f5b48fa735d0cdd7b9c99bb360a9cea94bd53eb954e1146
checker   17432 400ae54e747d9443a00a30441a8645ab01aa34c186bf4b7bb473b7e1a542e52f
driver    3813  60a6afefd197da0f7609a7528c2ead2c8f3a15f17de42cf73307a74328542703
fixture   9528  23a3b01e288f030f6dea9b188c8989a74c31315942b462dba840cb8e99f281dd
reply     [self-referential SHA intentionally omitted]
```

The v2 implementation uses rank-based joint closure: a candidate action image
is admitted only when it raises the current joint-row span rank, and no
non-raising image is enqueued. Producer receipts retain the theta, z, eta,
parent, and action ancestry for every admitted basis row.

The producer emits an RREF `left_kernel_basis` only. The checker separately
enumerates all nonzero F3 kernel vectors, checks the expected total
`3^dim(N)`, and proves the receipt basis spans exactly that full kernel
without confusing basis length with full-kernel cardinality. Hd1 and
MEMBER/NONMEMBER equations are reconstructed from the basis and all kernel
elements.

Mutation ownership is explicit: `field_modulus`, `theta_seed`, `theta_action`,
`z_action`, `eta_action`, `D_entry`, `O_entry`, `C_entry`, `action_order`,
`premature_C`, and `target` mutate raw fixture fields; `parent`, `left_kernel`,
`member_ancestry`, `dual`, and `terminal` mutate receipt-owned fields.

Mutation controls separate raw-fixture owners from receipt owners. The
theta_action/z_action/eta_action controls mutate A_theta/A_Z/A_E respectively;
parent, left_kernel, member_ancestry, dual, and terminal mutate receipt fields
and are resealed before the independent checker replay. Every owner reaches a
named semantic or seal gate; no unconditional rejection is used.

```text
case                         expected terminal
nonzero-member               MEMBER
outside-nonmember            NONMEMBER
zero-member                  MEMBER
zero-nonmember               NONMEMBER
post-c-cancel                MEMBER

case                         closure-rank  kernel-dim  Hd1-rank  equation witness
nonzero-member                       2          2          2      theta=[1,1]
outside-nonmember                    1          1          1      dual=[0,1]
zero-member                          1          1          0      theta=[0,0]
zero-nonmember                       1          1          0      dual=[1,0]
post-c-cancel                        2          1          1      theta=[1,2]

SELFTEST / checker:          UNEXECUTED
production actual typed matrices: STATIC_BLOCKED
A5/A6 / lift/fake/Ihara:     NOT DECLARED
```

`TASK293_R07_JOINT_SLICE_KERNEL_MINIMAL_V2_UNEXECUTED`
