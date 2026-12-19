# Luna task 157cc: B4-B compatibility/cofinality theorem hunt

## Role and scope

You are Luna. Perform a read-only mathematical/literature audit and write only
`sol/luna_reply_157cc_b4b_compatibility_theorem.md` (temporary files outside the repository).
Do not run GAP, edit code/workflows, use git/GHA, or read Desktop `立上設計まとめ.txt`.

## Objective

Find a citation-ready theorem or a short self-contained argument that closes the
following missing B4-B bridge:

1. at finite isolated B4 roofs, more than 324 genuine typed lifts forces all 972
   roof shadows to lie in the finite image;
2. this happens along a nested/cofinal family of finite quotients;
3. compatible finite fibers then yield an element of the relevant profinite
   GT object lifting each shadow.

The current audit already knows that nonempty fibers at every level of one
nested cofinal chain give a compatible branch by finite inverse-limit/Konig
compactness. The live gap is whether the available B4 roofs/refinements form a
cofinal system for the full topology needed by ordinary `\widehat{GT}`, and
whether the transition maps preserve the typed fibers used by the 325-lift
argument.

## Sources to inspect

- `docs/研究目的.md`, `docs/week1-定義ノート.md`, `docs/notes/`,
  `provenance/CLAIMS.md`, and relevant prior `sol/` replies.
- Local PDFs/text in `papers/` and `papers/txt/`.
- The Desktop folder named `文献リスト`, including `2607.05283v1.pdf`, but do
  not open `立上設計まとめ.txt`.
- Internet only if needed, and only primary papers/official publication pages.
  Any mathematical formula relied on from a PDF must be checked against the
  rendered page image as required by AGENTS.md.

## Required deliverable

Give one of:

- `B4B_COMPATIBILITY_THEOREM_FOUND`, with exact hypotheses, statement, proof
  mapping to our objects, page/theorem citations, and a list of remaining
  finite computations; or
- `B4B_COMPATIBILITY_THEOREM_BLOCKED`, with an exact counter-gap and the
  smallest additional lemma/data that would close it.

Adversarially distinguish discrete faithfulness, residual finiteness,
injectivity of profinite completion, cofinality of a quotient family, and
surjectivity/compatibility of inverse systems. Do not promote a finite all-pass
search or a single stage to B4-B.
