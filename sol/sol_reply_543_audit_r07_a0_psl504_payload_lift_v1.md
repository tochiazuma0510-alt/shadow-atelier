# Task 543 — Sol(max) independent audit of the PSL504 payload lift

## 1. Scope, pins, and receipt

I read all seven prescribed inputs in full and treated the frozen premise as
the already cross-checked **PSL504 floor MEMBER** result, not as A0 MEMBER.
The Task539 capture is present and matches exactly:

~~~text
path    C:\Users\81905\AppData\Local\Temp\task539_psl504_producer_stdout.json
bytes   3,799,820
sha256  0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2
terminal PSL504_FLOOR_MEMBER
~~~

The three Task541 artifacts after the bounded reruns are:

| artifact | bytes | SHA-256 |
|---|---:|---|
| search/d972_r07_a0_psl504_member_payload_lift_v2.py | 9,322 | d7a93f32c56c89eb57c047277693bbbef4c6e5d857ff4f0f3b875c0d32e08a00 |
| search/check_d972_r07_a0_psl504_member_payload_lift_v2.py | 6,675 | 953363957744a69108bfb983d727d49ed6c5d213e76839f299aa72a27b2d3e01 |
| search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json | 9,701 | 29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2 |

The exact byte count and SHA-256 of this reply are necessarily measured only
after its last byte is written; I supplied that immutable receipt in the
completion notification rather than inserting a self-changing digest here.
This reply is the only worktree file I wrote. No git, GHA, es7ops, or closure
rerun was used.

## 2. Positive literal payload

### F1. DAG coefficient trace — PASS

My temporary auditor parsed the capture independently and obtained:

~~~text
member_coefficients nonzero       269
image_expressions                 407
basis_expressions                 505
retained roots after F3 combining 278
literal raw-path terms            553
coefficients 1 / 2                263 / 290
~~~

Every member, image, and basis-edge coefficient is in {1,2}. Products and
sums were reduced modulo 3 at each layer, zeros were removed, and duplicate
(seed, actor_path) keys were combined. The independently flattened list is
byte-for-byte the certificate list under compact JSON serialization, with:

~~~text
literal_term_digest 1b21f56f2309793719a9b004df1b1a7b157bac413ede22edb5adc39b6b2ba142
maximum actor-path length 3
~~~

Thus the payload is not an existence-only echelon vector: it contains
replayable seed indices, words, and coefficients.

### F2. Actor convention — mathematical PASS, producer gate incomplete

The producer checks 44 seeds under each of the four one-letter actors
(176 checks). This is a valid one-step equivariance check, but it is not the
Task541-requested check “for every retained term” and by itself does not
exercise the ordering of paths of length two or three.

I separately checked all 553 retained terms. For each word d, I compared the
six occurrence-wise transport of the base seed row by the evaluated
occurrence images of d against a fresh Fox row of the literal word
d r_i d^-1. All 553 agree. Replaying the full payload with prepended actors
equals the target; deliberately using appended actors does not. The prepend
choice is therefore non-vacuously fixed.

### F3. “Canonical” qualification — REPAIR REQUIRED

The certificate is sorted and combined canonically as a list of **raw DAG
paths**, but it is not canonical as a list of words in the free group:
163 of the 553 conjugator paths contain an adjacent inverse cancellation.
Free-reducing the conjugators and then combining equal
(seed, reduced_word) keys modulo 3 leaves 388 terms.

This does not change the represented literal correction, the PSL replay, or
the Q0 residual. It does mean that the unqualified Task541 claims
“canonical literal terms” and “combine equal literal terms” are too strong.
A repair should either free-reduce before the final merge and regenerate the
literal digest, or explicitly version and describe the format as canonical
raw-DAG-path encoding.

### F4. Independent PSL504 replay — PASS

I rebuilt the six substitutions, left Fox derivatives, PB3 normal map,
fixed g760 prefixes, signs, target, and each literal conjugate. Unlike the
two repository scripts' PSL path, my check keyed coordinates directly by
permutation tuples rather than by their common enumerated element indices.
The 553-term aggregate equals the exact PSL504 target. This also breaks the
shared group-enumeration-order risk for the present data.

### F5. Normalised exponent — PASS in data, absent from checker

For every term I used the exponent pair of its **base relator**, multiplied
by that term's coefficient, divided each exponent by 18 before reducing
modulo 3, and summed. Conjugation contributes zero. The result is exactly
(0,0).

The producer performs this calculation correctly. The independent checker
does not calculate or assert it at all; it also does not compare the
certificate's literal_normalized_exponent_pair. This is load-bearing for
the legality of the compact correction, although the present value is
independently sound.

## 3. Full-Q0 residual

### F6. Q0 identities and residual — PASS in data

Using the pinned degree-36 marking directly, without enumerating Q0, I
obtained:

~~~text
44 seeds x 6 occurrences identity checks       264 / 264
553 literal terms x 6 occurrences checks     3,318 / 3,318
T_res convention                       T_Q0 - A_g^Q0(z0)
residual support                               82,965
residual coefficient distribution       1: 40,794; 2: 42,171
residual SHA-256 922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa
projection support on first 9 points                 0
~~~

The sign is forced by, and agrees with, the already solved PSL equation.
The residual encoding uses the unique key
(block, component, degree-36 permutation) plus its nonzero F3 value.
Lexicographic sorting of those keys is injective and reproducible. Its
literal projection to the first nine points cancels; no further quotient is
being used.

The checker rebuilds the full-Q0 substitutions, prefixes, signs, normal map,
target, residual, encoding, digest, and first-nine-point projection rather
than copying a coordinate body. However, it does **not** perform the seed or
literal Q0 identity checks. Those checks are semantic prerequisites for
treating the Fox rows as the claimed compact correction, so their absence is
a real checker defect, not merely missing telemetry. My independent
264+3,318 checks establish that the current payload nevertheless passes them.

### F7. PB3 boundary identities — mathematics PASS, checker gate FAIL

The checker comment calls lines 79--81 a PB3 normal-map gate, but both
assertions are only the same equality abc=1. Neither PB3 relator is
differentiated and no relation boundary is passed through the normal map.
The reported pb3_gate: PASS is therefore not produced by the claimed gate.

I checked the two actual relators:

~~~text
a^-1 b a b c b^-1 c^-1 b^-1
a^-1 c a b c^-1 b^-1
~~~

After substituting c=b^-1 a^-1, both endpoints free-reduce to 1. For each
left Fox boundary (D_a,D_b,D_c), the coarse normal image

\[
  (D_b-D_a a,\;D_c-D_a ab,\;\operatorname{aug}D_a)
\]

reduces exactly to (0,0,0) in the group ring. Equivariance then kills every
Q0 translate. Thus the hard-coded normal formula is mathematically valid,
but a repaired checker must derive and assert these two identities instead
of relabelling abc=1.

### F8. Independence and mutation audit — REPAIR REQUIRED

There is no producer import or shared helper module. Nevertheless, many
group, word, Fox, normal-map, aggregation, enumeration, and serialization
routines are near line-for-line copies. The checker also does not read the
capture or reconstruct the DAG provenance. Its frozen-input check compares
files with hashes supplied by the certificate rather than with hard-coded
expected pins, and it does not validate the schema, capture length/hash,
core terminal/counts, Task537 verdict, term count/maximal length/normalised
pair, residual distribution/status, or false downstream flags.

Most importantly, mutate_ok does not submit a mutated certificate to main or
any common validation routine. Static control-flow tracing gives:

| mutation | would the actual checker reject it? | reason |
|---|---|---|
| literal coefficient | yes | stale literal digest fails |
| actor/conjugator letter | yes | stale literal digest fails |
| top-level capture_sha256 | **no** | main never reads it |
| residual digest | yes | recomputed digest assertion fails |
| added top-level terminal | **no** | main never reads it |
| downstream flags.A0=true | **no** | main never reads flags |

So the reported six green booleans are mutation-difference canaries, not six
rejection tests; only 3/6 reach genuine rejection gates. This is
load-bearing for the claim that the certificate is fail-closed, though it
does not change the current literal or residual values.

A bounded versioned repair should:

1. make a single checker validation path accept an arbitrary in-memory
   certificate and run each mutation through it;
2. pin and validate the capture, schema/core terminal, Task537 premise, all
   false flags, and the derived counts;
3. independently recompute the Q0 identity tests and normalised exponent;
4. derive the two PB3 boundary normal-map identities; and
5. repair or precisely rename the raw-path canonicalization, then update its
   term receipt.

## 4. Claim boundary and handoff

- **PSL504 MEMBER core:** remains cross-checked from Tasks538/539. This audit
  does not reopen it.
- **Literal PSL504 correction:** the current sequence-valued payload is
  mathematically sound and independently replayed here. Its durable
  “canonical/cross-checked checker” packaging needs the repairs above.
- **Full-Q0 order-2916 fibre residual:** genuinely materialised with the
  exact support/digest above; it is a residual problem, not a vanishing or
  MEMBER result.
- **Order-2016, order-54432, and full-Q0 equations:** still open.
- **A0, COMMON, compatible lift, fake, Ihara:** not declared.
- **Lean verification:** not supplied; verified=false.

The current 553-entry payload is safe for the order-2016 Fourier
implementation to consume as literal word sequences, provided that consumer
pins this exact certificate/digest and does not treat the checker's PB3,
mutation, exponent, or Q0-identity status lines as established gates. A
free-reduced 388-term reissue would be preferable for the canonical handoff
but is not mathematically necessary for consumption.

## 5. Commands and bounded execution record

The evidence-producing commands were:

~~~powershell
Get-Content -Raw -LiteralPath sol/sol_task_543_audit_r07_a0_psl504_payload_lift_v1.txt
Get-Content -Raw -LiteralPath sol/luna_task_541_r07_a0_psl504_member_payload_lift_v1.md
Get-Content -Raw -LiteralPath sol/luna_reply_541_r07_a0_psl504_member_payload_lift_v1.md
Get-Content -Raw -LiteralPath sol/sol_reply_539_audit_r07_a0_psl504_member_v1.md
Get-Content -Raw -LiteralPath sol/fable_reply_r07_a0_paper_closure_v2_addendum.md
Get-Content -Raw -LiteralPath search/d972_r07_a0_psl504_member_payload_lift_v2.py
Get-Content -Raw -LiteralPath search/check_d972_r07_a0_psl504_member_payload_lift_v2.py
Get-Content -Raw -LiteralPath search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json
python -u search/d972_r07_a0_psl504_member_payload_lift_v2.py
python -u search/check_d972_r07_a0_psl504_member_payload_lift_v2.py
node -e "<inline exact free-word/Fox/PB3-normal-map check>"
python -u C:\Users\81905\AppData\Local\Temp\task543_independent_payload_audit.py
Get-Item ... | Get-FileHash -Algorithm SHA256
~~~

The supplied producer and checker were each run twice sequentially while
recovering complete captured output. The final clean producer run exited 0
in 42.504 s; the following checker exited 0 in 26.742 s (the earlier checker
run exited 0 in 27.212 s). The temporary independent audit's first run
stopped on my too-strong assumption that every stored path was already
free-reduced; that exposed F3. After recording raw-path versus free-word
canonicality, subsequent runs exited 0 in about 29--30 s, including the final
all-coefficient and all-553 actor checks.

For completeness, diagnostic-only commands also used were targeted
Get-Content line dumps, rg -n/rg --files, Test-Path, and PowerShell JSON field
inspection. One guessed capture path, one malformed PowerShell pipeline, one
malformed dialogue-heading inspection, one Windows-glob rg, and one inline
python -c quoting attempt failed and contributed no evidence. No failure was
suppressed in reaching the findings above.

PSL504_PAYLOAD_LIFT_PASS_AFTER_REPAIR
