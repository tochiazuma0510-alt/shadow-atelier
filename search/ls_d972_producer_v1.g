# ls_d972_producer_v1.g
# Fresh producer for the Lochak--Schneps audit at M=K^(9) intersection N_S4.
# It reads no prior certificate. Redirect stdout outside the repository and
# give the bytes between LS_D972_JSON_BEGIN/END to the Python checker.
# GAP right action is used. Paper products are evaluated by AbstractProd.
# theta(x)=y, theta(y)=x; tau(x)=y, tau(y)=(x*y)^(-1).
# Explicit native-word pin: AbstractProd([x,y]) is GAP y*x, so paper
# tau(y)=y^-1*x^-1 is GAP x^-1*y^-1 = AbstractProd([x,y])^-1.
# The checker must likewise read paper f*x^m as GAP x^m*f and paper
# tau(h)^-1*x*y*h as GAP h*y*x*tau(h)^-1; this producer only emits rows.

Read("search/probe/wac_v1/gap_output_prelude.g");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

LSJ := function(xs)
  local r, i;
  if Length(xs)=0 then return ""; fi;
  r := xs[1];
  for i in [2..Length(xs)] do r := Concatenation(r, ",", xs[i]); od;
  return r;
end;;
LSP := function(p,n)
  return Concatenation("[", LSJ(List([1..n], i -> String(i^p))), "]");
end;;
LSArr := function(xs) return Concatenation("[", LSJ(xs), "]"); end;;

LSShift := function(p, off, n)
  return PermList(List([1..off+n], i ->
    if i <= off then i else off + ((i-off)^p) fi));
end;;
LSDirect := function(p, np, q, nq) return p * LSShift(q,np,nq); end;;

LSScan := function(qrec, ms)
  local G,D,theta,tau,z,elts,out,m,u,f,tf,ymf,tmf,t2mf,ga,gb,ok,i;
  G := qrec.G; D := DerivedSubgroup(G); elts := Elements(D); out := [];
  z := AbstractProd([qrec.x,qrec.y])^-1;
  theta := GroupHomomorphismByImages(G,G,[qrec.x,qrec.y],[qrec.y,qrec.x]);
  tau := GroupHomomorphismByImages(G,G,[qrec.x,qrec.y],[qrec.y,z]);
  if theta=fail or tau=fail then Error("LSScan: theta/tau map failure"); fi;
  for m in ms do
    u := 2*m+1;
    for i in [1..Length(elts)] do
      f := elts[i]; tf := Image(theta,f);
      if AbstractProd([f,tf]) <> Identity(G) then continue; fi;
      ymf := AbstractProd([qrec.y^m,f]);
      tmf := Image(tau,ymf); t2mf := Image(tau,tmf);
      if AbstractProd([t2mf,tmf,ymf]) <> Identity(G) then continue; fi;
      ga := qrec.x^u; gb := AbstractProd([f^-1,qrec.y^u,f]);
      ok := Size(Group(ga,gb)) = Size(G);
      if ok then Add(out,rec(m:=m,f:=f)); fi;
    od;
  od;
  return out;
end;;

g9 := MakeGn(9);;
if Size(g9.G)<>2916 or Lcm(Order(g9.x),Order(g9.y))<>18 then
  Error("LS producer: G9 anchor drift"); fi;
CheckGF8();;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);; Tperm := MatToPermGF8(Tmat);;
wperm := Sperm*Tperm^-1;; xp := wperm^2;; yp := Sperm^-1*xp*Sperm;;
Pg := Group(xp,yp);;
if Size(Pg)<>504 or Lcm(Order(xp),Order(yp))<>9 then
  Error("LS producer: PSL(2,8) anchor drift"); fi;

XM := LSDirect(g9.x,27,xp,9);;
YM := LSDirect(g9.y,27,yp,9);;
GM := Group(XM,YM);;
if Size(GM)<>1469664 or Lcm(Order(XM),Order(YM))<>18 then
  Error("LS producer: Q0/M order anchor drift"); fi;
ms := Filtered([0..17],m -> Gcd(2*m+1,18)=1);;
rows := LSScan(rec(x:=XM,y:=YM,G:=GM),ms);;
if Length(rows)<>972 then Error("LS producer: roof count drift ",Length(rows)); fi;

Print("LS_D972_JSON_BEGIN\n");
Print("{\"schema\":\"ls-d972-producer/v1\",\"paper\":\"2405.11725 Corollary 1.8 p.6\",");
Print("\"conventions\":{\"gap_right_action\":true,\"paper_product\":\"AbstractProd reversal\",\"theta\":\"x->y,y->x\",\"tau\":\"x->y,y->(xy)^-1\"},");
Print("\"q0_order\":1469664,\"q0_degree\":36,\"m_ord\":18,");
Print("\"q0_generators\":[",LSP(XM,36),",",LSP(YM,36),"],");
Print("\"factor_orders\":[2916,504],\"factor_degrees\":[27,9],");
Print("\"charming_m\":",LSArr(List(ms,String)),",");
Print("\"row_count\":972,\"rows\":[");
for i in [1..Length(rows)] do
  if i>1 then Print(","); fi;
  Print("{\"row\":",String(i),",\"m\":",String(rows[i].m),",\"f\":",LSP(rows[i].f,36),"}");
od;
Print("]}\nLS_D972_JSON_END\n");
QUIT;
