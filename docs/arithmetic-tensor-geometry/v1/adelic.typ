// 算術的テンソル幾何学 入門   |   第1版   |   Typst 0.14.2
// 組版例  typst compile --pdf-standard 2.0 adelic.typ adelic.pdf
// 外部画像・パッケージなし。和文には Windows の游明朝と游ゴシックを使用。
#set document(title: "補講　アデール的比較定理", author: "Sol / 影工房", description: "本書15頁　対角行列からアデール的比較定理を読む")
#let ink = rgb("#132D41")
#let sea = rgb("#006965")
#let ice = rgb("#EAF5F2")
#let clay = rgb("#AF472B")
#let sand = rgb("#FAF1E7")
#let dim = rgb("#445E6C")
#let fog = rgb("#EFF3F6")
#let rule = rgb("#B5C8CD")
#let serif = ("Libertinus Serif", "Yu Mincho", "BIZ UDMincho")
#let sans = ("Segoe UI", "Yu Gothic", "BIZ UDGothic")
#let ui(body, size: 9pt, color: ink, heavy: true) = text(font: sans, size:size, weight: if heavy {"bold"} else {"medium"}, fill:color, body)
#let num(n) = if n < 10 {"0"+str(n)} else {str(n)}
#let pn() = counter(page).get().first()
#set page(width:176mm,height:250mm,margin:(x:17mm,top:20mm,bottom:18mm),header:context [
 #ui[算術的テンソル幾何学　入門] #h(1fr) #ui("補講　 /　 アデール的比較定理",color:sea)
 #v(1pt)
 #line(length:100%,stroke:0.6pt+rule)
],footer:context [
 #line(length:100%,stroke:0.45pt+rule)
 #v(2pt)
 #ui[影工房　 /　 数学講義ノート] #h(1fr) #ui(num(pn()),size:10pt,color:sea)
])
#set text(font:serif,lang:"ja",size:10.9pt,fill:ink)
#set par(justify:true,leading:0.89em,spacing:0.89em)
#set math.equation(numbering:none)
#show math.equation: set text(font:("New Computer Modern Math", "Yu Mincho"), size:11.8pt)
#show math.equation.where(block:true): set block(above:10pt, below:10pt)
#show strong: it => ui(it.body,size:10.5pt,color:ink)
#show heading.where(level:1): it => block(above:0pt,below:12pt)[#ui(it.body,size:19pt)]
#let startpage(id,title) = {
  pagebreak()
  ui(id, size:9.6pt, color:clay)
  v(6pt)
  heading(level:1,title)
}
#let sub(title) = block(above:15pt,below:8pt)[#ui(title,size:12.1pt,color:sea)]
#let note(tag,body,warm:false) = block(width:100%,inset:(x:10pt,y:8pt),radius:3pt,fill:if warm {sand} else {ice},above:9pt, below:8pt)[
 #set text(size:10.3pt)
 #set par(leading:0.75em,spacing:5pt)
 #ui(tag,size:9.6pt,color:if warm {clay} else {sea}) #h(4pt) #body
]
#let ask(n,body) = {
  v(1fr)
  note("練習 "+num(n),body,warm:true)
}
#let tb(cols,..cells) = {
  set text(size:10.1pt)
  set par(leading:0.65em)
  table(columns:cols,align:(x,y)=> if x==0 {left+horizon} else {center+horizon},inset:(x:6pt,y:5pt),stroke:none,
   fill:(x,y)=>if y==0 {ink} else if calc.odd(y){fog} else {ice},
   ..cells.pos().enumerate().map(p=>if p.first() < cols.len() {ui(p.last(),color:white,size:9.3pt)} else {p.last()}))
}
#let pt(x,y,txt,fill:sea,rad:10pt) = place(top+left,dx:x - rad,dy:y - rad,
 circle(radius:rad,fill:fill,stroke:0.7pt+white,inset:0pt)[#align(center+horizon,ui(txt,color:white,size:9pt))])
#let wire(x,y,u,w,color:sea,th:1.3pt) = place(top+left,line(start:(x,y),end:(u,w),stroke:th+color))
#let tag(x,y,label,color:dim,sz:9pt) = place(top+left,dx:x,dy:y,ui(label,size:sz,color:color))
#let panel(height,body) = block(width:100%,height:height,fill:fog,radius:4pt,above:9pt,below:9pt,body)
#let label(txt) = ui(txt,size:9.6pt,color:sea)
// 表紙と本文で同じページ番号を使用
// 初版
#ui("補講 03　 /　 本書 5 頁・12 頁・15 頁",size:9.6pt,color:clay)
#v(6pt)
= 法 2 で同じに見える二つの行列
補講 02 の二枚の表を、今度は $ell(x,y)=x+a y$ で縮約します。二枚目は右下だけが 1 なので、重み $a$ がそのまま答えの右下に現れます。
$ mat(1,0;0,0) + a mat(0,0;0,1) = mat(1,0;0,a) = T_a . $
#sub("右下に 2 を書くか、4 を書くか")
$ T_2=mat(1,0;0,2) , quad T_4=mat(1,0;0,4) . $
どちらも有理数上の階数は 2 です。成分を 2 で割った余りに置き換えると、右下が消えて、両方とも階数 1 になります。2 と 4 の違いをどう読み取ればよいでしょうか。
#note("2 進絶対値")[整数に因数 2 が一つ増えるたびに、2 進絶対値は半分になります。$abs(2)_2=1/2$、$abs(4)_2=1/4$ です。4 のほうが 2 進の意味で 0 に近いのです。]
#sub("二つの対角成分を別々に測る")
行と列を距離 1 の二点に置きます。原稿の定理 A.1 で係数の重みを $λ=2$ とします。対数は本書に合わせて底を 2 とします。この対角行列では、2 進の測定値は次の式で計算できます。
$ P_2(T_a) = log_2 (abs(1)_2^2+abs(a)_2^2) = log_2 (1+abs(a)_2^2) . $
#tb((0.85fr,1fr,1fr,1.65fr),[行列],[法 2 の階数],[$abs(a)_2$],[2 進の測定値],[$T_1$],[2],[1],[$log_2 (1+1)=1$],[$T_2$],[1],[$1/2$],[$log_2 (5/4)≈0.322$],[$T_4$],[1],[$1/4$],[$log_2 (17/16)≈0.087$])
#sub("式の中で何を足したか")
$T_2$ で試しましょう。まず対角成分 1 と 2 の 2 進絶対値を取ります。次にそれぞれを二乗してから足し、最後に対数を取ります。
$ (1,2) arrow.r (1,1/2) arrow.r 1^2 + (1/2)^2 = 5/4 arrow.r log_2 (5/4) . $
#v(1fr)
#note("読み方",warm:true)[右下が 2 のときより、4 のときのほうが、測定値は小さくなります。法 2 で消えた右下の成分が、どの程度 0 に近いかが数値に表れています。]
#startpage("補講 03　 /　 計算例","一つの行列をすべての場所で測る")
$T_2=mat(1,0;0,2)$ を追います。「場所」とは、ここでは数の大きさの測り方です。通常の絶対値の場所を $∞$、各素数 $p$ に対応する場所を $p$ と書きます。
#sub("まず、比較の基準をそろえる")
距離 1 の二点に置いた行列の大域的な値は $H(T_2)=log_2 (op("rank") T_2)=1$ です。さらに係数の大きさ $F_v$ を使い、各場所で次の差を取ります。
$ D_v=underbrace(1+2log_2 F_v, "その場所での上限") - underbrace(P_v, "実際の測定値") . $
#sub("2 進の場所")
$F_2$ は成分の 2 進絶対値の最大値なので $max(1,1/2)=1$ です。前頁の値を引けば、差は $D_2=1-log_2 (5/4)=log_2 (8/5)$ です。奇素数 $p$ では $abs(2)_p=1$ なので、$F_p=1$、$P_p=1$、差は 0 になります。
#sub("通常の絶対値の場所")
ここでは $F_∞=sqrt(1^2+2^2)=sqrt(5)$ です。原稿の直和の規則では、距離 1 に $λ/2$ が加わり、尺度が 2 になります。今度は絶対値をそのまま足し、対数を取ってから 2 倍します。
$ P_∞=2 log_2 (abs(1)_∞+abs(2)_∞)=2 log_2 3=log_2 9 . $
#tb((1fr,0.9fr,1.1fr,1fr,1.15fr),[場所],[$F_v$],[上限],[$P_v$],[差 $D_v$],[2 進],[1],[1],[$log_2 (5/4)$],[$log_2 (8/5)$],[奇素数],[1],[1],[1],[0],[通常],[$sqrt(5)$],[$log_2 10$],[$log_2 9$],[$log_2 (10/9)$])
#note("定理の不等式")[差を合計すると $log_2 (8/5)+log_2 (10/9)=log_2 (16/9)$ です。高さ $h$ は $log_2 sqrt(5)$ なので、確かに
$ log_2 (16/9) ≤ 2h(T_2) = log_2 5 . $]
#v(1fr)
#ui("数体について",size:9.2pt,color:sea) #text(size:9.5pt)[原稿に合わせて $K=QQ(i)$ で考えます。同じ素数の上にある場所をまとめると、重みの和は 1 です。この例の成分は有理数なので上表が使えます。]
#startpage("補講 03　 /　 定理 A.1 の読み方","各場所で生じる差の総和を抑える")
前頁では、直和の規則だけで各場所の値を計算できました。三つ以上の添字を持つテンソルにも使えるように、どのような測定法が存在するかを述べるのが定理 A.1 です。
#sub("定理の中心となる二つの主張")
実数への埋め込みを持たない数体 $K$ を取り、テンソルの各因子を平面上の点に置きます。配置と構造を測る共通の $H$ があり、各 $λ>0$ に対して各場所 $v$ に測定法 $P_v$ の確率分布を選べます。$H$ も $P_v$ も、テンソル積を取ると値が足し算になります。同じ測定法で、以下の二つがすべての零でない $T$ に対して成り立ちます。
#note("1　各場所に上限がある")[
$ D_v(T)= H(T)+λ log_2 F_v(T) - P_v(T) ≥ 0 . $
$F_v$ は通常の場所では各成分の絶対値を二乗して足した値の平方根、有限の場所では全成分の絶対値の最大値です。]
#note("2　差の合計にも上限がある")[
$ sum_v n_v bb(E)_v [ D_v(T) ] ≤ λ h(T), quad h(T) = sum_v n_v log_2 F_v(T) . $
$n_v$ は局所次数を $K$ の次数で割った重みです。$bb(E)_v$ は場所 $v$ を固定して、測定法の選び方について平均する記号です。前頁の対角行列ではどの選び方でも同じ値が出ます。]
#sub("どんなときに役立つのか")
たとえば、いくつかの素数について差の下限が分かっているとします。ほかの場所の差も非負なので、分かった分だけ足し、$λ$ で割れば、係数の高さに下限が付きます。前頁の 2 進の値だけでも $h(T_2)≥frac(1,2) log_2 (8/5)$ と言えます。
#sub("一つの数なら積公式に戻る")
零でない数 $c$ では $H(c)=0$、$P_v(c)=λ log_2 abs(c)_v$。原稿の大域不等式 $sum_v n_v (bb(E)_v P_v - H) ≥ 0$ を $c$ と $1/c$ に使うと、$sum_v n_v log_2 abs(c)_v=0$ が得られます。
#v(1fr)
#line(length:100%,stroke:0.45pt+rule)
#text(size:9.2pt,fill:dim)[#link("https://raw.githubusercontent.com/openai/math/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf#page=6")[#underline[OpenAI, Adelic comparison for tensors and Hodge filtrations, pp. 5–7, 定理 A.1]]。原稿の自然対数を底 2 に換算。例題は原稿 7 頁の例を具体化しました。]
