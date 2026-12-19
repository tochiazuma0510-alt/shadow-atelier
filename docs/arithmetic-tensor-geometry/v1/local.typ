// 算術的テンソル幾何学 入門   |   第1版   |   Typst 0.14.2
// 組版例  typst compile --pdf-standard 2.0 local.typ local.pdf
// 外部画像・パッケージなし。和文には Windows の游明朝と游ゴシックを使用。
#set document(title: "補講　局所線形写像", author: "Sol / 影工房", description: "教科書の5頁と8頁をつなぐ例題")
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
 #ui[算術的テンソル幾何学　入門] #h(1fr) #ui("補講　 /　 局所線形写像",color:sea)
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
#ui("補講  1　 /　 本書 5 頁",size:9.6pt,color:clay)
#v(6pt)
= 「局所」と「線形」を分けて読む
紙を三枚用意し、それぞれに $A,B,C$ と書きます。一枚ごとに、その紙の数字をどう変えるか決めます。まず、テンソルの一つの項を見ます。
#panel(110pt)[
 #for (x,t,pre,post,how) in ((67pt,"A","2, 3","2, 3","そのまま"),(201pt,"B","4, 1","1, 4","順序を交換"),(335pt,"C","5, 2","7","足し合わせる")){
      tag(x - 4pt,8pt,t,color:sea,sz:10pt)
      place(top+left,dx:x - 46pt,dy:25pt,block(width:92pt,height:21pt,fill:white,radius:3pt,align(center+horizon,ui(pre,size:10pt))))
      place(top+left,dx:x - 52pt,dy:52pt,block(width:104pt,align(center,ui("↓  "+how,color:dim,size:9pt))))
      place(top+left,dx:x - 46pt,dy:75pt,block(width:92pt,height:23pt,fill:sea,radius:3pt,align(center+horizon,ui(post,color:white,size:10pt))))
  }
]
#sub("局所　　どの数字を使ってよいか")
$C$ は自分の紙の5と2を足して7を出せます。$B$ の紙を見て「4があれば足し、なければ引く」と切り替えることはできません。ほかの紙の数字を変えても、$C$ が自分の紙に施す規則は同じです。
#sub("線形　　どんな計算をしてよいか")
$C$ の規則を $ell(u,v)=u+v$ と書きます。これは行列 $mat(1,1)$ を列ベクトルに掛ける計算です。入力を2倍すると出力も2倍で、二つの入力を先に足しても、別々に処理してから足しても結果は同じです。
$ ell(10,4)=14, quad ell(5,0)+ell(0,2)=5+2=ell(5,2). $
一般に $L(a u+b v)=a L(u)+b L(v)$ がどんな数 $a,b$ と入力ベクトル $u,v$ にも成り立つことを線形といいます。
#note("自分で判定")[自分の二つの数を掛ける $f(u,v)=u v$ は局所的にはできます。線形でしょうか。$(5,2)$ を2倍にすると、出力は10から40へと4倍になるので、線形ではありません。]
#sub("小問　　入力が変わったら")
上の図で $C$ の紙を $(5,2)$ のままにして、$B$ の紙だけを $(9,3)$ に替えます。出力はどう変わるでしょうか。

答えは $B$ が $(3,9)$、$C$ は7のままです。これが「局所」の意味です。
#v(1fr)
#note("教科書の式")[$L_A ⊗ L_B ⊗ L_C$ は「三枚の紙で、それぞれ決めた行列を使う」という意味です。テンソルが何項もあるときは、同じ操作を全項に行い、結果を足します。] 
#startpage("補講  2　 /　 本書 5 頁から 8 頁へ","なぜ A だけが番号を比べられる？")
#sub("5 頁　　C の番号を消す")
番号1は $e_1=(1,0)$、番号2は $e_2=(0,1)$ で表します。$C$ で前頁の足し算を使うと、$ell(e_1)=1$、$ell(e_2)=1$。二つの異なる入力が同じ数1になります。
#tb((1.05fr,0.8fr,1fr),[もとの項],[$C$ だけに足し算],[残る項],
 [$e_1 ⊗ e_1 ⊗ e_1$],[$1+0=1$],[$e_1 ⊗ e_1$],
 [$e_2 ⊗ e_2 ⊗ e_2$],[$0+1=1$],[$e_2 ⊗ e_2$])
二行の結果を足すと $e_1 ⊗ e_1+e_2 ⊗ e_2=I_2$。数の1は掛けても変わらないので、$C$ にあった番号だけが消えました。
#sub("8 頁　　A に二本の配線がある")
#panel(69pt)[
 #wire(50pt,34pt,198pt,34pt)
 #wire(198pt,34pt,352pt,34pt,color:clay)
 #pt(50pt,34pt,"B") #pt(198pt,34pt,"A") #pt(352pt,34pt,"C")
 #tag(95pt,12pt,"番号 i を共有",color:sea)
 #tag(246pt,12pt,"番号 j を共有",color:clay)
 #tag(36pt,50pt,"i のみ") #tag(178pt,50pt,"組 (i, j)") #tag(338pt,50pt,"j のみ")
]
$A$ の手元には最初から組 $(i,j)$ があります。$A$ は自分の四つの基底を次の表のように変換します。$B,C$ はそのままです。
#tb((0.9fr,0.9fr,1.25fr),[$A$ の入力],[$A$ の出力],[三点に残る番号],
[$(1,1)$],[$e_1$],[$(1,1,1)$],
[$(1,2)$],[零ベクトル],[項全体が消える],
[$(2,1)$],[零ベクトル],[項全体が消える],
[$(2,2)$],[$e_2$],[$(2,2,2)$])
#note("なぜ線形？")[四つの組を上から順に並べると、$A$ の操作は一つの固定行列です。
$ mat(1,0,0,0;0,0,0,1) vec(a,b,c,d)=vec(a,d). $
四つの欄から一番目と四番目を抜き出すだけです。番号は欄の名前で、$a,b,c,d$ は欄の中の数です。]

