# Sol(max) Task626 reply: final re-audit of repaired targeted-dual theorem v474

## Verdict

`PASS`.

The repaired v474 closes all six Task624 repair groups in the prescribed
order.  I found no counterexample to the strict-rank-increase argument and no
new load-bearing defect.  This is a paper-level finite decision theorem only:
no residual was produced and no grade was decided.  `verified=false`.

No implementation, production/GHA run, git operation, row36/648/Task601/A4
re-audit, or theorem widening was performed.

## Audited inputs

| input | bytes | lines | SHA-256 |
|---|---:|---:|---|
| Task626 | 908 | 20 | `fa12c2c6d80b1f817a44f6b4f3aa9ae2d0fdc857514e9f19c9bd7e3c05257575` |
| Task624 reply | 20,579 | 471 | `e6af15244130c099412c09b1fce4429302577c3da4f7787f8fa8d4ac23947bc6` |
| repaired v474 | 12,755 | 321 | `a0ae668799de33d79b5e80ca2a6b7b50224770528b1201d8fb999506757c08c9` |

## Six repairs

1. **Serialization.**  The current v474 is clean UTF-8: it contains no UTF-8
   replacement character, has 321 LF line endings and no CR line endings,
   and its displayed formulas and code blocks are readable.  The corrupt
   v472 serialization has not survived into this file.

2. **Typed physical map and lower-first connections.**  Section 1 defines
   the actual linear map
   `B_a = Agg2 composed with i_a : V_a -> P`, with the lower-zero gate kept as
   a premise rather than hidden in the map.  It retains all six tags, two Fox
   components, six monomials and 504 positions.  The ordered recursion
   `u_j = sigma_i(e_i - sum q[i,p]u_p)` includes the normalized-pivot scales.
   For a dependent offer,
   `k_i = e_i - sum q[i,p]u_p` has coefficient one at its new offer index,
   while all terms subtracted use earlier offer indices.  This triangular
   property proves that the dependent `k_i` are independent; ordered
   elimination proves that they span `ker(ell)`.  Hence
   `span(Conn)=g(ker(ell))`, and Proposition 1.1 gives exactly
   `M2=span(Conn)+sum_a B_a(H_a)`.

3. **Raw dual representatives and word order.**  Section 2 separates the
   normalized row used for reduction from the unreduced independent
   representative carrying an exact word.  Pairing and child generation use
   the latter.  With
   `T[a,w]=T[a,t_1]...T[a,t_m]`, right extension gives
   `q[a,w+t]=q[a,w] composed with T[a,t]`; the emitted primal row uses the
   identical tuple, `B_a T[a,w+t]d[a,o]`.  Thus
   `lambda(B_a T[a,w]d[a,o])=q[a,w](d[a,o])` with no reversal.  The stated
   alternative for a normalized dual combination also emits the matching
   primal linear combination, so it preserves this equality.

4. **Complete structural transpose.**  Section 5 requires entry-by-entry
   construction or comparison of the complete authenticated sparse maps and
   lists every coupled coordinate ingredient.  The two adjoint identities
   are universal coordinate identities; sampled canaries are explicitly only
   supplementary.  Task565 is not admitted as a hidden row oracle.

5. **MEMBER ancestry.**  Section 4 carries the lower offer/reductions/scales
   and lift DAG for connections, and the character/defect/word plus complete
   seed or transition expression for orbit rows.  Physical reductions and
   normalization scales are also retained.  MEMBER requires reverse
   expansion and an independent comparison of all 48,384 coordinates with
   `rho2`; anonymous rows and digest-only equality are rejected.

6. **Task568 and resource boundary.**  Section 7 limits the bypass to omitted
   Task565 `H2`/physical-module artifacts, retains structural authentication
   of the grade-one presentation and lift DAG, and postpones bypass of the old
   MEMBER join until Task623 has independently authenticated `rho2`.
   Connections may still require all 8,059 ordered offers, and a NONMEMBER
   terminal still requires a complete successful origin scan.  This is the
   narrowed boundary required by Task624.

## Strict-rank and termination check

Let the current separator satisfy `lambda(S)=0` and `lambda(rho2)=1`.

- A failed connection test supplies a literal `c in Conn` with
  `lambda(c) != 0`.
- A failed raw orbit pairing supplies
  `g=B_a T[a,w]d[a,o] in M2` and the exact identity
  `lambda(g)=q[a,w](d[a,o]) != 0`.
- Under the permitted normalized-combination alternative, the emitted
  primal combination has the same nonzero pairing.

In every case `lambda` kills every vector of `S` but not `g`, so `g` cannot
belong to `S`.  Appending it therefore raises `dim(S)` strictly.  Neither
echelon normalization nor reduction modulo `S` changes that conclusion.
Consequently there are at most `48384-r0` failed passes and at most
`48384-r0+1` separator solves including the terminal pass.  I found no
counterexample to this step.

The zero result for a connection under an earlier separator cannot be reused
for a later separator.  V474's terminal requirements resolve this correctly:
a successful NONMEMBER pass reaches connection EOF for its current `lambda`,
as well as EOF for all four current dual closures and all defect pairings;
connections already contained in `S` need no new pairing because every
current separator annihilates `S`.

## Arithmetic and resource displays

The displayed finite counts recompute exactly:

```text
1 + 4*36288                    =        145153 offers / character
32280*36288                    =    1171376640 pairings / character
4*32280*36288                  =    4685506560 pairings / outer pass
48384^2/4                      =       585252864 packed bytes
36288^2/4                      =       329204736 packed bytes
8059*48384/4                   =        97481664 packed bytes
260176900 + 390216960          =       650393860 packed bytes
```

The first three byte figures are raw dense row-family ceilings, not an
aggregate RSS guarantee.  In particular, `329,204,736` bytes is one dense
representation of a maximal character-dual basis; an implementation that
simultaneously retains another dense raw/normalized copy must charge that
copy separately.  V474 expressly leaves representations, transcripts and
RSS to separate caps, so it makes no false 8-GiB or uniform-speedup promise.
A capped or incomplete execution remains `UNKNOWN_RESOURCE`.

## Claim boundary

The typed generator/action decomposition, finite dual criterion and targeted
exact loop are paper-closed conditional statements.  The actual Task623
residual and actual grade-two decision remain unproduced/unrun here.  There is
no grade, A0, COMMON, compatible-cofinal-lift, fake or Ihara conclusion, and
no uniform advantage over full closure is asserted.

`TASK626_R07_RHO2_TARGETED_DUAL_V474_REAUDIT_PASS`
