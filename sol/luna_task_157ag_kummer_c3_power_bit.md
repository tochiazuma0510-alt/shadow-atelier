# Luna task 157ag — Kummer C3 bit versus the power strategy

Role: Luna mathematical/provenance auditor. No implementation, GAP, git,
push, or GHA.

Audit whether the accepted 972/324 arithmetic construction actually implies
that the arithmetic image `A` is a normal index-three subgroup of the roof
group `X`, because the degree-three Kummer entanglement is the kernel of a
homomorphism `X -> C3`. Use only accepted theorem/certificate provenance;
do not infer this from cardinalities or an abstract fibre-product model.

If normality and an explicit quotient character are supplied, prove the exact
consequence for the variable-root power plan: for every `a in A` and outside
`x`, `(a*x)^n` is outside iff `3` does not divide `n`; hence no operation whose
typed obstruction is exactly that quotient character can both annihilate it
and stay outside. Decide whether this identifies the remaining characteristic
3 obstruction as the one Kummer-entanglement bit, or whether a comparison
between the typed A.18 defect and the arithmetic quotient character is still
missing.

Also state the strongest useful bifurcation: if the typed p=3 class maps
nontrivially to that character, does it yield an A certificate at a finite
refinement; if the character component vanishes uniformly on a cofinal power
tower, what additional gates are needed for B? Keep B4-A/B UNKNOWN unless a
full proof is genuinely present.

Write `sol/luna_reply_157ag_kummer_c3_power_bit.md` with precise file/line
evidence and a fail-closed verdict.
