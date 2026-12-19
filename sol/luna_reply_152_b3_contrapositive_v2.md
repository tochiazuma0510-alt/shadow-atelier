# B3 対偶 chief-extension 路線 v2

## 判定

この便で閉じたのは次の三つである。

1. (G:=PB_3=F\times Z), (F=F_2), (Z=\langle c\rangle) と書くと、任意の (K\trianglelefteq B_3), (K\le M) は Goursat の fiber-product 形を持つ。したがって任意の bad (K) は、badness を失わずに
   [
      K^{\rm sp}=(K\cap F)\times(K\cap Z)\le K
   ]
   という central-split refinement へ移せる。この意味で「中心の巡回層」と「(c) の成分を持たない純粋な marked quotient」を分離することは証明できる。ただし (K) 自身を c-kill できるわけではない。
2. (K^{\rm sp}) を選んだ後も、最初の failure は (p=3) に限られない。(GT(M)/A\cong C_3) は target shadow group の商であり、(H/K) は source (PB_3/K) の chief factor なので、この二つを結ぶ自然な写像は定義されていない。Transfer や Schur--Zassenhaus は追加の coprimality 仮定の下で個別の extension を分裂させるだけで、全ての refinement の chief factor を (3)-primary にする定理ではない。
3. 既存の (X_s) all-pass thread に (N_r^{\rm cyc}) を交差させても、reduction の全射性は保存されず、また arbitrary pure refinement に cofinal にはならない。(c^2\notin M\cap N_5^{\rm cyc}) という既存の isolated counterexample は残り、さらに (F_2\twoheadrightarrow A_5) から (M) 以下の (B_3)-stable pure refinement を構成できる。

従って、central layer の分離と minimal-chief-factor への縮約は有効な補題になったが、これだけでは B3-B を終端化できない。残る穴は単なる計算深度ではなく、全 pure chief types に対する extension absorption と、交差後の reduction 全射性である。

## 0. 固定された対象と、使ってよい単調性

以下では


\[
 G=PB_3=F\times Z,
 \qquad F=\langle x,y\rangle\simeq F_2,
 \qquad Z=\langle c\rangle,
\]

を使う。論文の分解 (PB_3\simeq\langle x_{12},x_{23}\rangle\times\langle c\rangle) は
`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:79-90` にあり、任意の (N\in NFI_{PB_3}(B_3)) に対する (N_{F_2}=N\cap F_2) と (N_{\rm ord}) の定義も同じ箇所および同ファイル `:500-516` にある。

対象 (M) を固定し、(L\le K\le M) とする。論文の reduction は
`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:114-120` の同一 pair を target に降ろす構成である。従って、shadow の source を記号的に
\[
  \mathcal S(L,M):=GTSh(L,M)
\]
と書けば
\[
  L\le K\le M
  \quad\Longrightarrow\quad
  \operatorname{Im}\mathcal S(L,M)
  \subseteq \operatorname{Im}\mathcal S(K,M).
  \tag{0.1}
\]
これは isolated objects 間の群準同型性を仮定する主張ではなく、同じ pair を二段階で target に読むだけの包含である。したがって (g\in GT(M)) が (K) で欠けていれば、(K) の任意の下位 refinement (L) でも欠ける。Corollary 5.4 の全称量化（`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:139-147` の genuine/fake の定式化、および `sol/sol_reply_151_finish.md:45-56`）に必要な単調性はこれである。

## 1. 中心 (c) を勝手に殺してはいけない

### 1.1 Goursat 正規形

(K\trianglelefteq B_3) を finite-index subgroup とし、射影を
\(\pi_F:G\to F\), \(\pi_Z:G\to Z\) とする。次を定める。

\[
 A:=K\cap F,
 \quad C:=K\cap Z=\langle c^r\rangle,
 \quad H:=\pi_F(K),
 \quad D:=\pi_Z(K)=\langle c^d\rangle.
 \tag{1.1}
\]

有限指数性から (r,d<\infty) であり、(C\le D) なので (d\mid r) である。Goursat lemma を (K\le H\times D) に適用すると、
\[
 H/A\simeq D/C\simeq C_{r/d}
 \tag{1.2}
\]
となる。より具体的には、(h\in H) に対し (hc^{d\ell}\in K) となる (ell\pmod{r/d}) を
\(lambda(h)) と置けば、
\[
 \lambda:H\longrightarrow \mathbf Z/(r/d),
 \qquad
 K=\{,h c^{d\ell}:h\in H, \ell\equiv\lambda(h)\pmod{r/d}\,\}.
 \tag{1.3}
\]
符号を逆に取る定義も同じ fiber product を与えるので、本便では (1.3) を規約にする。

(F) は braid conjugation で保たれる標準 pure free factor であり、(K) が (B_3)-normal だから (A,H) も (B_3)-stable である。また (c) は中心なので、
\[
 \lambda(\beta h\beta^{-1})=\lambda(h)\qquad(\beta\in B_3)
 \tag{1.4}
\]
である。したがって (1.3) は単なる abstract subgroup 分解ではなく、marked (B_3)-quotient の正規形である。

### 1.2 分離 refinement は badness を保存する

\[
 K^{\rm sp}:=A\times C=(K\cap F)\times(K\cap Z).
 \tag{1.5}
\]
各因子は (K) に含まれるので (K^{\rm sp}\le K)。(A) は (B_3)-stable normal、(C) は中心の characteristic subgroup だから、(K^{\rm sp}\trianglelefteq B_3) かつ finite index である。さらに (K\le M) なら (K^{\rm sp}\le M) である。

従って (0.1) より、もし
\[
 g\notin\operatorname{Im}\mathcal S(K,M),
 \tag{1.6}
\]
ならば
\[
 g\notin\operatorname{Im}\mathcal S(K^{\rm sp},M).
 \tag{1.7}
\]
これは「任意 bad (K) を central-split bad refinement に置換できる」という完全な補題である。元の fiber coupling \(\lambda\) を消したことで group quotient は小さくならず、source を深くしただけなので、反例候補を捨てていない。

(K^{\rm sp}) の quotient は
\[
 G/K^{\rm sp}
 \simeq (F/A)\times (Z/C).
 \tag{1.8}
\]
ここで (F/A) が「(c) の成分を持たない pure marked quotient」、(Z/C\simeq C_r) が central cyclic layer である。これは親依頼の「central layer + c-free pure quotient」の正確な意味である。

### 1.3 ただし full quotient は (c)-kill ではない

(c\in K) は (r=1) と同値であり、この場合だけ
\[
 K=(K\cap F)\times Z,
 \tag{1.9}
\]
となる。一般の (K) では (r>1) であり、さらに (1.3) の coupling \(\lambda\) もあり得る。(K\langle c\rangle) を取れば (c) は殺せるが、これは (K) より大きい subgroup であり、(0.1) の badness は逆向きにしか伝わらないため、badness を保持できない。

したがって
\[
 B_3/\langle c\rangle\simeq C_2*C_3
 \tag{1.10}
\]
を用いた (H^2) 式は、full quotient の中心を先に殺せる場合に限って正当である。一般には
\[
 1\longrightarrow \langle cK\rangle\simeq C_r
 \longrightarrow B_3/K
 \longrightarrow B_3/(K\langle c\rangle)
 \longrightarrow 1,
 \tag{1.11}
\]
があり、右辺は (C_2*C_3) の quotient でしかない。(r>1) では Hochschild--Serre の central-row（および extension class）が残るので、(C_2*C_3) 上の (H^2) 消滅をそのまま適用できない。

論文の Proposition 2.2 はこの区別を実際に反映している。`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:560-590` は (N) を任意の (NFI_{PB_3}(B_3)) とし、(f\in[F_2,F_2]) のときの simplified hexagon を (N_{F_2}) 内で書くが、同時に (N_{\rm ord}) に (cN) の order を含める。つまり pure relation の簡約は arbitrary (c)-surviving (N) にも使える一方、central order を消したことにはならない。特に、(T_{m,f}(c)=c^{2m+1}N) のような central congruence は別途保持すべきである。

## 2. isolatedization と最初の chief factor

### 2.1 badness を保つ isolated refinement

Prop. 3.14 は任意 (Nin NFI_{PB_3}(B_3)) に対し、同じ connected component の全対象の交わり (N^\diamond\le N) が isolated であることを述べる（`papers/txt/2401.06870-gt-shadows-gentle-version.txt:1404-1430`）。ゆえに bad (K) と witness (g) があれば、(0.1) から (K^\diamond) でも (g) は bad のままである。

ただし (K^\diamond) が (1.5) の direct product 形を保つとは限らない。この点は穴ではない。(K^\diamond) に対してもう一度 (1.1)--(1.5) を適用すれば、さらに下の central-split bad subgroup が得られる。従って「isolated」と「central-split」は別々に一度ずつ要求できるが、固定した (X_s) family がその両方を同時に cofinal にすることは別問題である。

### 2.2 split bad subgroup 上での minimal chief reduction

bad witness (g\in GT(M)) が存在すると仮定する。まず任意の bad subgroup を (1.5) で split bad subgroup に替え、split bad subgroup の中から ([G:K]) が最小のものを選ぶ。(K\le H\le M) で (H>K) とする。(H) が bad なら、その分離 subgroup
\[
 H^{\rm sp}=(H\cap F)\times(H\cap Z)
\]
は (K^{\rm sp}=K) を含む。しかも (H^{\rm sp}>K): もし equality なら、(H) の各 element の (F)-projection は (K\cap F)、(Z)-projection は (K\cap Z) に入り、(H\le K) となるからである。よって ([G:H^{\rm sp}]<[G:K]) であり、最小性に反する。

従って every proper overgroup (H>K) is good. ここで (M/K) の normal subgroup のうち、(B_3/K) の conjugation で不変な nontrivial block を一つ、包含極小のもの (V) として取る。その逆像を同じ (H) とすると、
\[
 K\trianglelefteq H\le M,qquad H/K=V
 \tag{2.1}
\]
で、(H/K=V) は (B_3/K)-stable な chief block である。有限群の minimal normal decomposition では simple factors が (B_3/K) の作用で一つの orbit をなすため、抽象群として characteristically simple（elementary abelian (p)-group または同型 simple group の direct power）になる。(H) では (g) が survive し、(K) で初めて fail する。この B3-stable chief reduction 自体は成立する。

しかし (V) は、

* elementary abelian (p)-group（任意の prime (p)）、
* nonabelian simple group の direct power、
* central cyclic layer の chief factor、

のいずれも排除されていない。(K\le M) という条件は (K) の下の finite quotient の種類を有限個に制限しない。

## 3. index-3 quotient から (p=3) は出ない

`sol/sol_reply_151_finish.md:45-56` の target ledger で
\[
 A=A_{\rm ar}\le P_M\le GT(M),
 \qquad P_M/A\simeq C_3
 \tag{3.1}
\]
が使われている（ここで (P_M) は target に実現する像）。これは「outside target が一つあれば全 648 が A 型」という有用な二分法だが、(2.1) の (V=H/K) の素数を決める情報ではない。

理由は domain が違うからである。

* (P_M/A) は (GT(M)) の shadow/arithmetical image の quotient。
* (V=H/K) は (PB_3/K) の source quotient の minimal normal subgroup。
* reduction の非全射性は、一般には (V) を係数とする nonabelian extension/marked-orbit obstruction であって、(V\to P_M/A) という homomorphism ではない。

従って (P_M/A=C_3) から (V) が (3)-group、あるいは (H^1(-,V)), (H^2(-,V)) が (3)-primary、とは推論できない。p-primary reduction を言うには、少なくとも obstruction class を target quotient へ送る自然変換
\[
 \partial_K:\mathcal E(K,H)\longrightarrow P_M/A
 \tag{3.2}
\]
と、(p\ne3) 成分を消すことを証明する必要がある。この (partial_K) は既存の hexagon/reduction 定義には現れない。

### 3.1 Transfer と Schur--Zassenhaus の正しい範囲

Schur--Zassenhaus は (V\trianglelefteq E) が Hall subgroup、すなわち
\(gcd(|V|,|E/V|)=1\) のときに complement を与える。これは特定の extension が split する条件であって、(P_M/A) の order 3 が (V) の prime を 3 にする条件ではない。transfer も、係数 prime が relevant quotient の order を割らない場合の (H^1/H^2) 消滅を与え得るだけである。

実際、central cyclic layer の既存候補
\[
 N_5^{\rm cyc}=\ker\beta_5,qquad PB_3/N_5^{\rm cyc}\simeq C_5,qquad c\mapsto t
 \tag{3.3}
\]
は `sol/sol_reply_151_finish.md:170-185` に明記されている。これは (P_M/A\simeq C_3) という target bookkeeping と同じ (M) の下に存在する正規 refinement であり、source 側には明白な (p=5) central chief type がある。k=5 の有限窓が all-pass だったとしても、それはこの type が global に harmless である定理ではない。

「index 3 だけでは p=3 を強制できない」ことの抽象的な反例も簡単に書ける。\(X=C_2\times C_3\), (A=C_2\times1\) とし、(X/A=C_3) とする。source extension
\[
 1\to C_5\to E:=C_{25}\times C_3\times C_2
 \to C_5\times C_3\times C_2\to1
 \tag{3.4}
\]
を取り、
\(\pi:E\to X\), \(\pi(u,t,s)=(s,1)) と置く。target quotient は (C_3) のままだが、image は (A) であり、missing coset は (C_3\setminus\{1\})、source chief factor は (C_5) である。この (pi) は GT reduction そのものだと主張しているのではない。むしろ (3.1) だけから (p=3) を導く any purported argument が、source/target を結ぶ追加公理なしには成立しないことを示す countermodel である。

さらに (PB_3) の pure free factor (F_2) は arbitrary finite 2-generated quotients を持つので、M 以下の refinements には (p\ne3) および nonabelian chief types が実際に作れる。例えば epi \(\varphi:F_2\twoheadrightarrow A_5\) を取り、
\[
 A_5^{\rm core}:=M\cap F_2\cap
 \bigcap_{\beta\in B_3}\beta(\ker\varphi).
 \tag{3.5}
\]
とする。有限指数 subgroup の orbit は有限なので、右辺は有限個の交わりであり、(B_3)-stable finite-index normal subgroup である。また (A_5^{\rm core}\le\ker\varphi) だから (F_2/A_5^{\rm core}\longrightarrow woheadrightarrow A_5) である。任意の (r) に対し (C=M\cap Z=\langle c^r\rangle) と置けば、
\[
 K_{A_5}:=A_5^{\rm core}\times C\le M
 \tag{3.6}
\]
は central-split (B_3)-normal refinement であり、(G/K_{A_5}) は (A_5) を quotient に持つ。したがって chief-factor 分類を (3)-groups に限定するには、このような pure constructions を排除する追加の GT-specific theorem が必要である。

## 4. X_s thread と (N_r^{\rm cyc}) の交差

### 4.1 既存の central counterexample は cofinality を壊す

既存 thread は
\[
 n_s=\operatorname{lcm}(36,1,\dots,s),quad
 D_s=K^{(n_s)}\cap N_{S4},quad
 X_s=D_s\cap W\cap K_2
 \tag{4.1}
\]
であり、`sol/sol_reply_151_finish.md:150-168` は restricted dihedral subsystem で
\(\operatorname{Im}R_{X_s,M}=GT(M)\) と主張する。しかし同じ report の `:170-187` が、
\[
 L:=M\cap N_5^{\rm cyc},qquad c^2\notin L,qquad c^2\in X_s (\forall s)
 \tag{4.2}
\]
を記録している。ゆえに (X_s\nleq L) であり、(X_s) は all isolated refinements に cofinal ではない。これは (c\notin K) を無視した抽象的懸念ではなく、central order 5 の concrete isolated obstruction である。

### 4.2 交差で containment は直るが、全射性は直らない

自然な修理候補は
\[
 Y_{s,r}:=X_s\cap N_r^{\rm cyc}.
 \tag{4.3}
\]
である。特定の (L=M\cap N_5^{\rm cyc}) については (Y_{s,5}\le L) なので containment は得られる。しかし monotonicity は
\[
 \operatorname{Im}R_{Y_{s,r},M}
 \subseteq \operatorname{Im}R_{X_s,M}=GT(M)
 \tag{4.4}
\]
しか与えない。右辺が全 target であることから左辺の全射性は出ない。

この失敗は group theory の小さな model でも起こる。target を (T=\{0,1\}) とし、二つの refinement (S_1=S_2=T) から target への写像を identity、交差 refinement (S_{12}=\{0\}) からの写像を inclusion とする。各 (S_i\to T) は全射だが、交差は 0 しか持たない。GTSh では (S_i) が allowed marked pairs、(S_{12}) が両方の equations を同時に課した pair set に対応するので、surjectivity-preserving pullback theorem が別途ない限り、この model を排除できない。

従って (X_s\cap N_r^{\rm cyc}) の family を B 証明書に昇格するには、各 (s,r) について次を証明しなければならない。

\[
  \forall g\in GT(M)\ \exists\text{ a marked lift in }GTSh(X_s\cap N_r^{\rm cyc},M),
  \tag{4.5}
\]

しかも arbitrary pure factor (A\le M\cap F_2) に対し、ある (s,r) で (X_s\cap N_r^{\rm cyc}\le A\times\langle c^r\rangle) を保証しなければならない。既存の all-pass equation は (4.5) も pure cofinality も与えていない。

### 4.3 pure (A_5) refinement は (X_s) の外側に残る

(3.5)--(3.6) の (K_{A_5}) は (c)-layer を分離した pure refinement である。`sol/sol_reply_151_finish.md:156-163` の factorization claim
\[
 PB_3/(D_s\cap W)\simeq G_{n_s}\times E
 \tag{4.6}
\]
では、(G_{n_s}) は dihedral-derived の solvable factor、(E) の nonabelian simple factor は PSL((2,8)) と記録され、残る (K_2) は split (c)-parity の unique (C_2)-lift とされている。これをそのまま受け入れるなら (PB_3/X_s) は solvable factors と PSL((2,8)) だけを composition factor に持ち、(A_5) quotient を持たない。もし (X_s\le K_{A_5}) なら
\[
  PB_3/X_s\twoheadrightarrow PB_3/K_{A_5}\twoheadrightarrow A_5
 \tag{4.7}
\]
となるので矛盾する。従って (X_s\nleq K_{A_5})。

ここで (4.6) の (K_2) factor を独立に fixed していないなら、それ自体が未閉鎖点である。しかしどちらの読みでも、(X_s) thread から arbitrary pure quotient の cofinality は得られない。(4.6) の factorization を証明しても (A_5) construction を排除する別の theorem が必要である。

## 5. 何が証明でき、何が残るか

### 証明できた補題

* **Central-split refinement lemma:** bad (K\le M) から bad (K^{\rm sp}=(K\cap F)\times(K\cap Z)\le K) を作れる。
* **Central warning:** (c\notin K) のとき full quotient は central (C_r)-extension であり、(B_3/\langle c\rangle=C_2*C_3) の (H^2) 式を直入れできない。
* **Minimal-chief reduction:** split bad subgroups の最小 index を選べば、(K<H\le M) で (H/K) minimal normal、(H) は survive、(K) は fail という一段 obstruction にできる。
* **Isolated witness:** Prop. 3.14 と reduction monotonicity により、その badness は isolated refinement に移せる。

### 証明できないこと（明示的障害）

* (P_M/A=C_3) から (H/K) の prime を (3) に限定すること。source chief factor と target arithmetic quotient の間の natural obstruction map が欠けている。
* (X_s\cap N_r^{\rm cyc}) の reduction 全射性。個々の (X_s) の全射性から intersection の全射性は従わない。
* (X_s\cap N_r^{\rm cyc}) の arbitrary pure (A\le F_2) に対する cofinality。(3.5) の (A_5) core は concrete pure refinement type を残す。

### B3-B terminal に必要な最小追加定理

次のどちらかが必要である。

1. **Chief absorption theorem:** central-split minimal bad (K<H) に対する (V=H/K) が必ず (C_3)-module であり、(H^1/H^2) の obstruction が (P_M/A) の C3 class と同一視でき、さらに pure (A_5) 等を absorption theorem が排除する。
2. **Global cofinal lifting theorem:** arbitrary (A\le M\cap F_2) と central exponent (r) に対し、ある explicit isolated (L\le A\times\langle c^r\rangle) を構成し、全 (g\in GT(M)) の lift を (4.5) 型に証明する。これは (X_s) の restricted factorizationを交差するだけでは足りない。

逆に A terminal は、上の未閉鎖 cell の一つで (g\notin\operatorname{Im}\mathcal S(K,M)) を明示すれば直ちに得られる。有限 prefix all-pass、central (C_5) の存在、または chief type の候補列挙だけでは A/B のどちらにもならない。

## 6. 監査結論

\[
 \boxed{
 \begin{array}{l}
 \text{central separation and minimal-chief reduction: PROVED on paper;}\\
 \text{index-3 }\Rightarrow p=3: \text{FALSE as an inference;}\\
 X_s\cap N_r^{\rm cyc}\text{ preserves surjectivity/cofinality: NOT PROVED and generally false;}\\
 \text{global B3-B: UNKNOWN (no fabricated terminal claim).}
 \end{array}}
\]

根拠の主な固定箇所は、(PB_3=F_2\times\langle c\rangle) と (N_{F_2},N_{\rm ord}) の定義（`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:79-90,500-516`）、arbitrary (N) に対する simplified hexagon（同 `:560-590`）、isolatedization（`papers/txt/2401.06870-gt-shadows-gentle-version.txt:1404-1430`）、target index-3 / global cofinality requirement（`sol/sol_reply_151_finish.md:45-56,150-187`）である。local GAP は使用していない。
