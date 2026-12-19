# Luna task 157al — prime-index 325-to-surjectivity theorem

Role: Luna mathematical auditor. Do not implement, run GAP, use git, push, or
GHA. Write only the specified reply.

Audit and formalize this proposed label-free route. Let `X=GT(M)` be the
authenticated 972-element finite roof group and let the arithmetic image
`A <= X` have authenticated order 324. For a typed refinement `K <= M`, let

`I_K = image(R_(K,M): GT^heart(K) -> X)`.

Because every arithmetic Galois element has compatible shadows at all finite
levels, the proposal uses `A <= I_K`. Since `[X:A]=3` is prime, the subgroup
lattice interval has only `A` and `X`. Hence 325 distinct authenticated roof
values in `I_K` force `I_K=X`, without knowing which 324 rows form `A` and
without knowing whether `A` is normal.

Decide rigorously:

1. whether `A <= I_K` follows from the typed definitions, including marking,
   heart/charming and the exact reduction convention, or requires an extra
   theorem/receipt;
2. whether `I_K` is genuinely a subgroup for the exact GT^heart object used;
3. whether 325 distinct fully valid path roofs therefore force all 972 roof
   fibers nonempty at that refinement;
4. how this combines over a nested cofinal isolated family and finite-fibre
   compactness to prove B4-B;
5. the exact dual A certificate if some authenticated refinement has
   `|I_K|=324` (and whether equality with A follows without row labels);
6. every full A.18, PB3/PB4, five-coface, marking, onto/charming,
   representative, isolated/cofinality condition that the 325 witnesses must
   satisfy; and
7. an implementation-ready minimal receipt/checker contract for a
   `325_TO_972_SURJECTIVITY` gate.

Do not treat raw Burau/power images as elements of `I_K` unless a soundness
bridge proves that each counted output is an actual GT^heart(K) path reducing
to its recorded roof key.

Write `sol/luna_reply_157al_prime_index_325_surjectivity.md`. End with exactly
one of `PRIME_INDEX_325_VALID_CONDITIONALLY` or `PRIME_INDEX_325_FALSE`.
