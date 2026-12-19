# Luna reply 157bn - q5 terminal-premise closure audit

## Verdict

Q5_TERMINAL_PREMISE_BUNDLE_BLOCKED_ROOF_X_ARITHMETIC_BINDING

I audited the hypothetical case in which the q5 producer and the independent
checker already return a genuine zero-fiber PASS. That hypothetical receipt
would close the finite obstruction implication, but the repository does not
currently supply the theorem-level typing of its roof and target, nor the
group-valued arithmetic inclusion/order ledger. Therefore the q5 result
cannot yet be promoted to terminal B4-A.

This is not a request for an isolated PB4 source, raw 158, or an explicit
324-row list. Those are not needed for the direct index-3 argument. The
missing material is instead the smaller semantic theorem which says what the
finite model and its 972 rows are.

No local GAP, heavy producer, Git, or GHA was run.

## Primary paper anchors (checked from page images)

The decisive formulas were checked in
papers/2008.00066-what-are-gt-shadows.pdf:

- p. 5: genuine versus fake shadows, the existence-of-widehat-GT diagram,
  and the distinction between isolated PB4 objects and arbitrary finite
  windows.
- p. 13, (2.20) and Definition 2.6: the pentagon relation for a typed finite
  PB4 shadow.
- p. 14, Corollary 2.7 and (2.25)-(2.26): the induced group homomorphisms on
  B4/B3/PB4/PB3.
- p. 17, Definition 2.9: N must be a finite-index normal subgroup of B4,
  N <= PB4, and the maps (2.33)-(2.35) must be onto for a GT-shadow.
- p. 18, Proposition 2.11: a genuine source kernel is in
  NFI_PB4(B4), and the A.18/A.19 maps are compatible with the induced
  homomorphisms.
- p. 29, Definition 3.2, and p. 33, Theorem 3.8/Proposition 3.9: settled and
  isolated PB4 objects are what enter the main-line inverse-limit theorem.
- pp. 48-49, Proposition A.2 and (A.16)-(A.19): the coface maps are literal
  group homomorphisms and the displayed generator substitutions are the
  authoritative A.18 formulas.

These anchors make a finite permutation order or a digest insufficient to
identify an abstract PB3/M or GT^heart(M) target.

## 1. Exact roof claim

### Finite artifact result

The producer's build_roof() is deterministic and the independent checker
reconstructs the same construction:

- search/d972_b4_burau_fiber_v4.py:165-172 builds the G9 block and the
  GF(8)/PSL(2,8) block and returns their direct sum.
- search/check_d972_b4_burau_fiber_v4.py:176-183 independently rebuilds
  those two generators.
- search/d972_b4_burau_fiber_v4.py:743-766 checks the compact roof order
  1469664 and derived order 367416 before scanning.
- search/check_d972_dovetail_v2.py:549-599 checks the finite braid,
  projection, component, intersection, orientation, and order markers, and
  then checks that the frozen target set has 972 distinct keys.

Thus the code does establish a finite marked permutation model with the
advertised finite invariants. It also fixes the Artin words and the intended
name M = K^(9) intersection N_S4 in
search/d972_semantic_m_manifest_v1.json:4-33.

### Irreducible gap

This does not yet prove that the returned pair is the exact quotient map

~~~text
r : F2 -> PB3/M
~~~

with the named M. The semantic checker explicitly says that it never
constructs PB3 or an infinite quotient
(search/check_d972_semantic_m_v1.py:1-7) and forbids an infinite PB3 API
(:119-121). Its source_group, target_group, kernel-intersection, and order
fields are validated as a raw finite marker (:46-90), not as a proof of the
abstract kernel equality.

The earlier semantic audit records the same distinction: the finite model
Q0 and its pure subgroup are constructed, but identification with the named
PB3/PB4 window is not established
(sol/luna_reply_152_b4_semantic_bridge.md:101-114,231-240). The phase-0
certificate also has d972_0_2.status = UNKNOWN and
method = not_attempted for the marked-factor-map gate
(search/certs/d972_phase0_v1_20260813.json:1).

Status: finite construction and cross-check PASS; exact named quotient
binding FAIL/UNKNOWN. “Same order plus orientation” is not a substitute for
kernel equality.

Smallest repair: a lossless semantic-M receipt or paper theorem binding
the standard PB3 presentation, the two factor maps, their kernels and
intersection, and the marked generators to the exact permutation
representation used by build_roof(). This need not construct an isolated
PB4 source and need not rerun q5.

## 2. The 972-row target claim

### What is actually checked

The finite word/key artifact is tightly bound:

- search/d972_b4_burau_fiber_v4.py:190-223 evaluates each frozen word,
  reconstructs its roof key, requires 972 rows, and rejects duplicate frozen
  keys.
- search/check_d972_b4_burau_fiber_v4.py:201-218 independently checks the
  row shape, digests, and 972 distinct keys.
- In the full receipt replay,
  search/check_d972_b4_burau_fiber_v4.py:493-510 checks
  roof_key(word, roof, m) == key and binds the fiber representative's roof
  to roof_image_for_key(key).
- The same checker scans every supplied fiber and requires the key set to be
  complete relative to the 972-row artifact
  (:511-538).

Consequently the following finite subclaim passes: no duplicate frozen key is
accepted, and each row's f/roof coordinate is the value computed by the
v4 roof implementation.

### What does not follow

There is no theorem-level identity

~~~text
{the 972 frozen rows} = X = GT^heart(M).
~~~

The worker audit says its loop is exhaustive only for the finite Q0 and its
declared search domain; it records settled but does not use settled=true as
the append filter (sol/luna_reply_152_b4_semantic_bridge.md:191-225). The
same audit labels the 972 count a finite calibration ledger, not all relevant
B4 GT rows (:227-246,289-300). The claims ledger is explicit that the
cross-check attached to C-972 is the cardinality 972 only, not equality of
shadow sets or normal-form objects (provenance/CLAIMS.md:100).

The v4 semantic() object is only a declaration of
M, roof_count=972, arithmetic_count=324, and outside_count=648
(search/d972_b4_burau_fiber_v4.py:559-563). The independent checker merely
compares that declaration and its digest
(search/check_d972_b4_burau_fiber_v4.py:403-411). It cannot turn a digest
into target completeness.

Status: row replay/uniqueness/finite fiber completeness PASS; equality
with the relevant group X and omission-freeness relative to X FAIL/UNKNOWN.

Smallest repair: one lossless target-completeness certificate (or a
theorem) whose source and target are the bound PB3/M, which records the
finite GT equations, onto/settled conditions, the group law, and a complete
972 enumeration. A target digest alone is not enough. An explicit list of
324 arithmetic rows is not required for this repair.

## 3. A.18 plus unreduced Burau and the defect orientation

This claim is sound at the literal finite-map level.

The primary paper's Proposition A.2 (p. 48) states that (A.16)/(A.17) define
group homomorphisms, and p. 49 displays the five PB3-to-PB4 substitutions in
(A.18). Equation (2.20) on p. 13 is

~~~text
phi_234(f) phi_1,23,4(f) phi_123(f)
  = phi_1,2,34(f) phi_12,3,4(f)   (mod N).
~~~

With the v4 block order

~~~text
b1=123, b2=234, b3=12,3,4, b4=1,23,4, b5=1,2,34,
~~~

the zero-defect form is exactly

~~~text
(b5*b3)^(-1) * b2 * b4 * b1 = 1.
~~~

The code fixes the reverse paper-product convention in
search/d972_b4_burau_fiber_v4.py:97-103 and
:341-345; it implements the five A.18 pairs at :370-376 and the above
defect at :379-382. The independent checker reconstructs the same matrices
and A.18 pairs at search/check_d972_b4_burau_fiber_v4.py:274-317 and checks
the braid, commuting, and invertibility relations at :435-443.

Because the unreduced Burau image over GF(5) is finite, the finite matrix
map extends continuously to the relevant profinite completion. Therefore,
once a row is genuinely the image of a widehat-GT element in the same typed
PB4 quotient, paper (2.20) forces this finite defect to be the identity.
This is a one-way implication; the finite scan is not claiming a converse.

Status: PASS as an explicit A.18/Burau formula and obstruction
implication; conditional on the roof/target typing in Sections 1-2. The
finite code is not, by itself, a proof that its arbitrary row belongs to the
paper's GT^heart(M).

## 4. The A <= I <= X and order bundle

### What the order-only argument needs

Assume the following theorem-level data have been supplied:

~~~text
X is a finite group and |X| = 972;
pi_X : widehat GT -> X is a group homomorphism;
I = image(pi_X) is therefore a subgroup of X;
a_M : G_Q -> X is typed and factors through pi_X;
A = image(a_M) <= I and |A| = 324.
~~~

Then no explicit 324-key list is needed. This is exactly the simplification
already recorded in sol/sol_reply_152_pushback.md:805-847: under
A_ar <= P_K <= GT(M), the only possible image orders are 324 and 972, and
one complete empty/zero fiber forces the smaller case. The same logic works
with I in place of P_K.

### Current theorem-level status

The listed premises are not currently closed.

1. I <= X and “I is a subgroup” are formal consequences only after X
   is a group-valued target and pi_X is a defined homomorphism. The paper's
   inverse-limit theorem is stated over isolated NFI_PB4(B4) objects
   (p. 5, pp. 29-33), while the current M roof is a B3-side finite model. The
   prior deletion audit found that the exact B4-induced PB3 subgroup is
   M^[4] < M, not M; hence the canonical M roof is not automatically the
   induced B4 roof
   (sol/luna_reply_157bj_delete_core_roof_typing.md:317-331). This does not
   make an isolated source a required repair; it means an independent typed
   X/projection theorem is still needed.
2. |X|=972 is presently a finite count/metadata field, not an equality
   theorem for GT^heart(M). This is the Section 2 target-completeness gap.
3. A <= I requires the marking-compatible typed arithmetic map

~~~text
a_M = PR_M o Ih : G_Q -> X
~~~

   and a proof that it factors through the same pi_X. The dedicated audit
   receipt records typed_arithmetic_map_present=false,
   complete_A_ar_list_present=false, and status BLOCKED_UNKNOWN
   (search/certs/a_ar_membership_audit_v1_20260816.json:29-77). It also
   states that compatible factor maps and common-field/compositum data are
   missing (:73-75).
4. |A|=324 is currently a semantic declaration, not an authenticated
   arithmetic image theorem. The finite K9/S4 certificates and the 324
   count do not define the Galois image; the 157ae/157ah audits explicitly
   reject using the number 324 as a membership classifier
   (sol/luna_reply_157ae_arithmetic_subgroup_recovery.md:3-7,19-39;
   sol/luna_reply_157ah_arithmetic_key_bridge.md:16-52).

The current q5 output in ci/out/d972_b4_burau_fiber_v3.json:1 is in fact
UNKNOWN_RESOURCE, but the present verdict is stronger than that operational
fact: even granting a future checker-PASS zero row, the missing theorem bundle
above still blocks terminal promotion.

Status: the index-3 deduction is PASS conditionally; the actual X/A/I
theorem ledger is FAIL/UNKNOWN. The missing explicit 324 list is not the
blocker once a typed subgroup/order theorem is accepted. Here the
inclusion/order theorem itself is what is missing.

## 5. Conditional terminal proof

If the repairs in Sections 1, 2, and 4 are supplied and a q5 receipt has one
complete zero fiber, the exact proof is short:

~~~text
the complete q5 fiber has no identity pentagon image
=> its target t is not in I
=> I != X
=> A <= I <= X, I is a subgroup, and [X:A]=972/324=3
=> |I| is 324 or 972, so I=A
=> |X\A|=648 and every one of those shadows is fake (B4-A).
~~~

The first implication is the finite-map implication from Section 3: any
genuine profinite lift would map into the scanned finite fiber and would have
identity image of the paper's pentagon. Thus no row-level arithmetic oracle
or outside label is needed.

## 6. First missing item and minimal non-heavy repair

The first irreducible failure, in dependency order, is:

~~~text
ROOF_X_TYPED_BINDING:
the finite marked roof is the named PB3/M quotient, and the 972
finite ledger is exactly the group-valued target X=GT^heart(M).
~~~

Without this, the words target t, I, and zero row excludes a genuine lift are
not statements about the same mathematical object. The smallest non-heavy
repair is a signed, independently replayable semantic receipt (or a paper
proof) binding the standard source presentation, factor kernels,
intersection, group law, all 972 typed/settled rows, and the roof/key replay.
It need not contain a 324 arithmetic list and need not rerun the q5 fiber.

After that, the second independent gate is a concise X/A/I theorem ledger:
typed pi_X and a_M, A <= I, |X|=972, |A|=324, and subgroup status. That
ledger can be order-only; it need not label each arithmetic key.

Until both gates exist, the correct grade is candidate/cross-checked for the
finite artifacts, not Lean-verified and not terminal A.

## Evidence and reply hash

The source citations above are the primary audit trail. The current v4
constant bindings are also:

~~~text
WORDS_SHA       564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
ARTIFACT_ROWS   283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
TARGET_SHA      9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
TUPLE_SHA       32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
SEMANTIC_SHA    3a2168fc88c86c21eea4bff6fd2958bf18fe7bcee506e0c3cdf6c6f2a2cef729
~~~

SHA256(content excluding this hash line): c134d9226152ed2e5752d47312ead3a229ea98b36fd27bf66015e29c9bf09a34

Q5_TERMINAL_PREMISE_BUNDLE_BLOCKED_ROOF_X_ARITHMETIC_BINDING
