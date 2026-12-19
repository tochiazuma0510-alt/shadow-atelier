# Luna task 157ah — construct the D972 arithmetic-key bridge if possible

Role: Luna constructive mathematician/implementer. Do not run local GAP, git,
push, or GHA.

Starting from the exact gap identified in reply 157ae, inspect the accepted
K9 and N_S4 factor-coordinate constructions and the current canonical D972
target keys. Determine whether the arithmetic subgroup can be expressed
constructively as a compatibility condition between the two factor Kummer
coordinates (for example, a mod-3 equality after a proved normalization).

The required output is not the number 324. It is a theorem-backed function on
each canonical D972 key, with:

* exact definitions of both factor characters and their normalization;
* proof that every arithmetic image satisfies the equality;
* proof of the converse using the accepted compositum/common-field theorem;
* subgroup closure, exact order 324, normality/core/coset action if derivable;
* a complete sorted 324-key list and membership digest; and
* an independent checker that reconstructs the criterion without importing
  producer helpers.

If all load-bearing coordinate/field bridges are present, implement a new
versioned producer/checker under `search/` and run only lightweight Python
self-tests (no full local GAP). If any bridge is missing, do not guess the
coordinate formula; instead give the shortest exact theorem/data needed to
finish it and a concrete implementation-ready schema.

Write `sol/luna_reply_157ah_arithmetic_key_bridge.md`, listing all files,
tests, hashes, and a fail-closed verdict. Do not modify existing artifacts.
