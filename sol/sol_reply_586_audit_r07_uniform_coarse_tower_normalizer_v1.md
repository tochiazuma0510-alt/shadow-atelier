# Task 586 — audit of the uniform coarse-tower normalizer (v460)

## Verdict

`PASS`

The v460 corollary follows from the literal v459 witnesses with no repair,
within its explicitly finite coarse-tower scope. `verified=false` remains in
force: this is not a Lean verification.

## F1. Quotient and kernel directions

For every quotient map `Q0 -> Q`, composition gives

\[
 \Omega_0=\ker(F\to Q_0)\subseteq R_Q=\ker(F\to Q).
\]

This direction is correct. The exact floors named in v460 are quotients of the
pinned `Q0=P x G9`: `504=P`, `2016=P x (G9/G9')`,
`54432=P x (G9/(G9')^3)`, and `Q0` itself. Thus the same inclusion
holds at every listed floor.

The fixed v459 words `r_x,r_y in Omega0` consequently lie in every
`R_Q`. Since `Exp(Gamma)=9` and their `Theta`-images lie in
`Gamma=Theta(Omega0)`, the already fixed literal words
`c_x=r_x^9,c_y=r_y^9` lie in `Omega`, not merely in an abelianized
kernel. This is an equality in the finite marked group `Delta`.

## F2. `J_Q` and the characteristic-three step

For each floor, `J_Q: Omega -> H1(R_Q; F3)` is the map induced by inclusion
`Omega -> R_Q`. Hence

\[
 J_Q(c_i)=[r_i^9]=9[r_i]=0
 \quad\text{in }H_1(R_Q;\mathbf F_3).
\]

The vanishing uses only the exponent-three coefficient field; it does not
assume an order-nine quotient factor or an abelianized preimage. The left/right
Fox convention only changes the chosen chain coordinates: the map used here is
inclusion on first homology, so its zero class is convention-independent.

For `Q' -> Q`, the correct kernel chain is
\(\Omega_0\subseteq R_{Q'}\subseteq R_Q\). Functoriality sends
\(J_{Q'}(c)\) to \(J_Q(c)\), including the two zero classes above.

## F3. Closed-form selector and uniformity

For `c in Omega`, write `nu(c)=(a,b) in F3^2` and use the canonical
representatives `a,b in {0,1,2}`. The word

\[
 \mathcal N(c)=c\,c_x^{-a}c_y^{-b}
\]

has \(\nu(\mathcal N(c))=0\) and \(J_Q(\mathcal N(c))=J_Q(c)\) for every
listed floor, because both `nu` and `J_Q` are homomorphisms to additive
abelian groups and \(J_Q(c_x)=J_Q(c_y)=0\). The (t)-selector in v460 follows
identically. It is not claimed to be a nonabelian group homomorphism.

The same literal suffix `c_x^(-a)c_y^(-b)` is therefore used at all floors;
there is no stage-dependent normalized-exponent preimage or choice. This claim
is appropriately restricted to words `c in Omega`. It does not normalize
arbitrary elements of `R_Q \ Omega`, and it says nothing about
refinements below \(\Omega_0\).

## F4. Boundary

The result genuinely supplies uniform normalization witnesses for the exact
504/2016/54432/\(Q_0\) coarse tower. It does not prove a cofinal/profinite
relative-dihedral homotopy, a physical fibre solution, an A0 result, or any
COMMON/compatible-lift/fake/Ihara claim.

`verified=false`

## Reproducibility receipt

- v460 proof: 4,011 bytes, SHA-256 `4ab676e82c4993e3ae05c69f51dca1e8affb9cfcaa96cc37f06195a1065cf9b5`
- v459 premise: 5,334 bytes, SHA-256 `9550faa47544952d12eac89fe61ccc46ccb155f105043b86724443abb9fa95e7`
- reply file: `3,198` bytes total; SHA-256 below is over the UTF-8 audit body before this receipt block: `6f922344e3ac4d752e2ca43a18d28f57ef5651ef65718348c609249408bfcd7e`
