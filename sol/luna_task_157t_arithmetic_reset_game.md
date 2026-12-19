# Luna task 157t - arithmetic-reset power game for elementary chief factors

Role: mathematical co-designer/adversarial auditor. No GAP, heavy local
calculation, implementation/workflow edits, git, push, or GHA.

Allowed write only:

- `sol/luna_reply_157t_arithmetic_reset_game.md`

Read replies 157n, 157o, 157q, and the exact D972 972/324 semantic/dichotomy
notes. Audit this refinement.

Let `X=GT(M)` and let `A` be the authenticated arithmetic subgroup. Arithmetic
elements have compatible global lifts. If a current finite path has outside
base image `x`, left multiplication by any `a in A` gives another valid path
with base `a*x`, still outside (normality of A is not needed). Then take an
n-th shadow power. Under the full fixed crossed-cocycle obstruction hypothesis,
`p | n` kills a fixed elementary-abelian p-obstruction class. Thus define a
finite p-labelled transition

    x --p--> (a*x)^n

whenever `a in A`, `p | n`, and `(a*x)^n` is outside. For primes not dividing
`|X|`, CRT gives a self-loop. For the actual `|X|=972=2^2*3^5`, only labels
2 and 3 require a finite check.

Prove or refute:

> If the greatest safety set `W subset X\A` is nonempty, where every `x in W`
> has at least one 2-edge and one 3-edge back into W, then arbitrary finite
> sequences of elementary-abelian chief primes can be absorbed while keeping
> an outside D972 root. Together with the repowered-prefix Konig lemma and the
> full typed power-cocycle theorem, this closes all elementary-abelian chief
> factors without requiring a fixed order-3 root.

Check multiplication order (left versus right arithmetic factor) against the
published shadow law, whether arithmetic multiplication preserves every side
condition and acts on the obstruction class in the required way, whether
`p|n` alone really annihilates the class (state the exact fixedness needed),
and whether exponents may be reduced modulo `exp(X)` without losing the
divisibility constraint. Specify an exact finite algorithm/receipt for W that
does not guess the 324 arithmetic labels. Separate this elementary-abelian
result from nonabelian chief factors.

Return a precise verdict and terminal impact, not an A/B claim.
