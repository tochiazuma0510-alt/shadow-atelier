# Luna reply 152: D972 k=9 relative hunt v4

## Disposition

`BLOCKED_FOR_TERMINAL`.  This version closes the algebraic part of the
k=3/C3 compression STOP at paper level, but it does not claim a terminal A or
B result.  No local GAP process, workflow dispatch, commit, or push was used.

The new independent audit is:

```text
search/check_d972_k9_relative_hunt_v4.py
```

It has no import from the GAP producer and no shared row-bit helper.  It
checks the S3 multiplication, the explicit factor-set identity on all
6^3 triples, the projective F3^3 lines, and the source-level coface/tau
canaries.

## What is closed

### 1. Action universe

With the frozen quotient pins

```text
Q = B3/M,       Q0 = G9 x PSL2(8),       Q/Q0 = S3,
Q_ab = C2,
```

and the already recorded low-degree vanishing for Q0, every action
`Q -> Aut(C3)=C2` is one of exactly two actions:

```text
trivial, parity (the sign character through Q -> S3 -> C2).
```

The v4 file records this as a conditional completeness statement: the
Q0 H1/H2 vanishing is a pinned factor theorem from the earlier cohomology
lane, not something silently recomputed by this Python audit.  Thus the
action universe is complete under the same explicit hypothesis used by v3.

### 2. Explicit H2 representatives

For the trivial action the only class is the zero cocycle.  For the parity
action, write `S3=C3 semidirect C2` as `(i,e)` with `i in {0,1,2}` and
`e in {0,1}`.  Put

```text
q = i + (-1)^e*j,
r = q mod 3,
c((i,e),(j,f)) = (q-r)/3 mod 3.
```

This is the normalized carry cocycle of

```text
1 -> C3=<a^3> -> C9 semidirect C2 -> S3 -> 1,
b*a*b^-1 = a^-1.
```

The audit checks the cocycle identity on all `6^3=216` triples (for each of
the three scalar representatives, 648 residuals total) and checks the
normalization.  Its three parity representatives are `0`, `c`, and `2c`;
the latter two are the two nonzero scalar representatives of the single
H2 dimension-one class.  Nontriviality is witnessed on the C3 restriction:
the carry is the nonsplit C3-to-C9 extension.  Inflation along `Q -> S3`
gives the Q representatives once the Q0 vanishing pin is in force.

This replaces v3's `STOP_NOT_ENUMERATED` with explicit representatives; it
does not pretend that a GAP receipt for the full 8.8M-element Q has been run.

### 3. Marked generating lift orbit

The audited module is the standard character submodule
`Hom(PB3,F3)=F3^3` on `[x12,x13,x23]`; this does not assert that the full
`H1(M,F3)` has no other summands.  Completeness for semantic M requires the
Hochschild--Serre five-term pin

```text
0 -> H1(Q,F3) -> H1(B3,F3) -> H1(M,F3)^Q
  -> H2(Q,F3) -> H2(B3,F3),
```

with the recorded `H1(Q,F3)=H2(Q,F3)=0` input.  Within the standard PB3
character submodule, exhausting its 13 projective lines gives exactly

```text
trivial lines: [(1,1,1)]
sign lines:    []
```

Consequently the trivial action has one marked kernel line, represented by

```text
lambda(x12)=lambda(x13)=lambda(x23)=1 mod 3,
```

and its two nonzero maps are one orbit under `Aut(C3)`.  The parity action
has no marked line.  The surviving finite paper cell is therefore
`d972-k3-c3-exponent-v4`.  It is only a candidate below-M cell: a runtime
receipt must still prove that the image `H=<lx,ly>` has nontrivial kernel
over the semantic M.

## What remains open (fail closed)

### Five coface kernel equality

The source-level convention is now frozen and independently canaried:

```text
PB3 native marking: [x12,x13,x23]
paper A.18 triple:  [x12,x23,x13]
paper -> native:    [1,3,2]
tau:                X^-1*Y^-1 = (Y*X)^-1
rejected tau:       (X*Y)^-1
```

The lower deletion directions are recorded as

```text
p4 o c_(sigma3^-1) = p3
p3 o c_(sigma2^-1) = p2
p2 o c_(sigma1^-1) = p1.
```

The finite-free source ledger now also carries the presentation canary

```text
PB3 = <x12,x13,x23 | [c,x12]=[c,x13]=[c,x23]=1>,
c=x12*x13*x23,
```

and the five native PB4 words on edge order
`[x12,x13,x14,x23,x24,x34]`:

```text
[(x12),(x13),(x23)]
[(x23),(x24),(x34)]
[(x13*x23),(x14*x24),(x34)]
[(x12*x13),(x14),(x24*x34)]
[(x12),(x13*x14),(x23*x24)]
```

These words are checked directly as signed words; no infinite
`IsomorphismFpGroupByGenerators` call is made.  They are a source ledger,
not a finite proof of the kernel equality.

The exact finite statement is still not established by this static file:

```text
N_PB3 = intersection over i=1..5 of phi_i^-1(N)
```

requires the actual finite normal forms/images for `N` and all five cofaces.
The v4 receipt field is deliberately `false`, not a tautological assertion
of equality.  A GHA GAP run must emit each five-kernel representation and
the exact equality check before this gate can be promoted.

### Semantic M and outside-648 bridge

The following remain `UNKNOWN`:

```text
finite kernel = semantic M                         UNKNOWN
H -> M kernel is nontrivial                        UNKNOWN
P=<lx,l13,ly> -> M onto and H=P                   UNKNOWN
arithmetic Im(Ih_M) bridge                        UNKNOWN
lossless outside-648 label                        UNKNOWN
zero-fiber A witness                               absent
```

Therefore no finite failure is called terminal A, and no all-pass result is
called B.  The v3 972-row/canonical pins are not a semantic bridge by
themselves.

## Static test and GHA preamble

Executed without GAP:

```text
python -B -m py_compile search/check_d972_k9_relative_hunt_v4.py
python -B search/check_d972_k9_relative_hunt_v4.py --selftest
```

Output:

```text
D972_K9_RELATIVE_HUNT_V4_SELFTEST_PASS {'actions': 2, 'h2_classes': 4,
'marked_orbits': 1, 'parity_marked_orbits': 0, 'terminal': False}
```

The static receipt can be materialized in GHA with:

```powershell
python search/check_d972_k9_relative_hunt_v4.py --json ci/out/d972_k9_relative_hunt_v4.json
```

The existing GAP producer remains a separate, GHA-only runtime lane; this
v4 audit must not be used to infer its row bits.  A terminal decision still
requires a future GHA receipt containing the semantic-M kernel equality,
five coface equality, and outside-648 arithmetic label.

## Versioned files

```text
search/check_d972_k9_relative_hunt_v4.py
sol/luna_reply_152_k9_relative_hunt_v4.md
```
