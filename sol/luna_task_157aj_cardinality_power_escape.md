# Luna task 157aj — cardinality escape without arithmetic row labels

Role: Luna mathematical auditor. Do not implement, run GAP, use git, push, or
dispatch GHA. Write only the requested reply.

The arithmetic-key bridge in 157ah failed because the 324 rows are not
individually authenticated. Determine whether the B4-B power route can bypass
row labels using only the accepted scalar theorem `|X|=972`, `A <= X`,
`|A|=324` and the exact power-map image sizes supplied by the pending
power-spectrum receipt.

Prove or refute, with all quantifiers and left/right conventions explicit:

1. If `P_n(X)={g^n:g in X}` has more than 324 elements, then for every fixed
   `a in A` there is an `x notin A` such that `(a*x)^n notin A`, without
   normality or a membership list.
2. State the sharp variant for an allowed subset/coset of sources rather than
   all of `X`, and identify exactly which version the existing moving-root
   correction construction needs.
3. Combine the result with `sol/luna_reply_157ad_variable_root_power.md`:
   decide whether nonempty finite path sets at every depth follow merely from
   the per-depth image-size inequality, or whether prefix compatibility needs
   an additional relative/fibrewise inequality. Give the exact sufficient
   counting condition if the naive global condition is insufficient.
4. Combine it with the norm identity from
   `sol/luna_reply_157y_moving_power_norm.md`: distinguish a universal exponent
   that kills the full typed obstruction from exponents that kill only one
   module/component. List every remaining typed A.18/cofinality condition, so
   this lemma cannot be overclaimed as B by itself.
5. Give an implementation-ready decision rule consuming only a checked
   multiplication/power receipt and the authenticated scalar 324, with no
   guessed arithmetic labels. Say exactly which image cardinalities/fibres the
   next GHA run should emit.

Write the full result to
`sol/luna_reply_157aj_cardinality_power_escape.md`. End with one of
`BYPASS_VALID_CONDITIONALLY` or `BYPASS_INVALID`.
