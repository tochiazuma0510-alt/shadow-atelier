# Luna task 157ay — noncircular isolated nested-pair theorem

Act as Luna, mathematics only.  Starting from the exact B4-normal pair
`C_E <= C_P` of 157as/157av and the primary paper's Propositions 3.3, 3.6,
3.7, 3.9 and Corollary 3.5, determine whether one can construct nested
isolated objects `K <= H <= M_B4` while retaining a nonzero section of
`C_P/C_E`.

Hostile constraints:

1. A B4 core is not automatically isolated.
2. Corollary 3.5 only supplies an isolated refinement below a given object.
3. Do not assume simultaneously `K<=C_E` and `C_P<=H` unless the construction
   proves it.
4. Separate existence of a nested isolated pair from preservation of a
   specific chief factor.
5. Check whether the sharp operation `N -> N#` is monotone for inclusions; if
   not, give the smallest valid replacement using intersections/cofinality.
6. Decide whether the 325 argument actually needs `H/K` to equal the raw core
   section, or whether a finer isolated pair plus an induced subquotient is
   enough.

Use PDF page images for every load-bearing primary statement.  Produce a
fully quantified theorem with proof if possible; otherwise a sharp no-go
statement and the exact extra finite certificate that would repair it.  Do
not implement, run GAP, modify other files, or claim B4-B.

Write only `sol/luna_reply_157ay_isolated_nested_pair.md` and return one of:

```text
ISOLATED_NESTED_PAIR_THEOREM
BLOCKER_ISOLATED_NESTED_PAIR: <exact missing premise>
```

