# Luna task 157s - repowered-prefix compactness adjudication

Role: independent mathematical auditor. No GAP, implementation, git, or GHA.

Allowed write only:

- `sol/luna_reply_157s_repowered_prefix_tree.md`

Read replies 157n and 157q. Adjudicate the following objection to 157q section
5. At a chief step, an exponent `n == 1 mod d` may change the shadow at every
intermediate level while fixing only its D972 base image `x`. That need not be
fatal: replace the *entire existing compatible prefix* by its componentwise
n-th power, then attach the corrected lower shadow to the new terminal
vertex. At each finite depth this yields some valid compatible path whose
D972 root is still the same outside `x`. The paths constructed at successive
depths need not extend one another. Instead take the tree of **all** valid
finite compatible paths rooted at `x`; it is prefix-closed by definition,
finite at each level, and has a node at every depth, so Konig yields a branch.

Decide rigorously whether this removes the need for

    n == 1 mod exponent(all previously settled images)

and leaves only `n == 1 mod d`. Check that componentwise powering is defined
at every fixed isolated object, reductions commute with powers, every powered
prefix remains settled/charming/onto, the corrected child reduces to the
powered terminal vertex, and the all-path tree is genuinely finitely
branching. Give a counterexample if any step fails. Keep the full A.18
obstruction/cocycle hypotheses explicit; this task is only about compatibility
and compactness, not about proving those hypotheses.

Return PASS/FAIL/CONDITIONAL_PASS and the corrected theorem. Do not run a
calculation or claim B4-B.
