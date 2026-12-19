## falsifier 3rd pass probe: roof-level sanity of the v3 predicate.
Read("search/probe/wac_v1/gap_output_prelude.g");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

FPShift := function(p, offset, size)
  local images, j;
  images := [1..offset+size];
  for j in [1..size] do images[offset+j] := offset + (j^p); od;
  return PermList(images);
end;;
FPDS := function(p, psize, q, qsize) return p * FPShift(q, psize, qsize); end;;

FPg9 := MakeGn(9);;
CheckGF8();;
FPsm := MakeMatGF8(1,0,1,1);;
FPtm := MakeMatGF8(4,3,1,5);;
FPsp := MatToPermGF8(FPsm);;
FPtp := MatToPermGF8(FPtm);;
FPwp := FPsp * FPtp^-1;;
FPx4 := FPwp^2;;
FPy4 := FPsp^-1 * FPx4 * FPsp;;
FPmx := FPDS(FPg9.x, 27, FPx4, 9);;
FPmy := FPDS(FPg9.y, 27, FPy4, 9);;
FPmb := Group(FPmx, FPmy);;
Print("FP_SIZE_M=", Size(FPmb), "\n");
Print("FP_ORD_MX=", Order(FPmx), " FP_ORD_MY=", Order(FPmy), "\n");

FPth := GroupHomomorphismByImages(FPmb, FPmb, [FPmx,FPmy], [FPmy,FPmx]);;
FPta := GroupHomomorphismByImages(FPmb, FPmb, [FPmx,FPmy], [FPmy, FPmy^-1*FPmx^-1]);;
Print("FP_THETA_M_WELLDEF=", FPth <> fail, "\n");
Print("FP_TAU_M_WELLDEF=", FPta <> fail, "\n");
if FPta <> fail then
  Print("FP_TAU_M_ORDER3=",
    (Image(FPta,Image(FPta,Image(FPta,FPmx)))=FPmx and
     Image(FPta,Image(FPta,Image(FPta,FPmy)))=FPmy), "\n");
fi;

FPc2l := function(cc)
  if cc = 1 then return ["x",1];
  elif cc = -1 then return ["x",-1];
  elif cc = 2 then return ["y",1];
  elif cc = -2 then return ["y",-1];
  else Error("bad letter"); fi;
end;;
FPew := function(letters, gx, gy, one)
  local acc, l;
  acc := one;
  for l in letters do
    if l[1]="x" then acc := acc*gx^l[2]; else acc := acc*gy^l[2]; fi;
  od;
  return acc;
end;;

FPseeds := [
  rec(name:="row36", codes:=[-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1]),
  rec(name:="row71", codes:=[-1,-1,2,2,-1,-2,-1,-1,2,1,-2,1,1,2]) ];;

FPd := DerivedSubgroup(FPmb);;
Print("FP_SIZE_DERIVED_M=", Size(FPd), "\n");
for FPsd in FPseeds do
  FPf := FPew(List(FPsd.codes, FPc2l), FPmx, FPmy, Identity(FPmb));;
  Print("FP_SEED=", FPsd.name, "\n");
  Print("  in_derived=", FPf in FPd, "\n");
  Print("  is_identity=", FPf = Identity(FPmb), "\n");
  if FPth <> fail then
    Print("  hex310_i_at_roof=", FPf*Image(FPth,FPf) = Identity(FPmb), "\n");
  fi;
  if FPta <> fail then
    Print("  hex311_ii_at_roof_m0=",
      Image(FPta,Image(FPta,FPf))*Image(FPta,FPf)*FPf = Identity(FPmb), "\n");
  fi;
  Print("  onto_iii_at_roof_u1=",
    Size(Group(FPmx, FPf^-1*FPmy*FPf)) = Size(FPmb), "\n");
od;

FPz := Centre(FPmb);;
Print("FP_CENTRE_M_SIZE=", Size(FPz), "\n");
FPnz := 0;;
FPokz := 0;;
for FPzz in Elements(FPz) do
  FPnz := FPnz + 1;
  if GroupHomomorphismByImages(FPmb, FPmb, [FPmx,FPmy],
       [FPmy, FPmy^-1*FPmx^-1*FPzz]) <> fail then FPokz := FPokz + 1; fi;
od;
Print("FP_TAU_WELLDEF_FOR_CENTRAL_z_COUNT=", FPokz, " of ", FPnz, "\n");
Print("FP_DONE\n");
QUIT;
