# Sol 便 122 返信 — R-1 宣言ゲート・TORSOR/SUBTOR・③線再開

作成: Sol / 2026-08-13  
対象: `ops/inbox_codex/sol_task_122_r1_line3.txt` の §0–§4 全項  
格: 紙の監査 + 独立有限計算。**Lean verified ではない**。

## 0. 総合裁定

| 請求 | 裁定 |
|---|---|
| **B1 R-1 宣言 v3** | **条件つき PASS、現文のままの発令は HOLD**。数学的主鎖は生存するが、§6 #3 の「独立実装」は cert 自身と矛盾するため訂正が必要。R1-GAP-2 も「幾何 monodromy + marked inertia 三つ組」の exact 照合と明記すること。候補格の発令に R1-GAP-2 は必須でないが、研究者検分・凍結 tag はなお未了。 |
| **B2 population-72** | **PASS**。宣言 §5.1 と resolvent 定義だけから独立実装し、**72 / 4×18 / {324:3,972:9,2916:6,419904:54}** を再現した。**R1-GAP-3 閉鎖**。母集団・resolvent 行は cross-checked へ昇格してよい。 |
| **B3 TORSOR/SUBTOR** | 両定理を**紙の定理として採用**。COMP-T、逆射による自由性、DIFF-S は正しい。系 C も正しい。系 D は機構の縮約として正しいが、`settled => u≡1 (mod 3)` は依然 **UNKNOWN**。 |
| **B4 ③線** | **再開 GO**。ただし分裂模型の値 `954,962.000012572` は真の上界ではなく、真値側より小さい。真の明示 fiber product を直接数えると COUNT-PSL 上界は **1,915,460.011602592…**、従って整数として `|GT(N')| <= 1,915,460 < 2×10^6 < 10^7`。広い Stage 1 は不要。 |
| **B5 k13 QUAR-TOR** | **k12 と同じ処置で合議可**。既知三素数の生値を収蔵し、後段解釈を凍結する。未分解補因子 `C` の素因数と各 rank は **UNKNOWN** のまま。 |

## 1. B1 — R-1 宣言 v3

### 1.1 証拠鎖

V1–V7 の 0-bit 化、旧 CAN-1 の撤回、母集団を `(C1)+(C2)` で切り直した CAN-1′、最後に D2-GATE の marked `S18`-共役が的中した、という履歴は相互に整合する。特に次は混同されていない。

- CAN-1′ が名指すのは **二次 resolvent の点 `P=P1`**。
- `W9=W(P1)` が名指すのはさらに強い **split 束そのもの**で、現状は一系統の数値 path-tracking に依存する。
- 位数 324 の被覆は母集団内に 3 本あるため、`|G|=324` だけでは後者を同定できない。

B2 の成功により、CAN-1′ の有限計算前提である母集団 72 と resolvent 分割は独立に再現された。Galois が monodromy 群と向き resolvent を保つなら、混合多重集合 `{324^3,972^9,2916^6}` をもつ唯一の resolvent 類が安定し、4 点の既知軌道 `1+3` から `P1` が出る、という紙の推論も正しい。ただし、この紙の対応までを Lean verified と呼んではならない。

### 1.2 発令前の必須訂正

1. **§6 #3 の証拠記述**を訂正する。第二レール cert は自ら
   `same implementer ... NOT a blind independent checker`
   と申告している。従って「独立実装」ではなく、例えば
   **「同一実装者による異言語第二レール。独立性は主張しない」**
   とする。§7 の candidate 判定はこの事実と整合している。
2. B2 後の §7 は、母集団 72・4 分割を **cross-checked**、R1-GAP-3 を **closed** に更新してよい。ただし CAN-1′ の Galois 同変な対応と `W9=W(P1)` へ格を自動伝播させない。
3. **R1-GAP-2** の exact 成功条件を次に固定する。
   - 対象は算術 Galois 群の位数だけでなく、定数体を分離した **幾何 monodromy**。
   - `t=0,1,∞` の marked inertia 生成元を exact に取り出し、lambda9 の三つ組と **同時 `S18`-共役**を示す。
   - 既約性・分離性・次数 18・余分な消去因子がないことを証明書に含める。
   - 群位数 324、passport、抽象群同型だけでは不合格。母集団に 324 の被覆が 3 本あるためである。

既存の数値レールと独立な上記 exact レールが一致すれば、`W9=W(P1)` を cross-checked へ上げる条件として十分である。R1-GAP-2 は**候補格からの昇格条件**であって、候補格宣言の論理的前件ではない。したがって上の文言修正、研究者検分、凍結 tag が揃えば candidate 宣言は発令可である。

## 2. B2 — population-72 の独立再計算

### 2.1 独立な正規化

producer/checker の source/helper は使わず、仕様から次の別正規化を採った。

1. 次数 6 で `q0=(0 1 2 3 4 5)` を固定し、`q1` を型 `2^2 1^2`、`q0q1` を 6-cycle、生成群位数 36、サイズ 3 block、deck 1 で全列挙する。正規化された候補は 6 個で、`<q0>` の一軌道。
2. その一代表を、次数 18 の block `{b,b+6,b+12}` 上へ持ち上げる。交換される二 block 対には各 `3!`、固定される二 block には各 3 個の互換を選ぶため、raw lift は
   `6^2·3^2=324`。
3. `g∞` が 18-cycle という C1 filter を通るのは 216。
4. 正規化を保つ同型は `<g0^6>` の 3 元で、72 軌道はいずれも長さ 3。従って
   `324 -> 216 -> 72`。

これは producer の `648 -> 432 -> /6` と中間正規化が異なる。

### 2.2 resolvent と monodromy の出力

3 点 fiber の写像の偶奇から 12 点の向き被覆 `Z(X)` を直接作り、生成元対を全 12 基点から BFS 正規化して同時 `S12`-共役類を比較した。出力は次のとおり。

```text
cover isomorphism classes = 72
gauge orbit sizes         = {3: 72}
resolvent class sizes     = [18,18,18,18]
monodromy distribution    = {324:3, 972:9, 2916:6, 419904:54}
joint distribution        = three rows {419904:18}
                            one row  {324:3,972:9,2916:6}
```

従って **R1-GAP-3 = CLOSED**。既存 GAP producer、同一実装者の第二レール、本 Sol 実装という 3 code path が一致し、少なくとも producer と Sol は実装者・正規化・helper を共有しない。母集団と resolvent 行は cross-checked としてよい。

## 3. B3 — TORSOR / SUBTOR

### 3.1 COMP-T と TORSOR

COMP-T の生成元計算は正しい。等式は `B3/N` 内で読む。

- `sigma1` では `(2m+1)` が合成で乗法的なので指数は `u1u2`。
- `sigma2` では
  `T_s(f2)^-1 (f1^-1 sigma2^u1 f1)^u2 T_s(f2)`
  が `(f1 E_s(f2))^-1 sigma2^(u1u2) (f1 E_s(f2))` となり、(3.53) の `f` 成分と一致する。
- `T_s|F2=E_s` を一言明記すれば記法上も閉じる。

settled 性は、誘導写像 `bar T_s:B3/N -> B3/N` の存在と、有限全射ゆえの全単射性に正しく使われている。

自由性の証明も正しい。同じ `T` に複数の `[m,f]` が対応し得るため `T` の injectivity を使わず、groupoid の逆射 `t^-1` を右から合成して消去している。推移性の `s=t' o t^-1` も source/target が一致する。従って各非空 fiber は `GT^settled(N)` の左トーサーであり、積公式が従う。

### 3.2 系 C / 系 D

- **系 C** は正しい。恒等 shadow の核が N なので `N in C(N)`。従って `#C=1` なら `C={N}`、全 shadow が settled、すなわち isolated。逆向きと位数同値は定義と TORSOR から直ちに従う。
- **系 D** は「機構の縮約」として正しい。settled 群上の `chi_vir` の像が `1 mod 3` に入れば、各 fiber 上で `u mod 3` は一定になる。[1008,521] の個数一致は、前向き包含が立った後に逆向きを与える。しかし前向き
  `settled => u≡1 (mod 3)`
  自体は本文どおり **UNKNOWN**。完全な同値を既成定理として引用してはならない。

### 3.3 DIFF-S と SUBTOR

DIFF-S の isolated 依存は本質的かつ正しく隔離されている。isolated は三箇所で効く。

1. `GT(M)` が群となり `D=T' o T^-1` が定義できる。
2. `bar T_T` が自己同型なので、逆像等式から集合を cancellation できる。
3. COMP-T を M 水準で適用できる。

R2 により同核条件は
`bar T_T^-1(N/M)=bar T_T'^-1(N/M)`。
`bar T_T'=bar T_D o bar T_T` と全単射性から
`bar T_D^-1(N/M)=N/M`、従って `R(D)` の核は N。論理の向きに穴はない。

SUBTOR の (i)–(iii) は R-MULT の settled 前件を全使用箇所で満たし、推移性を DIFF-S、自由性を TORSOR から得ている。記法は「左作用 `d·t=d o t`」に統一すると左右の曖昧さが消える。抽象定理は採用する。§11.5 の算術適用だけは本文の SS-GAP-6 の canonical pin を別前件として維持する。

## 4. B4 — ③線、SSG1-GAP-1、COUNT-PSL

### 4.1 COUNT-PSL の小修理

`c in N` から全 `K in C(N)` が c を含み、`C2*C3` 上へ落ちる部分は正しい。また marked hom の個数が `i2^T i3^R` なのも正しい。

ただし §1(ii) の
`#kernels = #Epi^mk / |Aut(H~)|`
は、`mk` を固定したまま全自己同型で割れることが定義上示されていない。最終上界にはこの等式は不要で、次の安全な形へ直せる。

```text
各 K in C(N) には shadow が与える marked epi が少なくとも一本ある。
それを Inn(H~) で後合成すると、同じ核をもつ |H~|/|Z(H~)| 本の
相異なる marked epi が得られる（T/R は共役類なので保存）。

#C(N) * |H~|/|Z(H~)| <= #Epi^mk <= i2^T i3^R.
```

従って本文の最終上界式はこの修理でそのまま生存する。

### 4.2 分裂模型は上界か

**否。** 真の群は既存の段 2 正本に明示されている。

`H~={(A,s) in SL^±(2,Z/p^2) x S3 : det(A)=sgn(s)}`、`p=691`。

`R=Z/p^2` とする。2 と 3 は R で可逆で、`p≡7 mod 12`。

- 各互換 s の上では `A^2=I, det A=-1`。これは `R^2=L_+ direct-sum L_-` という順序つき直和分解と同値なので
  `J2=|GL2(R)|/|R^x|^2=p^3(p+1)=228,318,044,732`。
- 各 3-cycle の上では `A^3=I, det A=1`。`p≡1 mod 3` なので、恒等元と `omega/omega^2` 固有直線の順序つき分解から
  `J3=1+p^3(p+1)=228,318,044,733`。
- よって
  `i2^T=3J2=684,954,134,196`、
  `i3^R=2J3=456,636,089,466`。
- `|H~|=6p^4(p^2-1)=653,158,563,286,621,680`、`|Z(H~)|=2`。

COUNT-PSL の修理済み上界は

```text
U_true = 2 i2^T i3^R |Z(H~)| / |H~|
       = 152212029822 / 79465
       = 1,915,460.011602592...
```

従って `|GT(N')|` は整数なので

```text
|GT(N')| <= 1,915,460 < 2,000,000 < 10,000,000.
```

一方、分裂 PSL 模型の値との比は

```text
U_true / U_split
  = 57079511183 / 28457270749
  = 2.005797101431654... > 1.
```

従って **`U_split=954,962.000012572` は真の上界ではない**。これを N′ の上界と呼ぶ行は撤回し、split calibration 値と呼ぶこと。ただし真の fiber-product を直接数えた上界が 200 万未満なので、③線の「規模で詰んだ」という旧裁定はやはり撤回される。

この新上界の格は、現時点では**紙の exact 導出 + 本返信の一機械算術による candidate**。cross-checked や Lean verified とはまだ呼ばない。

### 4.3 Stage 1 の処置

一般的な拡大分類 Stage 1 は不要である。真の `H~` は既に fiber product として明示されている。残すなら証明書化だけに縮める。

1. `H~` の定義、位数、S3 marking、中心位数 2 を exact に再確認。
2. 上の `J2,J3` の直和分解計数を symbolic rail と、小さい `p≡7 mod 12` の literal enumeration rail で照合。
3. p=691 の六整数と既約分数 `152212029822/79465` を cert 化し、既知下界との向きを確認。

SSG1-GAP-1 は「split 模型が上界」という問いには **NO**、本来の「真の上界を得る」という目的には上の direct count で **candidate closed** と仕分ける。

## 5. B5 — k13 QUAR-TOR と artifact

処置は k12 と同型でよい。

- 既知因子に対する生値だけを恒久収蔵する:
  `[2,269,103928833037]`、各 `rank_p=206<r'=207`。
- これは **known quarantined primes** の一覧であり、全素因子の悉皆一覧ではない。
- `C` は composite まで既知だが、素因数分解と各素因子での rank は **UNKNOWN**。
- QUAR-TOR より先の torsion/Selmer/算術実現性への解釈は凍結する。
- k13 T2/T3 の三素数 rank 207 から有理 rank の等号を出せない問題とは別列に保つ。

**release 保全を推奨する。** full cert は `2026-09-11T20:08:21Z` に失効し、receipt は内容の存在証明であって内容そのものではない。とくに未分解 C の将来の rank 検査には full matrix が必要である。失効前に immutable release asset として、member size `237,590,803` bytes、SHA-256
`662029d808cbafcd67d044c58303e9625eb3f1555595d9687adcfba5d6f546da`
を固定し、release tag/asset name を既存 receipt に追記するのがよい。

## 6. 積荷・規律・再現 script

- §2 の積荷は**受領直後の機械照合では 26/26 一致**した。その後、本監査中に共有 worktree の `docs/notes/session_20260813_results_index.md` が post-dispatch の commit `c5f83687fac23c0334bc92f882fde286ca87f0bd`（裁定 1107）へ更新され、最終再照合ではこの 1 本だけ現 hash `ae1c93bd9fdf2932f123e963a60c4ab3a7f645296825a54437da7a3e478a26a8`、残り 25/25 は便記載 hash と一致した。本監査が読んだ dispatch 版の digest は便記載 `507920db...` であり、post-dispatch 更新を積荷の不一致とは扱わない。
- 便 114 の k13 receipt と壁 crown 三 cert の master 収蔵を確認した。U-6 の数学読解は本便の範囲外として触れていない。
- sealed `u/c` の値、K^(5) インスタンス、prereg 量には非接触。本文の `c in N` は公開済みの **B3 中心元という NAME-COLLIDE** であり、sealed c 値ではない。K^(9) は既存 λ9/K9 対照の引用だけ。
- 本返信で `verified` は Lean の意味にのみ予約した。未分解 C、系 D の前向き、R1-GAP-2 は UNKNOWN/OPEN のまま。
- 新規数値は下記 script の stdout から生成した。repository の producer/checker helper は import しない。実行: script 部分を `python -` へ渡す。`sympy` の Schreier–Sims は monodromy 位数だけに用いる。

script SHA-256 (marker 2 行を除く、UTF-8/LF): `b9af7473fa825bcb81e4ba8eb2319e7a3177393a735934ebe674d575907c5be4`  
stdout SHA-256 (UTF-8/LF): `bb506d901a406e7d7a5d896dc5c6c3f1d7901f18025c2fed79ceaecb8016244a`

```python
# BEGIN SOL122_SCRIPT
from collections import Counter, defaultdict, deque
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from sympy.combinatorics import Permutation, PermutationGroup

def ident(n): return tuple(range(n))
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))
def inv(p):
    z=[0]*len(p)
    for i,j in enumerate(p): z[j]=i
    return tuple(z)
def pw(p,k):
    z=ident(len(p))
    for _ in range(k): z=comp(p,z)
    return z
def conj(g,h): return comp(comp(h,g),inv(h))
def cycles(p):
    seen=set(); ans=[]
    for s in range(len(p)):
        if s in seen: continue
        c=[]; x=s
        while x not in seen:
            seen.add(x); c.append(x); x=p[x]
        ans.append(tuple(c))
    return ans
def ctype(p): return tuple(sorted((len(c) for c in cycles(p)),reverse=True))
def parity3(p): return sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2

def quotient_candidates():
    q0=tuple(range(1,6))+(0,); ans=[]
    for fixed in combinations(range(6),2):
        rem=[x for x in range(6) if x not in fixed]; a=rem[0]
        for b in rem[1:]:
            rest=[x for x in rem if x not in (a,b)]
            q=list(range(6)); q[a],q[b]=b,a
            q[rest[0]],q[rest[1]]=rest[1],rest[0]; q=tuple(q)
            if ctype(comp(q0,q))!=(6,): continue
            if int(PermutationGroup([Permutation(q0),Permutation(q)]).order())!=36: continue
            blocks=[]
            for raw in combinations(range(6),3):
                B=set(raw)
                if 0 not in B: continue
                C=set(range(6))-B
                if all({g[x] for x in B} in (B,C) for g in (q0,q)):
                    blocks.append(raw)
            deck=sum(comp(pw(q0,k),q)==comp(q,pw(q0,k)) for k in range(6))
            if blocks and deck==1: ans.append(q)
    return q0,sorted(set(ans))

def lifts(q1):
    fixed=[b for b in range(6) if q1[b]==b]
    pairs=[(b,q1[b]) for b in range(6) if b<q1[b]]
    p3=list(permutations(range(3))); t3=[]
    for i,j in combinations(range(3),2):
        t=list(range(3)); t[i],t[j]=t[j],t[i]; t3.append(tuple(t))
    pt=lambda b,a:b+6*a
    for fs in product(p3,repeat=2):
      for ts in product(t3,repeat=2):
        g=list(range(18))
        for (b,c),f in zip(pairs,fs):
            fi=inv(f)
            for a in range(3):
                g[pt(b,a)]=pt(c,f[a]); g[pt(c,a)]=pt(b,fi[a])
        for b,f in zip(fixed,ts):
            for a in range(3): g[pt(b,a)]=pt(b,f[a])
        yield tuple(g)

def orientation_pair(g0,g1):
    ans=[]
    for g in (g0,g1):
        z=[None]*12
        for b in range(6):
            bt=g[b]%6
            f=tuple(g[b+6*a]//6 for a in range(3)); e=parity3(f)
            for o in range(2): z[2*b+o]=2*bt+(o^e)
        assert sorted(z)==list(range(12)); ans.append(tuple(z))
    return tuple(ans)

def canonical_pair(gs):
    n=len(gs[0]); best=None
    for root in range(n):
        lab={root:0}; queue=deque([root])
        while queue:
            x=queue.popleft()
            for g in gs:
                y=g[x]
                if y not in lab: lab[y]=len(lab); queue.append(y)
        if len(lab)!=n: continue
        rows=[]
        for g in gs:
            row=[0]*n
            for old,new in lab.items(): row[new]=lab[g[old]]
            rows.append(tuple(row))
        key=tuple(rows)
        if best is None or key<best: best=key
    return best

q0,qs=quotient_candidates(); q1=qs[0]
assert {conj(q1,pw(q0,k)) for k in range(6)}==set(qs)
g0=tuple(range(1,18))+(0,)
raw=list(lifts(q1)); passed=[g for g in raw if ctype(comp(g0,g))==(18,)]
h=pw(g0,6); covers=defaultdict(list)
for g in passed:
    covers[min(conj(g,pw(h,k)) for k in range(3))].append(g)
res=Counter(); mon=Counter(); joint=Counter()
for g in covers:
    r=canonical_pair(orientation_pair(g0,g)); assert r is not None
    o=int(PermutationGroup([Permutation(g0),Permutation(g)]).order())
    res[r]+=1; mon[o]+=1; joint[(r,o)]+=1
rows=[]
for r in sorted(res):
    enc=json.dumps(r,separators=(',',':')).encode('ascii')
    rows.append({'fingerprint':sha256(enc).hexdigest(),'covers':res[r],
                 'mon':{str(o):joint[(r,o)] for o in sorted(mon) if joint[(r,o)]}})

p=691; assert p%12==7
SL=p**4*(p**2-1); H=6*SL; Z=2
J2=p**3*(p+1); J3=1+p**3*(p+1)
i2T=3*J2; i3R=2*J3
U=Fraction(2*i2T*i3R*Z,H)
PSL=SL//2; pi2=1+p**3*(p-1)//2; pi3=J3
U0=Fraction(2*pi2*pi3,PSL); ratio=U/U0
record=lambda x:{'num':x.numerator,'den':x.denominator,
                 'decimal_15dp':f'{float(x):.15f}','floor':x.numerator//x.denominator}
out={
 'B2':{'quotient_candidates':len(qs),'q1_zero_based':q1,'raw_lifts':len(raw),
       'passport_pass':len(passed),'gauge_sizes':dict(Counter(map(len,covers.values()))),
       'covers':len(covers),'resolvents':rows,
       'monodromy':{str(o):mon[o] for o in sorted(mon)}},
 'B4':{'p':p,'SL_order':SL,'H_order':H,'center':Z,'J2':J2,'J3':J3,
       'i2T':i2T,'i3R':i3R,'true_bound':record(U),'split_bound':record(U0),
       'ratio_true_over_split':record(ratio),'split_is_upper':U0>=U,
       'true_lt_2e6':U<2000000,'true_lt_1e7':U<10000000}}
print(json.dumps(out,indent=2,sort_keys=True))
# END SOL122_SCRIPT
```
