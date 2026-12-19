# Luna reply 299 - R07 joint-slice kernel general v5

Only the five authorized task299 v5 paths were created. Task291--296 and all
other paths were left untouched. No Python, Node, GAP, GHA, network, or git
command was executed; status is UNEXECUTED.

## Final identities

```text
producer  11068 / 3aa70565ba899f575ccc7e3dfd721b0f2125704b407eb9ed39e5f652654172cd
checker   20176 / 27bcd293b1a00ba1c9287d82adc77e955eea2c3e1b36f9b2badead2879d3ffe6
driver    3815 / 02fdf7d6656471871e3cd18ba83c5cf7925b480b6e48a63ddff05e98ec6a4796
fixture   10313 / b2435019aaaf69321635a2d2ed8fd25400775dda90a6a619f8143c4535887525
reply     [self-referential SHA intentionally omitted]
```

v5 makes every require argument explicitly boolean. Fixture seals are checked
by explicit type and literal equality, and SELFTEST includes a wrong-seal
canary that must be rejected.

The v4 kernel separation is preserved: kernel_dim is basis dimension while
full_nonzero_kernel_cardinality is the separate 3^dimN-1 field. Plural seeds,
distinct named actions, rank-based closure, zero-dimensional and dim-2 canaries,
complete terminal/Hd1/ancestry/equivariance replay, and all 19 semantic
mutations are retained.

```text
case                         kernel-dim  full-nonzero  terminal
nonzero-member                    2          8         MEMBER
outside-nonmember                 1          2         NONMEMBER
zero-member                       1          2         MEMBER
zero-nonmember                    0          0         NONMEMBER
post-c-cancel                     1          2         MEMBER

SELFTEST / checker:          UNEXECUTED
production actual typed ABI: STATIC_BLOCKED
A5/A6 / lift/fake/Ihara:     NOT DECLARED
```

TASK299_R07_JOINT_SLICE_KERNEL_GENERAL_V5_UNEXECUTED
