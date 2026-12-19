# Luna reply 291 - R07 joint-slice kernel minimal

Only the five authorized task291 paths were edited/created. The rejected
task285 paths were left untouched. No Python, Node, GAP, GHA, network, or git
command was executed; status is UNEXECUTED.

## Final identities

```text
producer  8987  eda44fa6109f869a953ddfd6bd9fff6f8e56bbae5a6e001a260a2c3eca203265
checker   14651 977c6627e4815e207a3b1cfe1b4a324f6eb62dddd370c165c6c94cd84647bec8
driver    3739  67df20a741d4d7c946c5f0aaf6b4af1a00bae26c3833f31e0a50a484dc61b0ac
fixture   9020  c4473e3d6deeea45942b3f38d0ce83ad903e8cd18930867c4636b9a6d1305b5a
reply     [self-referential SHA intentionally omitted]
```

## Static implementation

The fixture is the sole SELFTEST input and contains five literal typed cases.
Each case has named Theta/Z bases, an explicit eleven-coordinate `E_hat`
occurrence basis, and a separate printed-E block map. Producer checks square
invertible marked actions, rectangular map dimensions, both typed equivariance
identities, action bindings, and the literal occurrence labels. Joint rows are
constructed from `(D theta, O theta)` and the complete action closure retains
theta ancestry, parent, and action labels.

Post-closure, the producer computes the exact RREF left-kernel basis of the
`C eta` rows, reconstructs both `theta_a` and `h_a=D theta_a`, checks
`C O(theta_a)=0`, and decides membership only in `Hd1=span(h_a)`. MEMBER
receipts include a combined theta satisfying both equations; NONMEMBER
receipts include an independently enumerated annihilating dual.

The checker imports no producer code. It reverses action order, rebuilds the
typed closure and kernel, cross-checks all 3-ary coefficient combinations,
checks two-way row-span containment rather than literal basis order, validates
MEMBER/dual equations, and runs its own raw-fixture mutation oracle. All 16
producer and all 16 checker mutation gates reject by named binding or semantic
checks; no unconditional-false mutation result is used.

```text
case                         closure  kernel  Hd1  terminal     result
nonzero-member                    2       2     2  MEMBER       theta=[1,1]
outside-nonmember                 1       1     1  NONMEMBER    dual=[0,1]
zero-member                       1       1     0  MEMBER       theta=[0,0]
zero-nonmember                    1       1     0  NONMEMBER    dual=[1,0]
post-c-cancel                     2       1     1  MEMBER       theta=[1,2]
```

At least one one-seed orbit has two independent joint rows; cases 1 and 5 do.
Case 5 has nonzero occurrence combination `[1,2]` whose printed C-image is
zero while its corresponding `h` is `[1,2]` in `Hd1`. Production remains the
honest `STATIC_BLOCKED` boundary for actual typed matrices; no A5/A6, lift,
fake, or Ihara claim is made.

```text
TASK291_R07_JOINT_SLICE_KERNEL_MINIMAL_UNEXECUTED
```
