## scratchpad/diag_m3_timing_v3.g -- isolate NormalClosure / FindBasisZ4Z4-full-scan cost
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

LogStep := function(msg)
  AppendTo("scratchpad/diag_m3_timing_v3.log", msg, " t=", GAPLIB_WallElapsedMs(), "\n");
end;;
PrintTo("scratchpad/diag_m3_timing_v3.log", "start t=", GAPLIB_WallElapsedMs(), "\n");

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

AbstractProdL := function(list)
  local val, i;
  val := list[1]^0;
  for i in [Length(list), Length(list)-1 .. 1] do val := val * list[i]; od;
  return val;
end;;

xx := s1^2;; yy := s2^2;;
DD := AbstractProdL([s1,s2,s1]);;
zz := AbstractProdL([xx,yy])^-1;;
PN := Group(xx, yy);;
LogStep(Concatenation("PN order=", String(Size(PN))));

P := DerivedSubgroup(PN);;
LogStep(Concatenation("P order=", String(Size(P))));

x3 := xx^3;; y3 := yy^3;; z3 := zz^3;;
LogStep("x3,y3,z3 computed");

t0 := GAPLIB_WallElapsedMs();;
sub3 := Subgroup(PN, [x3,y3,z3]);;
LogStep(Concatenation("Subgroup(PN,[x3,y3,z3]) built, size=", String(Size(sub3)), " dt=", String(GAPLIB_WallElapsedMs()-t0)));

t1 := GAPLIB_WallElapsedMs();;
ncl := NormalClosure(PN, sub3);;
LogStep(Concatenation("NormalClosure done, size=", String(Size(ncl)), " dt=", String(GAPLIB_WallElapsedMs()-t1)));

PP := DerivedSubgroup(P);;
LogStep(Concatenation("PP order=", String(Size(PP)), " ncl=PP: ", String(ncl=PP)));

t2 := GAPLIB_WallElapsedMs();;
mem1 := x3 in PP;;
LogStep(Concatenation("x3 in PP dt=", String(GAPLIB_WallElapsedMs()-t2), " result=", String(mem1)));

LogStep("ALL DONE");
QUIT;
