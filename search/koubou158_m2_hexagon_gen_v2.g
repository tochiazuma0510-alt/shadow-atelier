## koubou158 M2 sweep v3: convention-space exhaustive search for hexagon_1_coface_0(m=0).
## Per commander instruction 2026-08-22 ("machine decides the convention, not guesswork"):
## enumerate all combinations of 4 flagged ambiguities and let the m=0 SHA canary
## (against the frozen target6.base_gradient, entry_count=72,
## sha256=788fd8712f76a3ca254bb2179b5498fed3ca00e649ba0321ef297d2d985cc71e) pick the
## right one. Flags:
##   embed_dir       in {A,B}    -- f's letter1/letter2 -> x_ab/x_bc, or swapped
##   mirror          in {F,T}    -- s1<->s2 (and x_ab/x_ac/x_bc rebuilt from swapped s's)
##   pow_order_swap  in {F,T}    -- (x_ac x_bc)^m vs (x_bc x_ac)^m in H1's second bracket
##                                  (and correspondingly in H2)
##   outer_order_swap in {F,T}   -- H = A*B^-1 (literal) vs B^-1*A (swapped)
## 16 combinations total. For each: build H1(0,f) (and H2 for completeness), verify
## in PB3, rewrite into [x_ab,x_ac,x_bc] via GAP's own Reidemeister-Schreier
## (IsomorphismFpGroupByGenerators), print the rewritten word tagged by combo index.
## Python side (search/koubou158_M2_msweep_v3.py) pushes each through coface slot 0
## and runs the 3-stage canary.

FIXED_WORD := [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1];;

F := FreeGroup("s1","s2");;
fs1 := F.1;; fs2 := F.2;;
B3 := F / [fs1*fs2*fs1*(fs2*fs1*fs2)^-1];;
b1 := B3.1;; b2 := B3.2;;

WordFromFpElt := function(fpElt)
  local ext, out, i, gen, exp;
  ext := ExtRepOfObj(UnderlyingElement(fpElt));;
  out := [];;
  for i in [1,3..Length(ext)-1] do
    gen := ext[i];; exp := ext[i+1];;
    if exp > 0 then Append(out, ListWithIdenticalEntries(exp, gen));
    else Append(out, ListWithIdenticalEntries(-exp, -gen)); fi;
  od;
  return out;
end;;

MyPrintWord := function(tag, w)
  local s, x;
  s := tag;;
  for x in w do s := Concatenation(s, " ", String(x)); od;
  Print(s, "\n");
end;;

BuildOneCombo := function(comboIdx, embedDirB, mirror, powOrderSwap, outerOrderSwap)
  local sa, sb, xab, xac, xbc, PB3, idx, iso, f, xmab, xmbc, composite1,
    composite2, Apart, Bpart, H1, A2part, B2part, H2, m;
  if mirror then sa := b2;; sb := b1;; else sa := b1;; sb := b2;; fi;
  xab := sa^2;;
  xac := sb*sa^2*sb^-1;;
  xbc := sb^2;;
  PB3 := Subgroup(B3, [xab,xac,xbc]);;
  if Index(B3,PB3) <> 6 then
    Print("COMBO ", comboIdx, " BAD_INDEX ", Index(B3,PB3), "\n");;
    return;;
  fi;
  if embedDirB then
    f := One(B3);;
    for m in FIXED_WORD do
      if m = 1 then f := f*xbc;
      elif m = -1 then f := f*xbc^-1;
      elif m = 2 then f := f*xab;
      elif m = -2 then f := f*xab^-1;
      else Error("bad letter"); fi;
    od;
  else
    f := One(B3);;
    for m in FIXED_WORD do
      if m = 1 then f := f*xab;
      elif m = -1 then f := f*xab^-1;
      elif m = 2 then f := f*xbc;
      elif m = -2 then f := f*xbc^-1;
      else Error("bad letter"); fi;
    od;
  fi;
  m := 0;;  # canary is m=0 only
  xmab := xab^m;; xmbc := xbc^m;;
  if powOrderSwap then
    composite1 := (xbc*xac)^m;; composite2 := (xac*xab)^m;;
  else
    composite1 := (xac*xbc)^m;; composite2 := (xab*xac)^m;;
  fi;
  Apart := sa * xmab * f^-1 * sb * xmbc * f;;
  Bpart := f^-1 * sa * sb * composite1;;
  if outerOrderSwap then H1 := Bpart^-1 * Apart;; else H1 := Apart * Bpart^-1;; fi;
  A2part := f^-1 * sb * xmbc * f * sa * xmab;;
  B2part := sb * sa * composite2 * f;;
  if outerOrderSwap then H2 := B2part^-1 * A2part;; else H2 := A2part * B2part^-1;; fi;
  Print("COMBO ", comboIdx, " embedDirB=", embedDirB, " mirror=", mirror,
        " powOrderSwap=", powOrderSwap, " outerOrderSwap=", outerOrderSwap,
        " H1_IN_PB3=", H1 in PB3, " H2_IN_PB3=", H2 in PB3, "\n");;
  if (H1 in PB3) then
    iso := IsomorphismFpGroupByGenerators(PB3, [xab,xac,xbc]);;
    MyPrintWord(Concatenation("H1_WORD_COMBO", String(comboIdx)), WordFromFpElt(Image(iso,H1)));;
  fi;
  if (H2 in PB3) then
    iso := IsomorphismFpGroupByGenerators(PB3, [xab,xac,xbc]);;
    MyPrintWord(Concatenation("H2_WORD_COMBO", String(comboIdx)), WordFromFpElt(Image(iso,H2)));;
  fi;
end;;

comboIdx := 0;;
for embedDirB in [false,true] do
  for mirror in [false,true] do
    for powOrderSwap in [false,true] do
      for outerOrderSwap in [false,true] do
        BuildOneCombo(comboIdx, embedDirB, mirror, powOrderSwap, outerOrderSwap);;
        comboIdx := comboIdx + 1;;
      od;
    od;
  od;
od;

Print("DONE combos=", comboIdx, "\n");;
QUIT;
