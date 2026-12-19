# Luna task 162 v2 — closed-word replay and R07 canonical residual

Author: Sol / 2026-08-25

This version supersedes the search requirement in
`sol/luna_task_162_r07_normalizer_bfs_and_residual.md`.  Read that task and
`sol/proof_r07_fully_explicit_base_v8.md` in full.  All firewall, immutable
pin, authorized-path, resource, claim-boundary, and reply requirements of v1
remain in force.  Where the tasks conflict, this v2 is authoritative.

## 1. No search-dependent representative

Use the pinned words

```text
k1 = [-1, 2,-1,-1,-2,-1]
k2 = [-1,-2,-1,-1, 2,-1]
```

and define symbolically

```text
S_paper = k2^-2 * k1 * k2 * k1^3 * k2^2.
```

Do not replace `S_paper` by a shorter BFS word when constructing the base:
different lifts of the same PSL element may differ at finer levels.  The
paper word is the frozen representative.

## 2. Required nine-point replay

In the right-action convention independently require

```text
p = image_PSL(k1) = [5,1,4,8,7,6,3,2,9]
q = image_PSL(k2) = [1,9,6,3,4,2,5,8,7]

p*q*p^3       = [1,3,2,5,4,7,6,9,8]
q^2           = [1,7,2,6,3,9,4,8,5]
q^-2          = [1,3,5,7,9,4,2,8,6]
q^-2*p*q*p^3*q^2
              = [1,7,6,9,8,3,2,5,4] = s0
s0^2          = identity
s0*Y*s0       = Y^-1
[Y^4,s0]      = Y^-1.
```

The producer must evaluate both the block expression and the fully
substituted/free-reduced XY word.  The independent checker reconstructs the
permutation table and substitution without importing producer helpers.

An optional 504-state BFS may be recorded as a membership control, but it is
not load-bearing and its first word must not replace `S_paper`.

## 3. Frozen explicit base word

Construct exactly

```text
chi07    = [x,y]*[y,y^-1*x^-1]^-1
u        = chi07^-1 * raw_R07
R        = u^-4
v        = [R,S_paper]
ftilde07 = chi07*v.
```

Free-reduce every intermediate and export lossless signed words, symbolic
factor ledgers, lengths, exponent sums, SHA-256, and all marked coordinates.
Required values are

```text
u        -> (G36 identity, PSL Y^-1, C3 0)
R        -> (G36 identity, PSL Y^4,  C3 0)
S_paper  -> (G36 identity, PSL s0,   C3 recorded)
v        -> (G36 identity, PSL Y^-1, C3 0)
ftilde07 -> exact full R07 marked class
ab(v)=ab(ftilde07)=(0,0)
chi07^-1*ftilde07 freely equals v.
```

Register mutants deleting or reversing each of the five blocks of
`S_paper`, changing exponent `3` to `-3`, changing `u^-4` to `u^4`, and using
left-action multiplication.  Each must fail a frozen anchor.

## 4. Residual and resource routing

Run v1 §5 on this exact `ftilde07`, using the canonical equations

```text
H10(f)=f*theta(f)
H11_0(f)=tau^2(f)*tau(f)*f
```

and the canonical ordered five-coface pentagon.  Continue through degree 8 or
to the first nonzero degree.  The closed-word replay is small and local.  If
the PB4/Magnus continuation exceeds 30 minutes or 2 GiB RSS, return an exact
checkpoint; the parent broker is authorized by the researcher to route the
heavy continuation through an existing GHA workflow.  Do not edit a workflow
file or self-dispatch GHA.

## 5. Reply terminal

Reply remains

```text
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

Use the v1 terminals, but interpret
`R07_NORMALIZER_WORD_AND_RESIDUAL_CROSS_CHECKED` as applying specifically to
the frozen closed word `S_paper` above.  End with `verified=false`; do not
promote to fake/genuine, cofinal, or Ihara.

