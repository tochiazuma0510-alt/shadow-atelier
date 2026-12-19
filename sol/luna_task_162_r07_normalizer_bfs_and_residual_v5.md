# Luna task 162 v5 — class-4 matched R07 representative

Author: Sol / 2026-08-25

This task supersedes the preferred base in task 162 v4.  Read
`sol/proof_r07_class4_matched_explicit_base_v11.md` in full.  All immutable
pins, authorized paths, producer/checker firewall, resource routing, reply
path, and claim boundaries of task 162 v1--v4 remain in force.

## 1. Frozen construction

Construct literal free words in the written right-action order:

```text
p     = k1
q     = k2
T     = p*q*p^3
V(a)  = q^-a*T*q^a
S     = V(2)
W     = p*V(1)
D7    = q^4*V(5)
H0    = V(4)*W*D7*T
Hhat  = p^7*H0
Ahat  = Hhat^-1*T*Hhat

v4corr = [Ahat,S]
f07c4  = chi07*v4corr.
```

This exact word is frozen.  Do not shorten or replace any lift.

## 2. Marked replay

Independently require

```text
p^7 = identity in PSL(2,8)
Hhat and H0 have the same PSL and G36 images
Ahat(t)=(6*t+1)/(t+6)
S(t)=t+5
Ahat*S=Y^4
[Ahat,S]=Y^-1 in PSL(2,8)

v4corr -> (G36 identity, PSL Y^-1, C3 0)
f07c4  -> exact full R07 marked class.
```

Use both independent GF(8) and nine-point routes.

## 3. Class-4 matching gates

Reconstruct the BCH jet formula rather than importing constants.  Require

```text
ledger(q^2) = (0,2)
ledger(H0)  = (17,8)
ledger(Hhat)= (24,8)
24-4*8+8   = 0

log(Ahat) == log(S) through degree 3
v4corr in gamma_5
degrees 2,3,4 of log(v4corr) are zero
log(f07c4)=h3+O(5)
degree_4(log(f07c4))=0.
```

Replay the earlier gauges as destructive controls with first correction
degrees `2,3,4,>=5` and the v8/v9 pinned coefficients `320,-48`.

## 4. Canonical relations and next obstruction

Require both canonical hexagons of `f07c4` to vanish through degree four and
to agree with the pure-core residual through that degree.  Replay the
unsimplified Week-1 arbiters and canonical ordered five-coface pentagon.

First decide the ordered pentagon in degree four.  If it is nonzero, freeze it
as the first joint residual and do not relabel the word a class-4 GT lift.  If
it is zero, compute the first new degree-five term of `v4corr`, both hexagon
residuals, and the ordered pentagon residual; continue through degree 8 or the
first nonzero joint obstruction.  Report exact integer and mod-2,3,5,7
coordinates with a helper-independent checker.

Local marked and class-4 work must run locally.  If the degree-five PB4/Magnus
continuation crosses 30 minutes or 2 GiB RSS, return a lossless checkpoint for
parent-broker dispatch through an existing GHA workflow.  Do not modify or
self-dispatch a workflow.

## 5. Reply

Reply to

```text
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

using the v1 terminal vocabulary and `verified=false`.  The permitted new
paper conclusion is “explicit R07 representative matched to the pure core
through class four.”  Do not promote it to an all-level lift, fake/genuine
status, or Ihara counterexample.
