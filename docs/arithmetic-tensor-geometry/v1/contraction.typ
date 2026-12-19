// 算術的テンソル幾何学 入門   |   第1版   |   Typst 0.14.2
// 組版例  typst compile --pdf-standard 2.0 contraction.typ contraction.pdf
// 外部画像・パッケージなし。和文には Windows の游明朝と游ゴシックを使用。
#set document(title: "補講　縮約", author: "Sol / 影工房", description: "本書5頁　縮約を一マスずつ追う")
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
 #ui[算術的テンソル幾何学　入門] #h(1fr) #ui("補講　 /　 縮約",color:sea)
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
#ui("補講 02　 /　 本書 3 頁・5 頁",size:9.6pt,color:clay)
#v(6pt)
= 縮約で、どの数字を足すのか
本書5頁の例では、$A$ が行、$B$ が列、$C$ が何枚目かを表します。$C$ に使う規則は $ell(u,v)=u+v$ です。行と列を決めて、二枚の同じ場所にある数字を一つずつ取ります。
#let sheet(title,a,b,c,d) = align(center)[
 #ui(title,color:sea,size:10pt)
 #v(6pt)
 #grid(columns:(40pt,40pt), rows:(30pt,30pt),gutter:2pt,
 ..(a,b,c,d).enumerate().map(pair=>block(width:40pt,height:30pt,fill:if pair.first()==0{clay}else{fog},radius:2pt,align(center+horizon,ui(pair.last(),size:13pt,color:if pair.first()==0{white}else{ink})))))
]
#v(6pt)
#grid(columns:(1fr,24pt,1fr,24pt,1fr),align:center+horizon,
 sheet("1 枚目　C = 1","1","0","0","0"), [#v(18pt)#ui("＋",size:14pt)],
 sheet("2 枚目　C = 2","0","0","0","1"), [#v(18pt)#ui("＝",size:14pt)],
 sheet("縮約した結果","1","0","0","1"))
#v(7pt)
#note("色の付いた左上")[1枚目の左上は1、2枚目の左上は0です。$ell(1,0)=1+0=1$ なので、答えの左上に1を書きます。次は右下を見てください。$ell(0,1)=0+1=1$ です。]
#sub("なぜ C が式から消えるのか")
右上と左下はどちらも $0+0=0$。四つのマスを埋めると、一枚の表が完成します。元の数字を探すには「行・列・何枚目」が必要でした。答えの表では「行・列」だけで場所が決まります。
$ S_(i j)=underbrace(T_(i j 1), "1 枚目")+underbrace(T_(i j 2), "2 枚目") . $
#sub("教科書の記号で同じ操作を読む")
$ I ⊗ I ⊗ ell $
左の二つの $I$ は「行と列はそのまま」、$ell$ は「二枚の値を一つにまとめる」です。$C$ に関する情報は、足し算の結果に反映されています。たとえば左上が1という答えだけからは、元が $(1,0)$ か $(0,1)$ かは分かりません。
#v(1fr)
#note("練習　　重みを変える",warm:true)[同じ二枚で $ell(u,v)=2u-v$ を使うと、左上は $2 times 1-0=2$ です。右下はどうなりますか。#linebreak()
 #v(4pt)
 #ui("答え",color:clay)　$2 times 0-1=-1$。右上と左下は0です。このように、決めた重みで二枚を足し合わせるのも縮約です。]
