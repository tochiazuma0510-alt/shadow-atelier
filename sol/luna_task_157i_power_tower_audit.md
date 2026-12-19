# Luna task 157i — PB3/PB4 profinite power-tower audit

Role: independent adversarial mathematics auditor. Do not implement a campaign, run GAP, dispatch GHA, or perform git operations.

Allowed write: `sol/luna_reply_157i_power_tower_audit.md` only.

## Question

Audit whether the researcher's suggestion of the `B_3^n/B_4^n` line yields a genuinely cofinal typed family after correcting it to pure profinite braid groups.

For `r=3,4` and `q>=1`, set

`P_r(q) := closure(< g^q : g in \widehat{PB_r} >)`.

The proposed claims are:

1. `P_r(q)` is open and characteristic in the finitely generated profinite group `\widehat{PB_r}`. Check the exact theorem and hypotheses in Nikolov--Segal, *Powers in finite groups*, Groups Geom. Dyn. 5 (2011), 501--507, DOI `10.4171/GGD/136` / arXiv `0909.4639`; do not replace the theorem by vague Restricted Burnside folklore.
2. The nested sequence `q_j=lcm(1,...,j)` (or `j!`) is cofinal among open normal subgroups: for every open normal `K`, some `P_r(q_j)<=K`, using the exponent of the finite quotient.
3. For the five A.18 cofaces `phi_i: \widehat{PB_3}->\widehat{PB_4}` and the 2008 definition
   `N_PB3 = intersection_i phi_i^{-1}(N)`, one has the exact equality
   `(P_4(q))_PB3 = P_3(q)`.
   Audit both inclusions. The proposed reverse inclusion uses the standard `phi_123` and the strand-deletion retraction `p_4 phi_123=id`; verify against the primary paper/page image or an already page-pinned local note. Do not assume deletion is a homomorphism on full `B_4`; this is a pure-braid statement.
4. Conditional typed-relative version: if a genuine B4 roof `\widetilde M` induces the D972 B3 roof `M` via (2.4), define
   `K_q = \widetilde M intersection P_4(q)`.
   Check
   `(K_q)_PB3 = M intersection P_3(q)`, B4-normality, finite index, directedness, and cofinality below `\widetilde M`.
5. Decide precisely whether 1--4 close the previously missing `7V-COFINAL` part of `B4-7V-COFINAL-COMPAT`, and state what remains (nonempty compatible lift fibers, five-coface/hexagon/pentagon/charming/onto/settlement, existence/typing of `\widetilde M`, etc.). A finite all-pass must not be promoted to B.
6. Compare full `B_r^q` with pure `PB_r^q`. State why the NFI category forces the pure version, and whether taking `q` divisible by `exp(S_4)=12` repairs or merely changes the full-braid proposal.

## Required output

Write `sol/luna_reply_157i_power_tower_audit.md` with verdict `PASS`, `CONDITIONAL_PASS`, or `FAIL`; a proof/counterexample for each numbered claim; exact source pins; and a concise terminal-impact statement for B4-A/B.

