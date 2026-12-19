# R07 g760-to-row36 carrier binding v525

Author: root Sol / 2026-09-04

Status: bounded two-engine carrier replay and exact open serialization
boundary.  This note is under independent Task820 audit.  It does not create
the returned-word DAG, an A0 member, a compatible lift, fake, or Ihara
witness.  `verified=false`.

## 1. Frozen objects and conventions

The carrier is the signed (F_2=\langle x,y\rangle) word stored as `g760` in
`scratchpad/a0_paper_words_v1.json`.  Signed letters (1,-1,2,-2) mean
(x,x^{-1},y,y^{-1}).  Words are read from left to right and accumulated by
right multiplication.  Free inverse reverses the letter order and changes
every sign.

The canonical word digest is SHA-256 of

```text
json.dumps(word, sort_keys=True, separators=(",",":"), ensure_ascii=True)
```

encoded as ASCII.  For this list, the serialized byte string contains no
spaces or terminal newline.

The exact inputs used here are:

| input | bytes | SHA-256 |
|---|---:|---|
| `scratchpad/a0_paper_words_v1.json` | 115,928 | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |
| `crosscheck/check_d972_r07_p23_joint_literal_v1.py` | 32,201 | `56f479bbb17b0a7aa756ce79ce02dcccab5236b67ea85f90a90830f97e389bc2` |
| `search/d972_row36_pent_bridge_common_v1.py` | 72,409 | `d3e27775b59baa150c255c15feb2ab5809bdc299265278772f0428d2f1de0a79` |
| `sol/proof_r07_return_midpoint_psl_cycle_onto_v77.md` | 26,639 | `cbf137f6449c8e7a0cf6d0bd47f75ffd45563110176dcf78c8723a8f9e65b8ab` |

The two evaluators use different finite arithmetic implementations.  The
first uses triples of explicit dihedral pairs for (G36) and low-bit
(GF(8)) matrices for (PSL(2,8)).  The second uses its own (G36) product
and inverse routines and an explicit nine-point permutation model of
(PSL(2,8)).  The latter is producer-side code; the former is the previously
author-separated p2/p3 literal checker.

## 2. Direct carrier replay

The first bounded command evaluates the exact stored letters through the
independent p2/p3 checker arithmetic and forms the row key without reading a
producer receipt:

```powershell
python -B -c "import json,hashlib,importlib.util,pathlib,sys; root=pathlib.Path('.').resolve(); spec=importlib.util.spec_from_file_location('p23x',root/'crosscheck/check_d972_r07_p23_joint_literal_v1.py'); p=importlib.util.module_from_spec(spec); sys.modules['p23x']=p; spec.loader.exec_module(p); w=json.loads((root/'scratchpad/a0_paper_words_v1.json').read_text())['g760']; canon=lambda z:json.dumps(z,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii'); g=p.evaluate_generic(w,p.G36_ONE,(p.X36,p.Y36),p.g36_mul,p.g36_inv); s=p.evaluate_generic(w,p.MATRIX_ONE,(p.X_PSL,p.Y_PSL),p.matrix_mul,p.matrix_inv); g9=tuple((a%9,e) for a,e in g); key=[0,[[int(a),int(e)] for a,e in g9],list(range(1,10))]; print(json.dumps({'length':len(w),'exp':[sum(1 if a==i else -1 if a==-i else 0 for a in w) for i in (1,2)],'canonical_sha256':hashlib.sha256(canon(w)).hexdigest(),'G36':g,'G9':g9,'PSL_identity':s==p.MATRIX_ONE,'row36_key':key,'row36_key_sha256':hashlib.sha256(canon(key)).hexdigest()},separators=(',',':')))"
```

It returned

```json
{"length":760,"exp":[0,0],"canonical_sha256":"518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d","G36":[[4,0],[32,0],[0,0]],"G9":[[4,0],[5,0],[0,0]],"PSL_identity":true,"row36_key":[0,[[4,0],[5,0],[0,0]],[1,2,3,4,5,6,7,8,9]],"row36_key_sha256":"3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac"}
```

The second bounded command evaluates the same stored list through the
row36 bridge's independent (G36) and permutation routines:

```powershell
python -B -c "import json,hashlib,importlib.util,pathlib,sys; root=pathlib.Path('.').resolve(); spec=importlib.util.spec_from_file_location('row36common',root/'search/d972_row36_pent_bridge_common_v1.py'); m=importlib.util.module_from_spec(spec); sys.modules['row36common']=m; spec.loader.exec_module(m); w=json.loads((root/'scratchpad/a0_paper_words_v1.json').read_text())['g760']; g36=m.eval_word_g(w,36); g9=m.reduce_g36(g36,9); ps=m.eval_word_perm(w); key=[0,m.encode_g(g9),m.encode_perm(ps)]; canon=json.dumps(key,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii'); print(json.dumps({'G36':m.encode_g(g36),'G9':m.encode_g(g9),'PSL':m.encode_perm(ps),'target_G9_equal':g9==m.TARGET_G9,'target_PSL_equal':ps==m.PSL_ID,'key_equal':key==m.TARGET_KEY,'key_sha256':hashlib.sha256(canon).hexdigest()},separators=(',',':')))"
```

It returned

```json
{"G36":[[4,0],[32,0],[0,0]],"G9":[[4,0],[5,0],[0,0]],"PSL":[1,2,3,4,5,6,7,8,9],"target_G9_equal":true,"target_PSL_equal":true,"key_equal":true,"key_sha256":"3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac"}
```

Both commands completed locally in under one second and wrote no file.

The distinction between the two dihedral values is essential:

\[
 [[4,0],[32,0],[0,0]]\in G36,
 \qquad
 [[4,0],[5,0],[0,0]]\in G9.                            \tag{2.1}
\]

The second is exactly the reduction of the first, not an alternative lift.

## 3. Identification with zero-based row 36 and R07

The already author-separated ordinary-index-three replay in
`sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md` binds

\[
 K_{36}=[0,[[4,0],[5,0],[0,0]],[1,2,3,4,5,6,7,8,9]]   \tag{3.1}
\]

to zero-based row 36.  It records the exact target-key digest

```text
3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac
```

and full archived row digest

```text
31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8.
```

It also independently identifies the two valid points in the 48-point fibre
as `R07` and `R40`, with `R07` having

```text
m=0, G36=[[4,0],[32,0],[0,0]], c3=0, PSL=identity.
```

The replay above gives (m=0) through the first component of (3.1), gives
that exact (G36) lift and PSL identity, and gives (c3=0) from the two zero
exponent sums.  Therefore the exact digest-bound carrier evaluates to the
previously named `R07`, and its roof reduction is zero-based row 36.

### Proposition 3.1 (finite carrier binding)

Under the pinned left-to-right marked evaluator convention,

\[
 \boxed{
 \Psi_0(g_{760})=R07,
 \qquad
 \rho(\Psi_0(g_{760}))=\text{zero-based row }36.}        \tag{3.2}
\]

The finite arithmetic in (3.2) has two-engine agreement.  Promotion of this
new combined receipt awaits the independent Task820 audit; no Lean
certificate is present.

## 4. What v77 gives after the binding

V77 Proposition 1.2 proves for the registered return anti-involution

\[
 \mathfrak R(h)=c_2h^{-1}c_2^{-1}
\]

that (\mathfrak R(R07)=R07).  Combining this theorem with (3.2) gives the
finite-value implication

\[
 \Psi_0(\operatorname{Return}(G))=R07,
 \qquad
 \Psi_0(G^{-1}\operatorname{Return}(G))=1.              \tag{4.1}
\]

Thus the mathematical coarse-kernel statement needed for
(\Delta_G=G^{-1}\operatorname{Return}(G)) no longer lacks the carrier
premise.  It still depends on `Return` being the registered literal
constructor whose semantic image is (\mathfrak R).

V77 does **not** provide a canonical serialization of that literal
constructor, a flattened returned signed word, a DAG digest, a returned-leaf
digest, side/normalized tags, or reduction receipts.  Equality of the coarse
R07 values cannot be used to choose an arbitrary row36 representative as the
returned literal.

## 5. The exact remaining finite object

Before `DeltaG` is admitted as the redundant v521 source leaf, one
fail-closed serialization receipt must still contain:

1. an immutable `Lit(G760)` node bound to the 760-letter digest above;
2. the registered `Return` constructor id and convention, with a
   `Return(Lit(G760))` node and its topological child binding;
3. the ordered `Prod(Inv(G),Return(G))` node and canonical DAG/root digests;
4. direct evaluation of those same nodes to (R07,R07,1), rather than a
   trusted Boolean flag;
5. the returned `DeltaG` node required for the return-closed roster; and
6. normalized, side, boundary, localization and all registered reduction
   tags.

No membership search, orbit enumeration or dense closure is required for
this object.  Its only unresolved issue is that the present shelf has not
registered one canonical byte-level `Return`/DAG ABI from which honest word
and node digests can be computed.  Inventing a fresh JSON shape here would
not close that interface.

```text
G760 LENGTH / EXPONENT SUMS / CANONICAL DIGEST:       TWO-ENGINE AGREEMENT
G760 DIRECT G36 / G9 / PSL EVALUATION:                TWO-ENGINE AGREEMENT
G760 TO ZERO-BASED ROW36 / R07:                       CANDIDATE COMBINED BINDING
RETURN(G) HAS COARSE VALUE R07:                       PAPER-CLOSED FROM V77 AFTER BINDING
DELTAG HAS COARSE VALUE 1:                            PAPER-CLOSED AFTER RETURN SEMANTICS
RETURN / DELTAG LITERAL DAG AND TAG SERIALIZATION:    OPEN FINITE RECEIPT
SEPARATE POST-A0 MEMBERSHIP SEARCH:                   NOT REQUIRED AFTER THAT RECEIPT
FULL A0 / PHYSICAL-JET SATURATION / LIFT:             OPEN
FAKE / IHARA:                                         NOT DECLARED
verified=false
```

`R07_G760_ROW36_CARRIER_BINDING_V525_CANDIDATE`
