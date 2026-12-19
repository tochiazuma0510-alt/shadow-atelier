## scratchpad/diag_m3_timing_v2.g -- diagnostic: time a REAL (non-trivial) shadow's
## GroupHomomorphismByImages + GetActionMatrix call, since v1's psi was a trivial identity map.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

LogStep := function(msg)
  AppendTo("scratchpad/diag_m3_timing_v2.log", msg, " t=", GAPLIB_WallElapsedMs(), "\n");
end;;

PrintTo("scratchpad/diag_m3_timing_v2.log", "start t=", GAPLIB_WallElapsedMs(), "\n");

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

Read("search/iso_census83_deep15_data.g");;
Rec154161 := First(DEEP15, r -> r.id = [1152, 154161]);;

genElts := List(Rec154161.words, w -> EvalString(w));;
N := Subgroup(B3, genElts);;
hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
Gimg := Image(hm);;
isoQ := IsomorphismPermGroup(Gimg);;
s1 := Image(isoQ, Image(hm, ga));;
s2 := Image(isoQ, Image(hm, gb));;
LogStep("s1,s2 built");

xx := s1^2;; yy := s2^2;;
PN := Group(xx, yy);;
P := DerivedSubgroup(PN);;
PP := DerivedSubgroup(P);;
natMap := NaturalHomomorphismByNormalSubgroup(P, PP);;
Pab := Image(natMap);;
isoPabPc := IsomorphismPcGroup(Pab);;
PabPc := Image(isoPabPc);;
LogStep(Concatenation("PabPc order=", String(Size(PabPc))));

# AbstractProd + TT/TH/RtOf machinery (same as main checker)
AbstractProdL := function(list)
  local val, i;
  val := list[1]^0;
  for i in [Length(list), Length(list)-1 .. 1] do val := val * list[i]; od;
  return val;
end;;

Nord := Lcm(Order(xx), Order(yy), Order((s1*s2*s1)^2));;
LogStep(Concatenation("Nord=", String(Nord)));

# find one NON-identity, well-defined shadow with m<>0 by scanning derived subgroup elements
DD := AbstractProdL([s1,s2,s1]);;
dlt := AbstractProdL([s1,s2]);;
cc := DD^2;;
TTfn := function(g) return AbstractProdL([dlt, g, dlt^-1]); end;;
THfn := function(g) return AbstractProdL([DD, g, DD^-1]); end;;
RtOfFn := function(m, f)
  local Wd;
  Wd := AbstractProdL([yy^m, f]);
  return AbstractProdL([TTfn(TTfn(Wd)), TTfn(Wd), Wd]);
end;;

found := fail;;
elemsP := Elements(P);;
LogStep(Concatenation("Elements(P) count=", String(Length(elemsP)), " t2"));
for f in elemsP do
  if found <> fail then break; fi;
  if AbstractProdL([f, THfn(f)]) <> Identity(PN) then continue; fi;
  for m in [0 .. Nord-1] do
    if found <> fail then break; fi;
    u := 2*m+1;;
    if Gcd(u, Nord) <> 1 then continue; fi;
    if RtOfFn(m,f) <> cc^m then continue; fi;
    if Size(Group(xx^u, AbstractProdL([f^-1, yy^u, f]))) <> Size(PN) then continue; fi;
    if m <> 0 then
      found := [m, f];
    fi;
  od;
od;
LogStep(Concatenation("scan done, found=", String(found <> fail)));

if found = fail then
  LogStep("NO non-trivial (m<>0) shadow found in scan -- aborting further timing");
fi;

if found <> fail then
m := found[1];; f := found[2];; u := 2*m+1;;
LogStep(Concatenation("using m=", String(m), " f_order=", String(Order(f))));

t_before_psi := GAPLIB_WallElapsedMs();;
psi := GroupHomomorphismByImages(PN, PN, [xx,yy], [xx^u, AbstractProdL([f^-1, yy^u, f])]);;
LogStep(Concatenation("psi built, fail?=", String(psi=fail), " dt=", String(GAPLIB_WallElapsedMs()-t_before_psi)));

if psi <> fail then
  t_before_img := GAPLIB_WallElapsedMs();;
  imgP := Image(psi, P);;
  LogStep(Concatenation("Image(psi,P) computed, equal P=", String(imgP=P), " dt=", String(GAPLIB_WallElapsedMs()-t_before_img)));

  fromPabPc := function(q) return PreImagesRepresentative(natMap, PreImagesRepresentative(isoPabPc, q)); end;;
  toPabPc := function(p) return Image(isoPabPc, Image(natMap, p)); end;;

  ord4 := Filtered(Elements(PabPc), e -> Order(e)=4);;
  g1 := fail;; g2 := fail;;
  for e1 in ord4 do
    for e2 in ord4 do
      if Size(Subgroup(PabPc,[e1,e2]))=16 and Size(Intersection(Subgroup(PabPc,[e1]),Subgroup(PabPc,[e2])))=1 then
        g1 := e1; g2 := e2; break;
      fi;
    od;
    if g1 <> fail then break; fi;
  od;
  LogStep("basis found");

  t_before_mat := GAPLIB_WallElapsedMs();;
  preim1 := fromPabPc(g1);;
  LogStep(Concatenation("preim1 done dt=", String(GAPLIB_WallElapsedMs()-t_before_mat)));
  t2 := GAPLIB_WallElapsedMs();;
  actImg1 := Image(psi, preim1);;
  LogStep(Concatenation("actionFn(preim1)=Image(psi,preim1) done dt=", String(GAPLIB_WallElapsedMs()-t2)));
  t3 := GAPLIB_WallElapsedMs();;
  pab1 := toPabPc(actImg1);;
  LogStep(Concatenation("toPabPc(actImg1) done dt=", String(GAPLIB_WallElapsedMs()-t3)));
fi;
fi;

LogStep("ALL DONE");
QUIT;
