# Luna task 157am — primary-source closure of the 325 gates

Role: Luna independent mathematical auditor. Do not implement, run GAP, use
git, push, or GHA. Write only the specified reply.

Audit whether the two conditional gates in
`sol/luna_reply_157al_prime_index_325_surjectivity.md` are already theorems of
the primary paper for isolated refinements.

Use the PDF page images, not only extracted text, for
`papers/2008.00066-what-are-gt-shadows.pdf`:

- Proposition 2.22, PDF/printed p.28: charming shadows form a groupoid;
- Proposition 3.7, pp.31–32: for isolated objects `ML(K)=GT^heart(K)` is a
  finite group and `ML_(K,M)` is a group homomorphism;
- Proposition 3.11 and the proof of Theorem 3.8, p.36: every
  `T in \widehat{GT}` produces compatible shadows at every isolated level;
- natural map (3.24), Definition 3.12 and Corollary 3.13, p.38.

Let `A` be the image of `G_Q -> \widehat{GT} -> ML(M)`, and for isolated
`K <= M` let `I_K=image(ML_(K,M))`. Decide whether these statements prove,
without any row-level arithmetic labels:

1. `I_K <= ML(M)=X` is a subgroup;
2. `A <= I_K`, by taking the compatible K-component of the same Galois/GT
   element; and hence
3. if `|X|=972`, `|A|=324`, then 325 distinct valid elements of `I_K` force
   `I_K=X`.

Separate theorem hypotheses from current D972 certification: `M` and each `K`
must truly be isolated objects in the paper's poset, the implemented reduction
must equal `ML_(K,M)`, and the scalar 324 must be the same arithmetic image.
State whether any heart/charming/onto gate remains beyond the primary theorem
once those hypotheses are met.

Write `sol/luna_reply_157am_primary_close_325_gates.md`, with exact page/formula
citations and a concise proof. End with exactly one of
`PRIMARY_325_GATES_CLOSED_CONDITIONALLY_ON_ISOLATED_TYPING` or
`PRIMARY_325_GATES_NOT_CLOSED`.
