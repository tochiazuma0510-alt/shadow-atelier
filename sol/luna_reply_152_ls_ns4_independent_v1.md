# Luna reply 152 — independent Lochak–Schneps audit of the (N_{S4}) factor

判定: **54 行中、第一式は 54/54、第二式は 6/54、両式同時は 6/54。48 行は Corollary 1.8 の必要条件に失敗する。** したがって「54 全てが arithmetic」という短路は成立せず、6 行だけが LS 条件を通過する（通過は arithmetic の証明ではない）。

## 1. Paper/convention audit

`papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` の物理 PDF p.6 を画像化して目視確認した。Corollary 1.8 は (3mid N_{\rm ord}) のとき、

\[
f=\theta(g)^{-1}g,
\qquad
fx^m=\begin{cases}
\tau(h)^{-1}h&(2m+1\equiv1\pmod3),\\
\tau(h)^{-1}xyh&(2m+1\equiv-1\pmod3)
\end{cases}
\]

を genuine shadow の必要条件としている。定義式そのものも物理 p.9 (1.22)–(1.23) を画像で目視し、

\[
\theta(x)=y,\quad\theta(y)=x,\qquad
\tau(x)=y,\quad\tau(y)=y^{-1}x^{-1}
\]

を採用した。

## 2. Independent replay

追加した [check_ls_ns4_independent_v1.py](/C:/Users/81905/Desktop/shadow-atelier/search/check_ls_ns4_independent_v1.py) は既存の `crosscheck/` 実装を import せず、GF(8)、(\mathbf P^1(\mathbf F_8))、指定行列

```text
S=[[1,0],[1,1]], T=[[4,3],[1,5]],
X=(ST^{-1})^2, Y=S^{-1}XS
```

から (G=\langle X,Y\rangle)（order 504）、(X) の order 9、canonical BFS word table 全 504 元を再構築した。`search/certs/s4_settled54_v2_20260812.json` の lossless な 54 `(m,f_word)` 行を一行ずつ読み、各式について (g,h\in G) 全 504 元を総当たりした。実行コマンドは次の通り。

```text
python search/check_ls_ns4_independent_v1.py
```

結果は次の通り。

| quantity | count |
|---|---:|
| exact rows replayed | 54 |
| first equation has a solution | 54 |
| second equation has a solution | 6 |
| both equations have solutions | 6 |
| both-equation failures | 48 |
| first-equation solution multiplicity | 8 for each of 54 |
| second-equation multiplicity | 9 for each of 6; 0 for each of 48 |

両式を通過した行は cert の row index で `0, 1, 22, 23, 52, 53`、すなわち

```text
(m=0, f_word=[]),
(m=8, f_word=[]),
(m=3, f_word=[x,y,y,y,x]),
(m=5, f_word=[x,y,y,y,x]),
(m=2, f_word=[x,x,x,y^-1,x^-1,y,y,y]),
(m=6, f_word=[x,x,x,y^-1,x^-1,y,y,y]).
```

## 3. Meaning for (M=K^{(9)}\cap N_{S4}) and the 648 cells

Corollary 1.8 is a necessary condition: an (N_{S4})-shadow among the 48 failures is not genuine (hence not arithmetic). For a roof shadow at (M), the reduction map

\[
R_{M,N_{S4}}:GT(M)\longrightarrow GT(N_{S4})
\]

preserves genuineness. Therefore any (M)-shadow whose (N_{S4}) image is one of these 48 rows is ruled out immediately: a genuine lift would reduce to a genuine (N_{S4})-shadow, contradicting the failed finite equation.

This does **not** by itself rule out all 648 “outside” roof cells. The present inputs do not provide a complete, pinned projection table showing that every one of those 648 cells lands in the 48 bad (N_{S4}) rows; the 648 split is itself recorded elsewhere as conditional. The exact safe conclusion is therefore: 48/54 (N_{S4}) images are LS-obstructed; 6/54 remain undecided; all roof cells over the 48 images inherit the obstruction; an all-648 statement needs the missing reduction-fibre coverage (or a direct roof-level LS replay). If all 54 had passed, this route would have been negative; they do not.

## 4. Digests

```text
certificates/S4.v2.json                              c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d
search/certs/s4_settled54_v2_20260812.json           6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38
canonical 54-row projection                         78bc91fbcab048bab474eaf284f5ab04478eddf5ecfb94dac927258b60cca176
papers/2405.11725-nonabelian-quotients-gt-elementary.pdf
                                                       dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3
search/check_ls_ns4_independent_v1.py                d73edb4545f58563055519c1095a75e3655bd973c100730079312477f00621da
```

格付けは finite independent replay / raw receipt であり、Lean verified ではない。
