# Luna task 157ak — audit the path-roof cardinality/König bypass

Role: Luna independent mathematical auditor. Do not implement, run GAP, use
git, push, or GHA. Write only the specified reply.

Read `sol/luna_reply_157ad_variable_root_power.md` and
`sol/luna_reply_157aj_cardinality_power_escape.md` in full. Audit the following
proposed correction to 157aj's per-prefix condition.

Let `T_j` be the finite set of all actual valid paths through depth `j`, with
actual prefix truncations, prefix-stable validity, and a roof map
`r_j:T_j -> X` that is unchanged by truncation. Let `A` be the arithmetic
image in the finite roof set/group `X`, with only its authenticated cardinality
`|A|=324` known. Suppose for every depth in a cofinal tail that

`|r_j(T_j)| > 324`.

Then `S_j={P in T_j:r_j(P) notin A}` is nonempty at every level, truncation
maps `S_(j+1)` into `S_j`, and the union of the `S_j` is a finitely branching
infinite-height tree. Hence König gives an infinite branch with one fixed roof
outside `A`. This appears not to require every retained prefix to have a child;
dead prefixes can be pruned automatically.

Decide rigorously whether that lemma is correct. If correct, distinguish it
from the invalid raw condition `|P_n(X)|>324`: state exactly what a producer
must prove so that a checked set of powered outputs is a subset of
`r_j(T_j)`—namely full typed A.18, reduction, marking, onto/charming,
representative, and path-prefix gates. Decide whether individual arithmetic
row labels or normality are needed anywhere. Identify the weakest counting
condition (distinct roof values, not path multiplicity) and the exact
cofinality/profinite hypotheses still needed.

Write the full verdict to
`sol/luna_reply_157ak_path_roof_count_konig_audit.md`. End with exactly one of
`PATH_ROOF_COUNT_BYPASS_VALID_CONDITIONALLY` or `PATH_ROOF_COUNT_BYPASS_FALSE`.
