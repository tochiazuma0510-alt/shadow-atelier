# Task 582 independent audit -- normalized-kernel two-plane v458

`verified=false`.  The theorem is mathematically sound relative to the accepted,
cross-checked rung invariant
\(\Gamma _2^{\rm ab}\cong C_3^3\times C_9^2\).  In particular, v458 uses the
right-exact integral abelianization sequence correctly: it needs neither a
splitting nor injectivity of \(N/[R,N]\to R_{\rm ab}\).  No repair is required.

## 1. Frozen inputs

I read every prescribed file completely.  The bytes audited were:

| artifact | bytes | SHA-256 |
|---|---:|---|
| `sol/sol_task_582_audit_r07_normalized_kernel_two_plane_v1.md` | 2,204 | `c479b1797b6ceadde58440e8b6ab6afd46910baa587144dc4a8b886453f73776` |
| `sol/proof_r07_normalized_kernel_two_plane_v458.md` | 6,283 | `004b0206c5ea23c5fdf6a08e44dccf0e62a9939f58d3ae7de4f0865f77283eee` |
| `sol/proof_r07_first_rung_seven_functional_legality_v457.md` | 8,860 | `d4e56372a5bf1972b8b698ad6d1c4a56db837334ee07ec90f8c600660cf5d9e4` |
| `sol/proof_r07_a0_normalized_exponent_lattice_repair_v399.md` | 5,653 | `1322195a097176f64ff4ea46f87999074b5f2aa0b9c742510f6019b36d26db1e` |
| `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md` | 8,710 | `afa91b6137f8321522cf97fa11502213bde45c7c4c325b3b2ad28e8f6e844de4` |
| `sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md` | 14,448 | `bd1b0239e0410f2ab63abd30e7ff9a422528d141138cfeafc8ca3960da1cd834` |
| `sol/fable_reply_r07_a0_paper_closure_v2_errata.md` | 15,120 | `765e91446c3c173845bb130bc2f06cd01f7684e68cdce837c0819fe40ed76d6a` |

For the lattice provenance and a fresh replay of R2 I also read/pinned:

| supplemental artifact | bytes | SHA-256 |
|---|---:|---|
| `sol/proof_r07_task179_exact_exponent_lattice_v156.md` | 10,409 | `2da7903829e6782eb434aad5a254b86f7fa86e8132fd1f0bccb7eb7fab3f4d7d` |
| `scratchpad/a0_v2_rungs.g` | 1,526 | `12a8177898ebcccd08c7be6b51d2aecc924321c611de456d8627554af4458bdc` |
| `scratchpad/a0_v2_rungs_output.txt` | 563 | `0e466f6d14e2f96b1d818755a936cb11473053aae19c32f9a781893e4b38e1c1` |

## 2. Marked abelianization and the two exponent lattices

The audited marked decomposition is

\[
Q_2=P\times(V\rtimes A),\qquad
P=PSL(2,8),\quad V=C_3^3,\quad A=C_2^2.
\]

Here \(P\) is perfect.  On each coordinate line of \(V\), some element of
\(A\) acts by \(-1\).  Consequently \((a-1)v=-2v\) spans that entire
\(C_3\)-line, so \([V,A]=V\).  Since \(A\) is abelian, this gives
\(Q_2^{\rm ab}=A\), not an extension containing a residual \(C_3\)-factor.

The frozen mark has parity components

\[
x:(0,1,1)=s_X,\qquad y:(1,0,1)=s_Y.
\]

They are the two distinct nonzero generators selected for \(A\), hence a
basis.  Thus the induced map \(F_{\rm ab}=\mathbf Z^2\to Q_2^{\rm ab}\)
is coordinatewise reduction modulo two.  Right exactness for
\(1\to R\to F\to Q_2\to1\) identifies its kernel with the image of \(R\),
and therefore

\[
\epsilon(R)=2\mathbf Z^2.
\]

This rules out the non-basis-marking counterexample: if the two marked images
coincided, for example, the kernel would contain \((1,-1)\) and would not be
\(2\mathbf Z^2\).

V156/v399 gives the separate exact identity
\(\epsilon(N)=18\mathbf Z^2\).  Its two directions are not inferred from an
index: v156 first shows all normally generating exponent rows lie in
\(18\mathbf Z^2\), then supplies actual kernel words \(u_0,v_0\) with exponent
vectors \((18,0)\) and \((0,18)\).  Hence both containment and surjectivity of
that lattice assertion are present.

Define directly on \(H=R/N\)

\[
\theta(rN)=\epsilon(r)+\epsilon(N).
\]

This is well-defined, its image is all of
\(\epsilon(R)/\epsilon(N)\), and its abelian target makes it factor through
\(H_{\rm ab}\).  Therefore v458 (2.5) is genuinely the surjection

\[
H_{\rm ab}\twoheadrightarrow
2\mathbf Z^2/18\mathbf Z^2\cong C_9^2;
\]

no splitting or choice of representatives is hidden here.

## 3. The order-27 attack and integral exactness

Errata R2 records, for the marked order-54,432 rung,

\[
|H|=6,561,\qquad
H_{\rm ab}\cong C_3^3\times C_9^2.
\]

A fresh run of

```powershell
.\gap.ps1 scratchpad\a0_v2_rungs.g
```

exited zero and reproduced

```text
rung3 Qprime_order 54432 GammaQ_order 6561
GammaQ_abelian_invariants [ 3, 3, 3, 9, 9 ] d3 5
```

Thus the load-bearing fact is that **every** element of \(H_{\rm ab}\) is
killed by nine.  Merely knowing the displayed surjection to \(C_9^2\), even
together with the order \(3^7\), would not suffice: for example an abelian
group with a \(C_{27}\)-factor can still have that order and such a quotient,
and a chosen lift of a quotient generator could then survive multiplication
by nine.  The exact invariant factors in R2 exclude precisely this attack.

For clarity, the full integral sequence used by v458 (3.2) is

\[
N/[R,N]\longrightarrow R_{\rm ab}\longrightarrow H_{\rm ab}
\longrightarrow0.                                      \tag{A}
\]

Writing \(N\to R_{\rm ab}\) is harmless shorthand for the first arrow.  It
does not assert that \(N_{\rm ab}\), or \(N/[R,N]\), embeds in
\(R_{\rm ab}\).

Choose \(r_x,r_y\in R\) above \(2e_x,2e_y\) modulo \(18\mathbf Z^2\).
Because the whole \(H_{\rm ab}\) has exponent nine, the images of
\(9[r_x]\) and \(9[r_y]\) in \(H_{\rm ab}\) vanish.  Exactness of (A) then
gives classes in \(N/[R,N]\), each represented by an actual element
\(c_x,c_y\in N\), with

\[
[c_x]_{R_{\rm ab}}=9[r_x]_{R_{\rm ab}},\qquad
[c_y]_{R_{\rm ab}}=9[r_y]_{R_{\rm ab}}.
\]

Equivalently at group level, lift a commutator expression for the image of
\(r_x^9\) (or \(r_y^9\)) in \([H,H]\) to a word in \([R,R]\); correcting
\(r_x^9\) by that lift produces the required element of \(N\).  This confirms
that v458 has actual elements, not merely abstract classes.  Noninjectivity of
the first arrow in (A) is irrelevant.

## 4. Fox zero and normalized values

The marked Cayley graph of \(Q_2\) is the covering of the two-petal rose
corresponding to \(R\).  Hence its fundamental group is \(R\), and cellular
Hurewicz/Fox identification gives

\[
R_{\rm ab}\otimes\mathbf F_3
 \;\cong\;H_1(\operatorname{Cay}(Q_2;x,y);\mathbf F_3)
 \;=\;Z_1(\operatorname{Cay}(Q_2;x,y);\mathbf F_3).
\]

The final equality is literal because a graph has no 2-cells.  The pinned
right Fox convention fixes coordinates and the \(Q_2\)-module direction, but
does not introduce a quotient.  In particular, no \(Q_2\)-coinvariants have
been taken.  Thus \(J(c)=0\) exactly when the class of \(c\) in
\(R_{\rm ab}\otimes\mathbf F_3\) is zero.

Tensoring the two integral equalities above kills their right sides because
\(9=0\) in \(\mathbf F_3\); hence \(J(c_x)=J(c_y)=0\).  If

\[
\epsilon(r_x)=2e_x+18a,\qquad
\epsilon(r_y)=2e_y+18b,
\]

then exponent sum factors through \(R_{\rm ab}\), so the equalities there are
exact integer equalities

\[
\epsilon(c_x)=18e_x+162a,qquad
\epsilon(c_y)=18e_y+162b.
\]

Both vectors lie in \(18\mathbf Z^2\), as required.  Dividing first by 18
and only then reducing modulo three gives

\[
\nu(c_x)=e_x+9a=e_x,qquad
\nu(c_y)=e_y+9b=e_y.
\]

Therefore \(\nu(\ker J)=\mathbf F_3^2\) and \(e_2=2\).

## 5. Consequences and claim boundary

Substitution into v457 is arithmetically and logically exact:

\[
\begin{aligned}
\dim\widehat K_2&=54,428+2=54,430,\\
S_2=J(\ker\nu)&=K_2,\\
\dim S_2&=54,426+2=54,428,\\
7-e_2&=5\quad\text{independent legality rows},\\
\sum_{d=2}^6\delta_d&=5-e_2=3.
\end{aligned}
\]

Since every \(\delta_d\ge0\) and \(C_2=12,095\), the last equality gives
\(12,092\le\dim H^{[2]}\le12,095\).  The cap sum also checks directly:
\(12,095+14,113+12,099+6,050+2,017=46,374\), while the transition telescope
gives \(54,430-8,059=46,371\), leaving exactly three.

The elements \(c_x,c_y\) are existential abelianization preimages.  V458
correctly uses them only to prove a homology-level source equality.  Section 5
explicitly says that literal adjustment words have not been exported and
separates their future Smith/preimage materialization from the theorem.  It
does not promote this result to a physical residual verdict, MEMBER,
NONMEMBER, A0, COMMON, a compatible lift, fake, or Ihara.

No proof or code artifact was changed; no git, workflow, GHA, or production
run was invoked.  The sole worktree write is this designated reply.

`verified=false` (paper proof plus finite cross-checks; no Lean certificate).

NORMALIZED_KERNEL_TWO_PLANE_V458_AUDIT_PASS
