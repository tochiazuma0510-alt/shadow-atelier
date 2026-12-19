# 157at audit — (C_2^6) action and norm profile

## Verdict

The Phase-2b binding is sufficient for the (V=C_2^6) profile.  The
proposed short set is not confirmed: the exact operator-annihilating set is

\[
  \{2,3,4,6,9,12\}.
\]

The missing proposed order is (6), and (7) does not occur.  The universal
fallbacks observed from (2\operatorname{ord}(T)) are
\({2,4,6,12,18\}\), so the proposed fallback list has an unnecessary 14 and
omits 12.

## Receipt binding and independent reconstruction

The source receipt is
`search/certs/d972_phase2b_nonsplit_v1_20260813.json`, with checker receipt
`search/certs/d972_phase2b_nonsplit_v1_check_20260813.json`.  Both receipts
report all checks true.  I independently re-read every source input hash;
the five entries in `input_sha256` all exist and match, including the pinned
GAP library byte digest.  The gate receipt and gate-check receipt also both
report all checks true.

The independent reconstruction used only JSON arrays and standard-library
tuple permutations (no producer import, SymPy, GAP, or full scan):

1. `E=closure(a,b)` has order 32256, and
   `V=closure(u,v,w,x,y,z)` has order 64.  The six generators are commuting
   involutions, (V\leq E), and conjugation by the marked generators keeps
   (V) invariant.
2. A synchronized Cayley map from the selected (X,Y) to the independently
   rebuilt canonical (PSL(2,8)) action has domain size 32256, image size 504,
   and kernel size 64.  The resulting ((m,p\text{-index})) set is exactly
   the receipt's 54 `reduced_keys_m_pindex` entries.
3. A positive (X,Y)-word was retained for every element of (E).  The
   lexicographically first independent six-element basis of (V), relative
   to the receipt order (u,v,w,x,y,z), has coordinate masks
   `(8,24,48,14,25,50)`.  Thus all 64 kernel elements receive a lossless
   six-bit coordinate.
4. For each receipt row ((m,f\text{-index})), I evaluated the retained word
   for each basis vector at
   
   \[
     X' = X^{2m+1},\qquad
     Y' = fY^{2m+1}f^{-1}.
   \]
   The displayed order is intentional: the Phase-2b `abstract_prod` /
   checker `paper_product` reverses its input tuple, so its stored
   `(inverse(f),Y^u,f)` is (fY^uf^{-1}) under the tuple composition
   convention.  Every image is in (V), producing 432 valid (6\times6)
   (\mathbf F_2)-operators.

This independently reproduces the producer/checker conventions at
`search/check_d972_phase2b_nonsplit_v1.py:50-109,343-371,477-520`; the
checker’s synchronized automorphism gate is at lines 504 and 554-555, and
the source-to-target reduction is at lines 520 and 559-560.

## Exact operator profile

The table gives distinct operators and the number of settled source rows
(every operator occurs on eight rows).  `ker((T+I)^k)` for (k=1,ldots,6)
is the reported Jordan/unipotent data; the integer is the low-to-high-bit
encoding of the monic minimal polynomial over (mathbf F_2).

| minimal polynomial (integer) | order | fixed dimension | kernel profile | least (n:S_n=0) | # operators | # rows |
|---|---:|---:|---|---:|---:|---:|
| (x+1) (3) | 1 | 6 | `(6,6,6,6,6,6)` | 2 | 1 | 8 |
| (x^2+1) (5) | 2 | 3 | `(3,6,6,6,6,6)` | 4 | 9 | 72 |
| (x^2+x+1) (7) | 3 | 0 | `(0,0,0,0,0,0)` | 3 | 2 | 16 |
| (x^3+1) (9) | 3 | 2 | `(2,2,2,2,2,2)` | 6 | 6 | 48 |
| (x^6+1) (65) | 6 | 1 | `(1,2,2,2,2,2)` | 12 | 18 | 144 |
| (x^6+x^3+1) (73) | 9 | 0 | `(0,0,0,0,0,0)` | 9 | 18 | 144 |

Raw integer histograms (first is over distinct (T), second over all 432
rows) are:

```text
operator order:       {1:1, 2:9, 3:8, 6:18, 9:18}
operator order rows:   {1:8, 2:72, 3:64, 6:144, 9:144}
fixed-space dimension:  {0:20, 1:18, 2:6, 3:9, 6:1}
fixed-space rows:      {0:160, 1:144, 2:48, 3:72, 6:8}
minimal polynomial:    {3:1, 5:9, 7:2, 9:6, 65:18, 73:18}
minimal polynomial rows:{3:8, 5:72, 7:16, 9:48, 65:144, 73:144}
least annihilator n:   {2:1, 3:2, 4:9, 6:6, 9:18, 12:18}
least annihilator rows: {2:8, 3:16, 4:72, 6:48, 9:144, 12:144}
```

The canonical profile summary (including the above histograms and the
D972 fibre counts below), serialized with sorted keys and compact JSON, has
digest
`898c4f1332ecd2e59eaada9113b393f58ae2ecd9457364ec968b86f07e24c88f`.

## Nonzero norms with kernel

The universal identity (S_{2r}(T)=0), (r=\operatorname{ord}(T)), was
checked for every distinct operator.  The following are the large-kernel
cases (rank is on the six-dimensional (V)); the threshold for “large” here
is kernel dimension at least four:

| class | nonzero (S_n) | kernel dimension / rank | # operators / rows |
|---|---|---:|---:|
| order 3, (x^3+1) | (S_3) | 4 / 2 | 6 / 48 |
| order 6, (x^6+1) | (S_6) | 5 / 1 | 18 / 144 |

There is also a proper but smaller kernel for the order-2 class:
(S_2\neq0) has kernel dimension 3 and rank 3 (9 operators, 72 rows).
For completeness, the other nonzero-kernel positions before the first
operator annihilator are: (x^3+1) has (S_2) of nullity 2 and (S_4) of
nullity 2; (x^6+1) has nullities 1,2,2,5,2,2,1 at
(n=2,3,4,6,8,9,10), respectively.  Thus a particular obstruction vector
can die at an exponent strictly smaller than the operator-annihilating one.

## 54 target keys and the D972 artifact

The 432 rows partition as exactly 54 target keys, with exactly eight (E)
lifts per key.  Cross-tabulation gives one and only one (V)-operator per
target key, and all 54 operators are distinct.  Therefore multiple (E)
lifts of one target key do **not** induce different (V)-operators; they
repeat the same operator eight times.

The D972 artifact
`search/certs/d972_b4_word_key_artifact_v1_20260816.json` is independently
bound by its file digest and its recorded canonical-row, target-key, and
tuple digests.  Its p9 convention is permutation-isomorphic to the
Phase-2b canonical (PSL(2,8)) action; an independent synchronized Cayley
map supplies that relabeling.  Under this map:

* each of the 54 Phase-2b ((m,p)) target keys matches exactly 9 D972 rows
  at the same (m), hence 486 rows in total;
* allowing the paired (m+9) roof index matches exactly 18 rows per target
  key, hence all 972 rows.

This is lossless at the 54-key projection and identifies the exact D972
fibres.  It is not a claim that an (E)-lift determines an individual roof
row: the remaining D972 (G_9)-block coordinates are a genuine fibre not
present in the Phase-2b (E\to PSL(2,8)) receipt.

## What transfers to a five-coface subquotient

This audit establishes a structural profile for the normal irreducible
kernel (V\triangleleft E); it does not establish that the future A.18
five-coface obstruction quotient is (V).  If that quotient is an
(E)-stable subquotient of (V), the induced operator is a restriction or
quotient of the displayed operator: its order and minimal annihilator can
drop, fixed-space/kernel dimensions can change, and some candidate
obstruction vectors can disappear.  The parent operator identity
(S_{2\operatorname{ord}(T)}=0) remains a safe fallback after passage to a
subquotient, but the exact short list must be recomputed there.  If the
five-coface obstruction has zero image in (V), this profile supplies no
obstruction at all.  No claim about the full A.18 quotient or a B4 lift is
made here.

## Digests and reproduction

```text
producer  d972_phase2b_nonsplit_v1.py:       6d6f77c1d2a6af82098915cf33c48db659e06d9314fc2f2d33ab8460cbf84884
source receipt:                              648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9
checker  check_d972_phase2b_nonsplit_v1.py: ea34d20e6dd9a3db71e3fde4f068c2cfadab4d5416d0a4fcf63063ae71ba9d2b
check receipt:                               90db0fc500eb44bd905059d7a00ebdf4920c8c9890ed151d773141456fd059bb
gate producer:                               fdbb4dcadef7a3f3aaea8182bec0daca3cfceee1f545035ab70f6c077d1f7c43
gate check:                                  123ee710fcafc3557af834e506e5ec974cf2d28e7224af9bb30bba0d5a466c8f
D972 word artifact:                          564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
D972 canonical rows:                         283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
D972 target digest:                           9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
D972 tuple digest:                            32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
```

Reproduction uses no GAP and no producer import:

```powershell
python -B search/check_d972_phase2b_nonsplit_v1.py `
  --input search/certs/d972_phase2b_nonsplit_v1_20260813.json `
  --output $env:TEMP\d972_phase2b_nonsplit_recheck.json
```

For the profile itself, the bounded standard-library pass is: load the
receipt arrays; close (E) and (V); build the synchronized (E\to P) map;
store one (X,Y)-word per (E)-element; evaluate the six canonical basis
words at each of the 432 ((X',Y')) pairs; then enumerate the 64 vectors and
the matrices (I,T,\ldots,T^{2\operatorname{ord}(T)}).  The assertions are
`|E|=32256`, `|V|=64`, quotient kernel `=64`, source rows `=432`, target keys
`=54`, distinct operators `=54`, eight rows per operator, and
`S_(2*ord(T))=0` for every operator.  The independent D972 comparison loads
the 972 artifact rows, applies the synchronized p9 relabeling, and asserts
the 54 fibres have sizes 9 (same (m)) and 18 (including (m+9)).

`C2SIX_SHORT_NORM_PROFILE_REVISED: {2,3,4,6,9,12}`
