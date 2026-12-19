# Luna task 157az — bypass the circular obstruction complex

Act as Luna.  Design the smallest sound route from an explicit nonzero B4
core pair to 325 genuine roof outputs without assuming the circular
"zero obstruction iff typed ML lift" lemma rejected in 157av.

Compare two routes:

1. direct finite enumeration/replay of `ML(K)` and the exact reduction to the
   972 roof; and
2. a proved correction complex with one pentagon word (five occurrences), two
   hexagons, A.3, marking, charming/heart/onto, representative independence,
   and explicit syzygies.

Prefer direct replay if it avoids proving a general obstruction theorem.
State exactly which finite quotient(s), generators, relations, and maps are
needed; how isolation is certified; how outputs are deduplicated at the roof;
and how a source-dependent power is converted into an actual ML(K) witness.
Account for the revised PB3 operator annihilator set `{2,3,4,6,9,12}` but do
not transfer it to a B4 subquotient without proof.

Give an executable complexity estimate from the known orders/ranks and a
fail-closed staged algorithm.  Identify a finite early gate that can kill the
route cheaply.  Do not write implementation, run GAP, or claim B4-B.

Write only `sol/luna_reply_157az_direct_ml_lift_bypass.md` and return one of:

```text
DIRECT_ML_BYPASS_DESIGNED
BLOCKER_DIRECT_ML_BYPASS: <exact obstruction>
```

