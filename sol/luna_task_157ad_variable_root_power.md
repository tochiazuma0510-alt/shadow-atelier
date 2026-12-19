# Luna task 157ad — variable-root power compactness audit

Role: Luna independent mathematical auditor. No implementation, GAP, git,
push, or GHA.

Audit the following proposed strengthening adversarially.

Let `X=GT(M)` be finite and let `A<=X` be the authenticated arithmetic image,
with `[X:A]=3`. At depth `j`, allow the roof target to vary over all
`X\A`, rather than preserving one chosen `x`. If for every depth there is at
least one valid finite compatible path whose roof lies in `X\A`, then the
tree of all such paths is finitely branching; does Koenig compactness force an
infinite branch with one fixed outside roof target? State the exact hypotheses
needed for prefix stability, isolated/cofinal typing, and arithmetic resets.

Then audit the moving operation on an entire prefix:

`P -> (a P)^n`, with a compatible arithmetic prefix `a`, requiring only that
the new roof `(a_0 x)^n` remain outside `A`, not equal the old `x`. Determine
precisely whether this removes the fixed-root cocycle paradox and the
congruence `n == 1 mod ord(x)`, and what full typed A.13--A.18 obstruction law
is still required.

Finally analyze the minimal characteristic-3 residue after the conditional
index-three transfer theorem of reply 157z. Reduce it, when possible, to
relative cohomology for either `X/A=C3` (normal case) or the coset quotient
`S3` with stabilizer `C2` (nonnormal case). Give exact module-theoretic
conditions under which the relative H1/H2 obstruction vanishes, and identify
whether a finite computation on authenticated action modules could decide the
remaining elementary lane. Do not claim the actual D972 hypotheses unless
they are supplied.

Write the complete audit to `sol/luna_reply_157ad_variable_root_power.md` with
a clear verdict and its impact on B4-B.
