# Luna reply 157aj - cardinality escape audit

## Verdict

The one-level cardinality lemma is valid under its stated finite-group
hypotheses. It does not bypass arithmetic row authentication, prefix
compatibility, the typed A.18 obstruction, or profinite cofinality.

The exact terminal ruling is:

```text
ONE_LEVEL_CARDINALITY_LEMMA = VALID
PREFIX/FIBRE ESCAPE = REQUIRES EXTRA INEQUALITY
MOVING POWER/NORM = CONDITIONAL SAFETY GAME
B4-B = UNKNOWN
BYPASS_INVALID
```

No arithmetic labels are inferred below. No implementation, GAP, Git, push,
or GHA was run.

## 1. The global power-image lemma

Let X be a finite group, let A <= X with |A|=324, let

```
P_n(S) = { s^n : s in S }
```

for a positive integer n, and use the ordinary group convention that `a*x`
means left multiplication. Assume

```
|P_n(X)| > 324.
```

Fix any `a in A`. Put `O = X \ A`. Left multiplication by a restricts to a
bijection `L_a: O -> O`, since `a*A=A` and the inverse is `L_(a^-1)`.

If every `x in O` satisfied `(a*x)^n in A`, then every n-th power of an
element of O would lie in A. Every n-th power of an element of A also lies
in A because A is a subgroup. Hence `P_n(X) <= A`, and
`|P_n(X)| <= |A| = 324`, contradicting the hypothesis. Therefore there is
some `y in O` with `y^n notin A`; taking `x=a^(-1)*y` gives `x in O` and
`(a*x)^n=y^n notin A`.

This proof uses neither normality nor a membership list. It is uniform in
the fixed `a`, and the same argument works for a right convention `x*a` by
using the bijection `y -> y*a^(-1)`. It does require that A is a subgroup;
the cardinality of an arbitrary 324-element subset is not enough to make
powers of its elements remain inside it.

The contrapositive is also useful:

```
for one fixed a, if every x outside A has (a*x)^n in A,
then |P_n(X)| <= 324.
```

The conclusion is existential. It does not identify x, certify an arithmetic
word for x, or provide a valid child in a refinement tree.

## 2. Sharp restricted-source variant

Let E be the allowed source subset, and fix `a in A`. The exact statement is

```
there exists x in E with (a*x)^n notin A
iff
P_n(a*E) is not a subset of A.
```

If `E <= X \ A`, then `a*E` is also outside A, but it need not be all of
`X \ A`. The best cardinality-only sufficient condition is

```
|P_n(a*E)| > |A| = 324.
```

The threshold is sharp for a cardinality-only test: an image of size at most
324 may be entirely contained in A, so its size alone gives no outside
witness. The global inequality for `P_n(X)` does not imply the restricted
inequality for `P_n(a*E)`. If E is an allowed outside coset, the same formula
applies; when E is the full outside union `X \ A`, `a*E=E` and the global
outside-source version is

```
|P_n(X \ A)| > 324.
```

If the correction itself is chosen from a set B rather than fixed, the exact
quantifiers are `exists a in B, exists x in E` with the displayed outside
condition. A large union
`|union_(a in B) P_n(a*E)| > 324` proves only that some pair works; it does
not prove the result for every a in B.

Thus the one-level result is valid for all fixed arithmetic corrections only
because the allowed source is the entire outside set. It cannot be applied
to a proper prefix fibre by replacing that fibre with X.

## 3. Why global image sizes do not give compatible paths

At depth j let `T_j` be the finite set of actual valid paths, with reduction
maps between levels. A global inequality

```
|P_n(X_j)| > |A_j|
```

can produce an outside roof at level j (assuming `A_j <= X_j` and the
power operation is the one being used). It does not say that the roof is the
extension of any already retained prefix. For example, two reduction fibres
may exist above two prefixes: one fibre can have more than 324 distinct
power outputs, while the fibre above the other prefix has all its outputs in
A or has no valid typed source. The global image inequality still holds,
but the latter prefix has no child.

The exact sufficient relative condition is as follows. For each valid prefix
`P in T_j`, let `Alpha(P)` be the finite set of compatible arithmetic
prefixes allowed by the moving-root construction. For `alpha in Alpha(P)`
let `F(P,alpha)` be the set of next-level sources that:

* reduce to P with the actual marked reduction;
* form a typed loop with the arithmetic prefix alpha; and
* pass all non-outside gates that are required before the power operation.

Let `Y(P,alpha)` be the set of distinct powered outputs

```
Y(P,alpha) = { (alpha*x)^n : x in F(P,alpha) }
```

after retaining only outputs whose powered prefix is an actual valid
extension of P and which pass all typed gates other than the final
outside-A test. Distinct outputs, not source multiplicity, must be counted.
Then a purely cardinality sufficient condition for one child per prefix is

```
for every P in T_j,
    there exists alpha in Alpha(P) such that
        |Y(P,alpha)| > |A_(j+1)|.
```

With the authenticated scalar order at every relevant level this threshold
is 324. The exact, stronger-than-counting condition is

```
Y(P,alpha) \ A_(j+1) is nonempty.
```

The latter requires an authenticated membership operation, while the strict
image-size inequality avoids arithmetic row labels. If alpha is fixed by an
external strategy rather than chosen, replace `exists alpha` by that fixed
alpha (or require the inequality for every required alpha).

Under this relative condition, actual reduction maps, prefix stability, and
finite path sets, every retained prefix has a child. Merely having a global
image-size inequality at each depth gives unrelated terminal witnesses and
does not establish nonempty compatible path sets. This is exactly the
prefix issue recorded in
`sol/luna_reply_157ad_variable_root_power.md` (SHA-256
`1AFFCD4631AA691CA2A0D889DD863443C1A700C4AA92C7C845D313735542CC53`).

The moving operation also uses a compatible arithmetic prefix, not just a
roof element. For a prefix `(a_0,...,a_j)` and source prefix
`(x_0,...,x_j)`, every product must be a loop at its object and reductions
must carry `a_(i+1)*x_(i+1)` to `a_i*x_i`. Powering must commute with these
reductions and then replay all settled conditions. A roof-only image count
does not establish these facts.

## 4. Interaction with the moving norm

For an additive chief module V over F_p and finite-order action T, define

```
S_n(T) = 1 + T + ... + T^(n-1).
```

For a crossed class beta, the exact power law is

```
beta(y^n) = S_n(T_y) beta(y).
```

If `d=ord(T)` and T is in `GL(V/F_p)`, the universal component exponent
`p*d` satisfies `S_(p*d)(T)=0`. For a finite direct sum of authenticated
linear components `(V_i,T_i)` over characteristics p_i, one common exponent
that kills all of those linear components is any multiple of

```
L = lcm_i(p_i * ord(T_i)).
```

This is a universal exponent for that typed direct-sum obstruction only when
the full obstruction is genuinely represented by those components and the
crossed-cocycle law is valid on the full typed quotient. An exponent
`p_i*ord(T_i)` chosen for one component says nothing about another component;
it is not a reset of the joint A.18 class.

The identity also does not prove that `y^n` remains outside A. In the normal
index-three case, outside-ness of a quotient element is preserved exactly
when 3 does not divide n. In the nonnormal index-three case, the S3 coset
action gives different conditions for a 3-cycle and a moving transposition.
These are only quotient tests, not full membership or obstruction tests.

The following conditions remain before an exact norm edge can be called a
valid B4 path edge:

1. X, A, the marked finite object, and the multiplication/power convention
   must be authenticated; A must be the actual arithmetic image, not merely
   a 324-element guessed set.
2. The chosen arithmetic prefix and source prefix must satisfy source/target,
   loop, reduction, marking, and representative-independence conditions.
3. All five A.18 cofaces must be present with the literal pentagon derivative,
   both hexagon residuals, correction/gauge cells, and their relation
   syzygies. The full typed complex is not replaced by a single residual.
4. The full additive crossed class must be in the stated module. Its action,
   characteristic, Jordan/nonsemisimple terms, and exact norm must be checked.
   For nonabelian chief factors or nonlinear S^t factors there is no linear
   S_n shortcut; the ordered nonlinear correction must be replayed.
5. The powered candidate must remain outside A and must retain charming,
   heart, onto, source/target, marked, and all already-settled conditions.
6. The edge must be attached to the current prefix and all future chief
   labels, not just to a roof table.
7. Each level must have finite actual path sets, total prefix reductions,
   prefix-stable validity, and a nonempty compatible child over every
   retained prefix. Konig compactness then applies to the actual tree.
8. For a profinite B4-B conclusion, the finite-index objects and reductions
   must be typed, isolated, functorial, and cofinal in the full refinement
   poset. A pure-power or selected-prime chain is not automatically cofinal.
9. Any use of a normal C3 quotient, a nonnormal S3 action, or a core must be
   independently authenticated. Index three alone does not choose normality
   or a quotient action.
10. The arithmetic-to-profinite/common-field comparison and all transition
    surjectivity needed to pass from finite paths to the intended GT object
    must be proved. A finite power scan cannot supply that bridge.

These are the same limitations identified by
`sol/luna_reply_157y_moving_power_norm.md` (SHA-256
`1C47C09303E965245FD71F144D6E7918CE4CB0E9148F11E0AF2FAFF7C24D0B97`).

## 5. Label-free receipt and decision rule

A checked power receipt can make the one-level inference without exporting
arithmetic row labels. It must bind the multiplication table, operation
convention, identity, source object, and the authenticated scalar orders.
The minimum global fields are:

```text
schema = d972-power-escape/v1
depth, object_digest, multiplication_digest
convention = left_power (or explicitly right_power)
X_order = 972
A_order = 324
outside_source_order = 648
n
power_image_size_X = |P_n(X)|
power_image_digest_X
power_image_size_outside = |P_n(X \ A)|
power_image_digest_outside
```

The checker must independently recompute `P_n` from the checked table. It
must not accept a producer assertion of an image size without replaying the
power map. The label-free global rule is:

```text
if X_order=972, A_order=324, and power_image_size_X > 324:
    GLOBAL_ROOT_ESCAPE_PASS
    (for every fixed a in A, an outside x exists with (a*x)^n outside A)
else:
    GLOBAL_ROOT_ESCAPE_UNKNOWN
```

The outside-source count 648 is forced by the scalar orders, but the outside
power-image count is not forced and must be emitted. If it exceeds 324 it is
a direct restricted-source pass; if it does not, no negative conclusion
follows from cardinality alone.

For the path construction, the same receipt must additionally emit one exact
record for every retained prefix and every correction choice required by the
strategy. Prefixes and corrections may be represented by authenticated
structural digests, not arithmetic row labels:

```text
prefix_digest
correction_prefix_digest
source_fibre_size = |F(P,alpha)|
powered_image_size = |Y(P,alpha)|
powered_image_digest
valid_extension_count
reduction_fibre_digest
typed_gate_digest
```

The independent checker applies the relative rule
`powered_image_size > A_order` for at least one correction per retained
prefix. It must also verify that the counted outputs are distinct, are in
the correct reduction fibre, and pass the typed gates. A receipt containing
only global `power_image_size_X` cannot pass the prefix gate.

The next GHA run should therefore emit, for every requested exponent and
depth:

* exact `|P_n(X_j)|`, `|P_n(A_j)|`, and `|P_n(X_j \ A_j)|` where the latter
  source is available;
* exact source and distinct-output image sizes for every required
  `(prefix, correction)` fibre;
* the number of valid powered extensions after reduction and all non-outside
  gates;
* a digest of each sorted output set and the complete multiplication/power
  receipt, including square/cube maps and the folded exponent if those maps
  are used;
* explicit norm-zero counts by typed chief component and a joint full-class
  gate, rather than a single component count; and
* finite path-level nonemptiness and prefix-child counts, not just a count of
  unrelated terminal roots.

The current power-spectrum audit is not an authenticated source of these
numbers. The v2 independent audit is `BLOCKER` (SHA-256 of
`sol/luna_reply_157ai_power_spectrum_v2_independent_audit.md`:
`0180AD1D59E7AACE010748EAD7F2F2834E7A5AA527BFF189CF241EB8CC879FBB`), citing
workflow preemption and an unchecked descent premise. The earlier audit
also required explicit square/cube/exponent fields before downstream use;
see `sol/luna_reply_157x_power_spectrum_audit.md` (SHA-256
`EAA089E24192EA05F21A10799FBD3E2325A1B320BBA88520C9476C043127FB68`).

## 6. Scope and final ruling

The global lemma proves a useful existential roof escape from the scalar
orders alone. The moving-root construction needs the relative/fibrewise
inequality, an actual compatible prefix edge, and the full typed norm and
A.18 replay. Even if every finite depth supplied such edges, the profinite
claim additionally needs the finite-prefix and cofinality hypotheses above.

Only this reply file was written. No existing artifact was modified.

BYPASS_INVALID
