# Task 157i: PB3/PB4 power-tower audit

## Verdict: CONDITIONAL_PASS

The pure profinite power tower is a valid cofinality mechanism, and it closes
the cofinality-only sublemma below a given typed B4 roof. It does not by itself
produce that roof, any GT-shadow lift, or the B4 terminal conclusion.

### 1. Openness and characteristicity

Let `G_r = widehat(PB_r)`. `PB_3` and `PB_4` are finitely generated, so their
completions are topologically finitely generated. Nikolov--Segal, *Powers in
finite groups*, Groups Geom. Dyn. 5 (2011), pp. 501--507,
DOI 10.4171/GGD/136, arXiv:0909.4639, states precisely:

* Theorem 1 (p. 501): for `q,d in N`, the qth-power subgroup of every finite
  d-generator group has bounded q-power width `f(d,q)`.
* Corollary 1 (p. 501): for a finitely generated profinite `G`, the
  algebraically defined `G^q = <g^q : g in G>` has finite width and is closed.
* Corollary 2 (pp. 501--502): `G^q` is open; this last step explicitly uses
  the positive Restricted Burnside Problem.

Thus `P_r(q)`, defined with a closure, equals the closed subgroup `G_r^q` and
is open. It is characteristic because the set of qth powers is preserved by
every automorphism and Corollary 1 identifies its generated subgroup with the
closed `P_r(q)`. This uses the stated theorem and corollaries, not vague
Restricted Burnside folklore.

### 2. Cofinality of `q_j = lcm(1,...,j)`

The sequence is nested because `q_j` divides `q_(j+1)`, hence
`P_r(q_(j+1)) <= P_r(q_j)`.

For an open normal `K` in `G_r`, the finite quotient `G_r/K` has finite
exponent `e`. Once `e` divides `q_j`, every qjth power maps to 1 in the
quotient, so `P_r(q_j) <= K`. Taking `j >= |G_r/K|` is already enough, since
the quotient exponent divides the lcm of the integers up to its order. The
same proof works for `q_j = j!`. Therefore this is a genuinely cofinal chain
of open characteristic normal subgroups of `G_r`.

### 3. Exact five-coface restriction

All maps here are pure-braid maps. Each coface extends uniquely to a continuous
map between profinite completions. For every coface `widehat(phi_i): G_3 -> G_4`,

    widehat(phi_i)(P_3(q)) = widehat(phi_i)(G_3^q) <= G_4^q = P_4(q),

so `P_3(q) <= intersection_i widehat(phi_i)^(-1)(P_4(q))`.

For the reverse inclusion, use the standard first-three-strands coface
`phi_123`. The paper PDF p. 49, equation (A.18), displays

    phi_123(x_12) = x_12,
    phi_123(x_23) = x_23,
    phi_123(x_13) = x_13.

The page image is `papers/2008.00066-what-are-gt-shadows.pdf` p. 49; the text
extraction is `papers/txt/2008.00066-what-are-gt-shadows.txt:4059-4096`.
The pure-braid strand-forgetting map `p_4: PB_4 -> PB_3`, sending
`x_i4 -> 1` and preserving `x_ij` for `j <= 3`, is the Fadell--Neuwirth
retraction. The local proof records this at
`docs/notes/b4_direct_adjudication_feasibility_v1.md:78-80` and records
`p_4 phi_123 = id` at
`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:85`.
It is not asserted, or needed, as a homomorphism on full `B_4`.

After completion, `widehat(p_4) widehat(phi_123) = id_G3`. If `x` lies in the
five-coface intersection, then `widehat(phi_123)(x) in P_4(q)`, and hence

    x = widehat(p_4) widehat(phi_123)(x)
      in widehat(p_4)(P_4(q)) <= P_3(q).

Therefore, with the 2008 definition of the coface restriction,

    (P_4(q))_PB3 = P_3(q),

with both inclusions proved.

### 4. Relative typed version

There is a necessary typing correction. The `P_r(q)` above are subgroups of
profinite completions, whereas a 2008 roof `widetilde M` is a discrete
finite-index normal subgroup. The literal expression `widetilde M intersect
P_4(q)` is undefined unless `widetilde M` means its profinite closure.

Write `overline(widetilde M) <= G_4` for that closure and define

    overline(M) = intersection_i widehat(phi_i)^(-1)(overline(widetilde M)).

For a genuine roof, `overline(widetilde M)` is open and B4-invariant, and
`overline(M)` is the closure of the subgroup defined by (2.4). Define
`K_q = overline(widetilde M) intersection P_4(q)`. Finite distributivity of
inverse images and part 3 give

    (K_q)_PB3
      = intersection_i widehat(phi_i)^(-1)(overline(widetilde M) intersection P_4(q))
      = overline(M) intersection P_3(q).

For discrete notation, replace `K_q` by `PB_4 intersection K_q` and `M` by
`PB_3 intersection overline(M)`; the corresponding equality then holds in
the discrete pure groups.

Because `P_4(q)` is characteristic in `G_4`, it is invariant under the
conjugation action of `B_4` on `PB_4`. Thus `K_q` is B4-normal when
`widetilde M` is B4-normal. It is open, hence finite index. The divisibility
chain makes the `K_q` directed. If `L` is finite-index normal in `B_4` and
`L <= widetilde M` (therefore `L <= PB_4`), the finite quotient `PB_4/L` has
exponent `e`; part 2 gives `P_4(q_j) <= overline(L)`, hence `K_(q_j) <= L`.
The corrected tower is therefore cofinal below the fixed roof.

The raw `K_q` need not itself be isolated in the 2008 sense. However,
Corollary 3.5 of the 2008 paper
(`papers/txt/2008.00066-what-are-gt-shadows.txt:2394-2405`) supplies an
isolated subgroup below every finite-index B4-normal subgroup. Applying it
below each `K_(q_j)` yields an isolated cofinal family. This closes the
cofinality-only part of 7V, conditional on the existence and typing of
`widetilde M`. If a stronger contract requires every isolated stage to retain
the exact equality `M intersection P_3(q_j)`, that does not follow:
isolatedization only gives a smaller subgroup and needs a separate restriction
equality proof.

### 5. Terminal impact

The tower does not establish existence of a B4 roof inducing the D972 `M`.
The 2008 Proposition 2.5/3.9 route only supplies an isolated B4 refinement
whose induced PB3 subgroup is contained in a prescribed finite PB3 kernel
(`papers/txt/2008.00066-what-are-gt-shadows.txt:2563-2605`), not equality with
the fixed D972 roof.

Even assuming a genuine `widetilde M`, the remaining B4-A/B obligations are
untouched: nonempty compatible lift fibers at every isolated stage, the five
A.18 transports, both hexagons, the pentagon, charming and onto conditions,
settlement/reduction to the D972 rows, and the required typing of the roof.
Thus this closes only the 7V cofinality sublemma (conditionally), not
`B4-7V-COFINAL-COMPAT`; B4-B remains UNKNOWN and a finite all-pass cannot be
promoted to B.

### 6. Full braid powers versus pure powers

The 2008 category explicitly uses finite-index normal `N` in `B_4` with
`N <= PB_4` (Definition 2.9,
`papers/txt/2008.00066-what-are-gt-shadows.txt:1316-1319`; the NFI convention
is at `:441-454`). Consequently the natural tower for typed coface data is
the pure tower `P_r(q) <= widehat(PB_r)`, not an unrestricted full-braid
tower.

Let `B_r^q` instead denote the subgroup generated by qth powers in the full
braid group. If `12 = exp(S_4)` divides `q`, the permutation quotient sends
every qth power to 1, so `B_4^q` is contained in the pure kernel. This repairs
the NFI containment and gives a full-braid cofinal family after intersecting
with `B_4`. It does not identify that family with `P_4(q)`, nor make the
five-coface equality automatic.

Indeed, for every multiple `q` of 12,

    sigma_1^q = x_12^(q/2) = phi_123(x_12^(q/2)) in B_4^q.

But `x_12^(q/2) not in P_3(q)`: under the abelianization `PB_3 -> Z^3`,
`P_3(q)` maps into `q Zhat^3`, whereas this element has first coordinate
`q/2`. Hence the full-power preimage under `phi_123` is strictly larger than
the pure `P_3(q)` candidate. Divisibility by 12 repairs purity/type, but merely
changes the tower and leaves a new full-versus-pure restriction proof necessary.
