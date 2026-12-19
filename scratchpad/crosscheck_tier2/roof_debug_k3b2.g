Read("scratchpad/crosscheck_tier2/roof_defs_only.g");

Print("building K(3)...\n");
kw := BuildKWindow(3);;
Print("K(3) built, degree=", kw.degree, "\n");
Print("building 1152[b]...\n");
rw := BuildR1152Window("b");;
Print("1152[b] built, degree=", rw.degree, "\n");
Print("direct sum...\n");
XM := DirectSumPerm(kw.x, kw.degree, rw.x, rw.degree);;
YM := DirectSumPerm(kw.y, kw.degree, rw.y, rw.degree);;
Print("XM,YM built\n");
GM := Group(XM,YM);;
Print("GM built, |GM|=", Size(GM), "\n");
Mord := Lcm(Order(XM),Order(YM));;
Print("Mord=", Mord, "\n");
Mcharm := Filtered([0..Mord-1], mm -> Gcd(2*mm+1,Mord)=1);;
Print("charming=", Mcharm, "\n");
qrecM := rec(x:=XM,y:=YM,G:=GM);;
Print("scanning...\n");
resM := ScanRoofHexagonCapped(qrecM, Mcharm, 600.0);;
Print("scan done: shadow_total=", resM.shadow_total, " capped=", resM.capped, "\n");
Print("building composition table...\n");
reg := BuildShadowCompositionRegularRep(qrecM, resM.shadows, Mord);;
Print("closed_observed=", reg.closed_observed, "\n");
if IsBound(reg.not_well_defined_count) then
  Print("not_well_defined_count=", reg.not_well_defined_count, "\n");
fi;
QUIT;
