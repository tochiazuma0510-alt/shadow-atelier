# Task 820 — Sol(max) hostile audit of the exact `g760` carrier binding

## Audit verdict

The narrow finite-carrier statement **passes**.  The exact 760-letter word
with SHA-256
`518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d`
evaluates, in the frozen marked right-update evaluator, to

\[
 (m;G_{36};C_3;PSL(2,8))
 =\bigl(0;((4,0),(32,0),(0,0));0;1\bigr).
\]

Reduction of the rotation coordinates modulo 9 gives
`[[4,0],[5,0],[0,0]]`, hence exactly the key at zero-based row 36,

```text
[0,[[4,0],[5,0],[0,0]],[1,2,3,4,5,6,7,8,9]]
```

with key SHA-256
`3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac`
and frozen full-row SHA-256
`31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8`.
The author-separated ordinary receipt names precisely this raw coordinate
`R07`.  This portion is **cross-checked**, not Lean-verified.

The requested literal return binding does **not** pass because it does not
yet exist.  No inspected artifact binds these same 760 letters to an exact
registered `Return(G)` word/DAG, a `DeltaG` word/DAG, their returned leaf,
digests, or the structural tags required by v521.  V77 proves the relevant
group-level implication under its return/naturality hypotheses; it does not
serialize those constructors.  That literal portion remains **OPEN**.

The task names
`sol/proof_r07_actual_initial_whole_point_v521.md`, which is absent.  The
actual commissioned v521 file, also used by Task 816, is
`sol/proof_r07_actual_initial_whole_point_return_factorization_v521.md`
(SHA-256
`b9207afc3381102549bb177b74338cd1d3c8131f8e446f610ff07f8106e9cdfa`).
I made no broader substitution.

The byte-level source pins used in this audit are:

| file | bytes | SHA-256 |
|---|---:|---|
| `sol/sol_task_820_audit_g760_r07_row36_carrier_binding.txt` | 3,128 | `6c895c3edb00a00815e0045d7c813ad69980bd877a54c50e68023b5418c4210f` |
| `scratchpad/a0_paper_words_v1.json` | 115,928 | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |
| `search/d972_r07_616_to_760_commutator_affine_rhs_v3.py` | 39,385 | `db945914f2ed84329ca296e03732c6c4a16035f5181cecb683d12bdfca1f6377` |
| `search/check_d972_r07_616_to_760_commutator_affine_rhs_v3.py` | 33,409 | `f8c7fc7f5b5bbfffa0cf147a59313981c5a4b2c6c00504a9f773029097fdde5f` |
| `search/certs/d972_r07_616_to_760_commutator_affine_rhs_preflight_v3_20260826.json` | 184,890 | `55752b6c1a748fb0b25a86d6fc1a0381a82b203112568b0b1963c5665cef0408` |
| `crosscheck/check_d972_r07_p23_joint_literal_v1.py` | 32,201 | `56f479bbb17b0a7aa756ce79ce02dcccab5236b67ea85f90a90830f97e389bc2` |
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176,474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `crosscheck/check_d972_rung_ordinary_idx3_checker_v1.py` | 61,172 | `f1d6308b1482640f1b2e88c81dc571ad103909b18b2099e5ec450bf13741f50c` |
| `crosscheck/verdicts/d972_rung_ordinary_idx3_crosscheck_v1_20260824.json` | 9,423 | `b95e3f6a8a3a40149b7c4299412078f374cbeb653074e5314b83f6606e7fd0cf` |
| `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md` | 8,840 | `071ebf16618da195219024fdd7e388460deb62fd06f606a73705131f38465493` |
| `sol/luna_reply_162_r07_760_commutator_affine_rhs_v3.md` | 8,833 | `70ebb7bf433fafd77dc828efe5f71b9dd6dc982e7682a4c6397695b6a2e6bcf5` |
| `sol/proof_r07_return_midpoint_psl_cycle_onto_v77.md` | 26,639 | `cbf137f6449c8e7a0cf6d0bd47f75ffd45563110176dcf78c8723a8f9e65b8ab` |
| `sol/luna_reply_162_return_a18_type_v1.md` | 6,369 | `55cc09cd840109dfde348c2c6ce9de99460e43e082ac47aa9c8e03b3bb2324f2` |
| `sol/proof_r07_actual_initial_whole_point_return_factorization_v521.md` | 7,821 | `b9207afc3381102549bb177b74338cd1d3c8131f8e446f610ff07f8106e9cdfa` |
| `sol/sol_reply_816_audit_r07_actual_initial_whole_point_v521.md` | 13,480 | `6aaf079cc99b835aa9930f7bbbc886eced57aa934baea20fa870d63881a35dfc` |

## 1. Exact signed word and canonical digest

The authoritative literal is JSON pointer `/g760` in
`scratchpad/a0_paper_words_v1.json`.  The whole file is 115,928 bytes and has
SHA-256
`90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893`.
The signed alphabet is

```text
 1 = x,  -1 = x^-1,  2 = y,  -2 = y^-1.
```

For avoidance of any pointer ambiguity, the exact array is reproduced below.
Line breaks are display whitespace only.

```json
[1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,
-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,
1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,
1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,
2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,
1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,
1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,
-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,
1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,
-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,
-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,
1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,
1,2,2,2,1,1,-2,1,1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,
2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-1,2,2,1,2,2,2,1,1,-2,1,
1,2,1,1,-2,-2,-1,-1,-2,-1,-2,-2,1,-2,-2,-1,-2,-2,-1,-2,-1,-1,2,2,1,1,-2,1,1,-2,1,1,2,1,1,-2,1,1,2,1,
1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,
2,2,2,2,2,2,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,
-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,
-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
```

The hash convention used by both the frozen producer and this replay is

```python
json.dumps(word, sort_keys=True, separators=(",", ":"),
           ensure_ascii=True).encode("ascii")
```

followed by SHA-256.  Thus the hashed word is a compact JSON array, with no
BOM and no terminal LF; it has exactly 1,901 bytes.  `sort_keys=True` is
vacuous for an array but is retained to state the repository convention
exactly.

Direct recomputation gives:

- length `760`;
- counts `1:226`, `-1:226`, `2:154`, `-2:154`;
- exponent sums `(exp_x,exp_y)=(0,0)`;
- no adjacent free cancellation;
- canonical SHA-256
  `518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d`.

The independent ancestry check also agrees with the stated construction

```text
r = x^108 y^-36
g = red(f * r^-1) = red(f * y^36 * x^-108),
```

where `len(f)=616`,
`sha256(f)=3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90`,
and
`sha256(r)=0f32b143b1ab5bb00c9d95b50e8a5a7b1fabc98842d7b54bad636f851f1898ab`.
The reconstructed word equals both `/g760` and preflight field
`/base/signed_word`, letter for letter.  Status: **cross-checked**.

## 2. Marked evaluator, order, and row-owner decision

The frozen marked evaluator is concretely pinned in
`crosscheck/check_d972_r07_p23_joint_literal_v1.py`:

- `X36=((1,0),(0,1),(0,1))`,
  `Y36=((1,1),(1,0),(1,1))` (lines 112--115);
- in each `D36` factor,
  `(a,e)*(b,f)=(a+(-1)^e b mod 36,e+f mod 2)` (lines 426--442);
- `PSL(2,8)` uses `GF(8)=F2[t]/(t^3+t+1)`, the pinned `S,T`, and
  `X_PSL=sigma1^2`, `Y_PSL=sigma2^2` (lines 445--490);
- signed letters are consumed in displayed order and update
  `result=mul(result,factor)` (lines 384--390).

The author-separated ordinary checker adds the selected normal-`C3` mark
`x=y=a^2` and uses the same explicit right-update order
(`crosscheck/check_d972_rung_ordinary_idx3_checker_v1.py`, lines 546--588).
Consequently exponent sums zero give `C3=0`.

I replayed these equations directly with Python standard-library code only;
the replay imports no repository producer/checker/helper module.  It gives

```text
G36       = [[4,0],[32,0],[0,0]]
C3        = 0
PSL(2,8)  = [[1,0],[0,1]] = identity
```

The quotient map `D36 -> D9` reduces only rotation coordinates modulo 9, so
`32 -> 5`, while reflection bits remain unchanged:

```text
G36 lift:       [[4,0],[32,0],[0,0]]
G9 roof value:  [[4,0],[5,0],[0,0]]
```

These are not interchangeable serializations.  With the registered `m=0`
and identity `PSL` permutation, the reduced value equals
`search/certs/d972_b4_word_key_artifact_v1_20260816.json#/rows/36/1`
literally.  The artifact has SHA-256
`564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`.

The ordinary independent verdict
`crosscheck/verdicts/d972_rung_ordinary_idx3_crosscheck_v1_20260824.json`
(SHA-256
`b95e3f6a8a3a40149b7c4299412078f374cbeb653074e5314b83f6606e7fd0cf`)
binds this finer coordinate at
`/semantic_replay/claim_cover_and_predicates/witnesses/0` to:

```text
raw_id          R07
m_mod_36        0
g36             [[4,0],[32,0],[0,0]]
c3_exp          0
raw_row_sha256  eb89776d7f5f5551de12410adc176e96825aa130b47afa6df815797859ead440
```

The identity PSL coordinate is part of the receipt's frozen joint fibre.
Thus the direct value decides `R07`, not merely “some lift above row 36.”

Three different literal words must not be conflated:

1. the present `g760`, SHA `518f...2b4d`;
2. the 20-letter representative stored in frozen artifact row 36, SHA
   `b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d`;
3. the ordinary receipt's short `R07` section word, SHA
   `6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00`.

They are not equal as free words.  The first is bound to `R07` here by its
direct marked evaluation, not by silently replacing it with either short
representative.

There is one important hostile-order caveat.  For this particular word,
the deliberately wrong update `result=factor*result` happens to return the
same displayed `G36` value and the same identity PSL value.  Therefore the
endpoint itself is not an order canary.  The convention is pinned by the
evaluator source, and noncommutativity is live:

```text
X36*Y36 = [[2,1],[35,1],[35,0]]
Y36*X36 = [[0,1],[1,1],[1,0]].
```

The ordinary checker contains the corresponding structural `x*y != y*x`
canary.  I do not infer order from the accidental reversal-stability of
`g760`.

Status of the exact `g760 -> R07 -> zero-based row 36` carrier binding:
**cross-checked**.

## 3. What the existing v3 receipt does and does not bind

The preflight receipt
`search/certs/d972_r07_616_to_760_commutator_affine_rhs_preflight_v3_20260826.json`
has SHA-256
`55752b6c1a748fb0b25a86d6fc1a0381a82b203112568b0b1963c5665cef0408`.
Its useful exact fields are:

- `/base/construction`;
- `/base/signed_word`, `/base/length`, `/base/sha256`, and
  `/base/exponent_sums_xy`;
- `/base/parent_616_word`, `/base/parent_616_sha256`;
- `/base/settled_kernel_word_r`,
  `/base/settled_kernel_word_r_sha256`;
- `/joint_settled_identity/*` and
  `/settled_relation_and_current_onto/R07_mark_replayed`.

The last field is only a Boolean.  Inspection of the producing code shows
that it is emitted after the two hexagon and ordered A.18 relation tests; it
is not an embedded exact row-36 value for `g760`.  Also, both the v3 producer
and its checker import
`crosscheck/check_d972_r07_p23_joint_literal_v1.py`, so agreement between
those two files is not independent evidence for the imported evaluator.
The direct replay in this audit supplies the missing independent finite
comparison.

A recursive inspection of the preflight JSON finds no `return` or `DeltaG`
field.  Its `/literal_target_manifest/expression_DAG` concerns the affine
Def. 2.9 target, not `Return(G)` or `DeltaG`.  Neither the raw word file nor
the row artifact contains a return ABI, return owner, returned word, return
DAG, `DeltaG`, returned `DeltaG` leaf, or any digest/tag for those objects.
Accordingly:

- exact base word and its finite carrier: **cross-checked**;
- same literal bound to registered return/`DeltaG`: **OPEN**.

## 4. Exact boundary of v77

V77 Proposition 1.2 uses these hypotheses:

1. `R07` is the unique 3-element over row 36 in the unique Sylow
   3-subgroup `P0` of `G2`;
2. `rho|P0 : P0 -> X^2` is injective;
3. the genuine order-two complex-conjugation point `c2` reduces to the roof
   conjugation point.

It proves

\[
 c_2R07c_2^{-1}=R07^{-1}.
\]

Thus the anti-involution
`R(g)=c2*g^-1*c2^-1` fixes `R07`.  With a finer carrier map `q:G->G2` and a
compatible `c_G`, v77 (1.12) then proves

\[
q(g)=R07\quad\Longrightarrow\quad q(R_G(g))=R07,
\qquad q(g^{-1}R_G(g))=1.
\]

That is the correct abstract reason for v521 (2.2).  At repository evidence
level it is a **candidate paper proof** in this audit: I did not replay the
V60 Sylow/uniqueness inputs and there is no Lean certificate.

It does **not** determine any of the following literal data:

- the registered source-level images of `x,y` under return, or a literal
  source representative/action for `c_G`;
- which noncommutative word/DAG is serialized as `Return(G)`;
- the expanded/freely reduced word and digest of
  `Prod(Inv(G),Return(G))`;
- the literal returned leaf `Return(DeltaG)`;
- source-grade, kernel-owner, normalized, side, boundary/localization, and
  reduction tags for those leaves.

This is not merely an auditor's inference: v521 (2.1) only defines the
abstract nodes, v521 lines 206--219 expressly leave their structural replay
to the eventual base receipt, and
`sol/luna_reply_162_return_a18_type_v1.md` records the actual finite
`REV-A18-TYPED` action/record as `OPEN`.

## 5. Smallest honest missing receipt

One fail-closed, linear-size receipt is sufficient; no orbit enumeration,
membership search, physical-column rebuild, or Schreier transversal is
needed.  A minimally adequate
`G760_RETURN_DELTAG_LITERAL_BINDING/v1` must contain:

1. the exact `/g760` source-file hash, list digest, signed-letter ABI, and
   the marked evaluator hash/order used above;
2. the registered return ABI and owner: exact images of the source
   generators (or an equivalently deterministic literal `c_G` action), its
   anti-order convention, and its reduction/naturality pin;
3. content-addressed nodes `G=Lit(g760)`, `ReturnG=Return(G)`, and
   `DeltaG=Prod(Inv(G),ReturnG)`, including child order, deterministic DAG
   serialization/digests, expanded or deterministically expandable signed
   words, lengths, and word digests;
4. the literal `Return(DeltaG)` roster leaf with the same data;
5. direct same-owner evaluations showing `G` and `ReturnG` both have the
   exact R07 coordinate and `DeltaG` and `Return(DeltaG)` have coarse
   identity, plus the exact reduction squares;
6. explicit source-grade/kernel-owner, normalized, right-side,
   boundary/localization, return-closed, reduction, and roster-leaf tags.

Nothing presently inspected supplies items 2--6.  A new full A0 correction
receipt is not needed to close this narrow base-return gap, and inventing
`ReturnG` from the group-level equality would be unsound.

## 6. Citation-ready proposition and evidence classes

**Proposition (exact finite carrier binding).**  Let `w` be the exact array
at `scratchpad/a0_paper_words_v1.json#/g760`, with the whole-file and
canonical-array hashes stated in §1.  Interpret its signed letters by
`1=x,-1=x^-1,2=y,-2=y^-1`, and evaluate left-to-right by the frozen marked
right update in
`G36 x C3 x PSL(2,8)`, with the generator images stated in §2.  Attach the
registered outer coordinate `m=0`.  Then

\[
\operatorname{ev}(w)
=(((4,0),(32,0),(0,0)),0,1),
\]

and its `D36 -> D9` reduction is the complete frozen key at zero-based row
36.  Under the author-separated ordinary raw-ID table, this finer coordinate
is `R07`.

If, in addition, a literal return constructor is authenticated as the v77
compatible anti-involution on the same owner, then its returned value is
again `R07`, and
`DeltaG=Prod(Inv(G),Return(G))` evaluates to the coarse identity.  This last
sentence is a conditional value statement; it does not assert that a typed
literal return/`DeltaG` leaf has already been constructed.

| proposition component | status | reason |
|---|---|---|
| exact 760 letters, serialization, length, exponent sums, digest | **cross-checked** | raw JSON, independent stdlib recomputation, v3 literal receipt/checker agreement |
| exact `G36 x C3 x PSL` value and reduction to row-36 key | **cross-checked** | helper-free replay plus frozen row artifact and author-separated ordinary checker |
| identification of that finer coordinate as raw ID `R07` | **cross-checked** | exact witness coordinate in the ordinary crosscheck verdict |
| v77 return-fixed implication under its Sylow/uniqueness/naturality hypotheses | **candidate** | correct paper-level implication; prerequisite finite theorem was not re-proved here and no Lean certificate exists |
| exact `Return(G)`, `DeltaG`, returned leaf, digests, and structural tags | **OPEN** | no such fields/artifact found |
| Lean verification | **OPEN** | no Lean certificate found |

## 7. Exact bounded replay transcript

The independent command below was run from the repository root.  It performs
760 group updates and reads one frozen row; it does no enumeration and
imports no repository code.

```powershell
$replay = @'
import hashlib, json, pathlib
WPATH = pathlib.Path('scratchpad/a0_paper_words_v1.json')
APATH = pathlib.Path('search/certs/d972_b4_word_key_artifact_v1_20260816.json')
w = json.loads(WPATH.read_text(encoding='ascii'))['g760']
cb = json.dumps(w, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')
def dm(u,v,n=36):
    a,e=u; b,f=v
    return ((a+(-b if e else b))%n,(e+f)%2)
def di(u,n=36):
    a,e=u
    return ((-a if e==0 else a)%n,e)
def gm(u,v): return tuple(dm(a,b) for a,b in zip(u,v))
def gi(u): return tuple(di(a) for a in u)
ONE=((0,0),(0,0),(0,0))
X=((1,0),(0,1),(0,1)); Y=((1,1),(1,0),(1,1))
def ev(word,one,gens,mul,inv,left=False):
    z=one
    ig=tuple(inv(g) for g in gens)
    for q in word:
        f=gens[q-1] if q>0 else ig[-q-1]
        z=mul(f,z) if left else mul(z,f)
    return z
def fm(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&8: a^=0b1011
    return z&7
def fp(a,n):
    z=1
    while n:
        if n&1: z=fm(z,a)
        a=fm(a,a); n>>=1
    return z
def mm(A,B): return tuple(tuple(fm(A[i][0],B[0][j])^fm(A[i][1],B[1][j]) for j in range(2)) for i in range(2))
def mi(A):
    d=fm(A[0][0],A[1][1])^fm(A[0][1],A[1][0]); s=fp(d,6)
    return ((fm(A[1][1],s),fm(A[0][1],s)),(fm(A[1][0],s),fm(A[0][0],s)))
MONE=((1,0),(0,1)); S=((1,0),(1,1)); T=((4,3),(1,5))
s1=mm(mi(T),S); s2=mm(mi(s1),T); XP=mm(s1,s1); YP=mm(s2,s2)
g36=ev(w,ONE,(X,Y),gm,gi)
psl=ev(w,MONE,(XP,YP),mm,mi)
g9=tuple((a%9,e) for a,e in g36)
key=[0,[[a,e] for a,e in g9],list(range(1,10))]
rows=json.loads(APATH.read_text(encoding='ascii'))['rows']
row=rows[36]
print('signed_convention 1=x,-1=x^-1,2=y,-2=y^-1')
print('evaluation accumulator:=accumulator*letter left-to-right')
print('length',len(w),'free_adjacent_cancellations',sum(a==-b for a,b in zip(w,w[1:])))
print('canonical_bytes',len(cb),'word_sha256',hashlib.sha256(cb).hexdigest())
print('exponent_sums',sum((q==1)-(q==-1) for q in w),sum((q==2)-(q==-2) for q in w))
print('G36',json.dumps(g36,separators=(',',':')))
print('C3',sum((2 if q>0 else -2) for q in w)%3)
print('PSL_matrix',json.dumps(psl,separators=(',',':')),'identity',psl==MONE)
print('wrong_left_G36',json.dumps(ev(w,ONE,(X,Y),gm,gi,left=True),separators=(',',':')))
print('wrong_left_PSL',json.dumps(ev(w,MONE,(XP,YP),mm,mi,left=True),separators=(',',':')))
print('order_canary_xy_ne_yx',gm(X,Y)!=gm(Y,X),'xy',json.dumps(gm(X,Y),separators=(',',':')),'yx',json.dumps(gm(Y,X),separators=(',',':')))
print('G9_reduction',json.dumps(g9,separators=(',',':')))
print('target_key',json.dumps(key,separators=(',',':')))
print('target_key_sha256',hashlib.sha256(json.dumps(key,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest())
print('artifact_row36_equal',row[0]==0 and row[1]==key)
print('artifact_full_row_sha256',hashlib.sha256(json.dumps(row,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest())
print('artifact_word_sha256',hashlib.sha256(json.dumps(row[2],separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest())
'@
$replay | python -
```

Exact output:

```text
signed_convention 1=x,-1=x^-1,2=y,-2=y^-1
evaluation accumulator:=accumulator*letter left-to-right
length 760 free_adjacent_cancellations 0
canonical_bytes 1901 word_sha256 518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d
exponent_sums 0 0
G36 [[4,0],[32,0],[0,0]]
C3 0
PSL_matrix [[1,0],[0,1]] identity True
wrong_left_G36 [[4,0],[32,0],[0,0]]
wrong_left_PSL [[1,0],[0,1]]
order_canary_xy_ne_yx True xy [[2,1],[35,1],[35,0]] yx [[0,1],[1,1],[1,0]]
G9_reduction [[4,0],[5,0],[0,0]]
target_key [0,[[4,0],[5,0],[0,0]],[1,2,3,4,5,6,7,8,9]]
target_key_sha256 3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac
artifact_row36_equal True
artifact_full_row_sha256 31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8
artifact_word_sha256 b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d
```

For comparison, the bounded official v3 checker was run exactly as follows:

```powershell
python search/check_d972_r07_616_to_760_commutator_affine_rhs_v3.py --receipt search/certs/d972_r07_616_to_760_commutator_affine_rhs_preflight_v3_20260826.json
```

Exact output:

```text
R07_760_COMMUTATOR_AFFINE_RHS_V3_CHECKER_PASS terminal=R07_760_COMMUTATOR_BASE_READY mutations=0 full_replay=false receipt_sha256=55752b6c1a748fb0b25a86d6fc1a0381a82b203112568b0b1963c5665cef0408
```

The explicit `full_replay=false` is respected: this command is a consistency
check of the preflight receipt, not a substitute for the helper-free carrier
replay and certainly not a return/`DeltaG` receipt.

VERDICT=PASS_G760_TO_R07_ROW36_CROSS_CHECKED__RETURN_DELTAG_LITERAL_BINDING_OPEN

verified=false
