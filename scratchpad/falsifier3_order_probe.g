## falsifier 3rd pass probe 2: multiplication-order convention.
## Compare drophunt_checker_producer_v3.g's GAP-order expressions against the
## implementation authority search/wall-miner-v4.g (AbstractProd = REVERSAL).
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
FPsp := MatToPermGF8(MakeMatGF8(1,0,1,1));;
FPtp := MatToPermGF8(MakeMatGF8(4,3,1,5));;
FPwp := FPsp * FPtp^-1;;
FPx4 := FPwp^2;;
FPy4 := FPsp^-1 * FPx4 * FPsp;;
FPmx := FPDS(FPg9.x, 27, FPx4, 9);;
FPmy := FPDS(FPg9.y, 27, FPy4, 9);;
FPmb := Group(FPmx, FPmy);;
FPone := Identity(FPmb);;

FPth := GroupHomomorphismByImages(FPmb, FPmb, [FPmx,FPmy], [FPmy,FPmx]);;
FPta := GroupHomomorphismByImages(FPmb, FPmb, [FPmx,FPmy], [FPmy, FPmy^-1*FPmx^-1]);;

FPc2l := function(cc)
  if cc = 1 then return ["x",1]; elif cc = -1 then return ["x",-1];
  elif cc = 2 then return ["y",1]; elif cc = -2 then return ["y",-1];
  else Error("bad"); fi;
end;;
## word evaluated LEFT-TO-RIGHT (producer v3 convention)
FPewL := function(letters, gx, gy, one)
  local acc, l; acc := one;
  for l in letters do
    if l[1]="x" then acc := acc*gx^l[2]; else acc := acc*gy^l[2]; fi; od;
  return acc; end;;
## word evaluated RIGHT-TO-LEFT (AbstractProd / wall-miner-v4 convention)
FPewR := function(letters, gx, gy, one)
  local acc, i, l; acc := one;
  for i in [Length(letters), Length(letters)-1 .. 1] do
    l := letters[i];
    if l[1]="x" then acc := acc*gx^l[2]; else acc := acc*gy^l[2]; fi; od;
  return acc; end;;

FPseeds := [
  rec(name:="row36", codes:=[-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1]),
  rec(name:="row71", codes:=[-1,-1,2,2,-1,-2,-1,-1,2,1,-2,1,1,2]) ];;

FPd := DerivedSubgroup(FPmb);;
## charming m mod 18: gcd(2m+1,18)=1
FPch := Filtered([0..17], m -> Gcd(2*m+1, 18) = 1);;
Print("FP_CHARMING_M_MOD18=", FPch, "\n");

for FPsd in FPseeds do
 for FPdir in ["L2R_producer_v3", "R2L_abstractprod"] do
  if FPdir = "L2R_producer_v3" then
    FPf := FPewL(List(FPsd.codes, FPc2l), FPmx, FPmy, FPone);
  else
    FPf := FPewR(List(FPsd.codes, FPc2l), FPmx, FPmy, FPone);
  fi;
  Print("FP_SEED=", FPsd.name, " word_eval=", FPdir, "\n");
  Print("  in_derived=", FPf in FPd, "\n");
  Print("  i_prodorder_producer  f*th(f)=1 : ", FPf*Image(FPth,FPf)=FPone, "\n");
  Print("  i_prodorder_authority th(f)*f=1 : ", Image(FPth,FPf)*FPf=FPone, "\n");
  ## (ii) in the 4 combinations of (w = y^m f | f y^m) x (product order)
  FPok1 := [];; FPok2 := [];; FPok3 := [];; FPok4 := [];;
  for FPm in FPch do
    FPw := FPmy^FPm * FPf;
    if Image(FPta,Image(FPta,FPw))*Image(FPta,FPw)*FPw = FPone then Add(FPok1, FPm); fi;
    if FPw*Image(FPta,FPw)*Image(FPta,Image(FPta,FPw)) = FPone then Add(FPok2, FPm); fi;
    FPw := FPf * FPmy^FPm;
    if Image(FPta,Image(FPta,FPw))*Image(FPta,FPw)*FPw = FPone then Add(FPok3, FPm); fi;
    if FPw*Image(FPta,FPw)*Image(FPta,Image(FPta,FPw)) = FPone then Add(FPok4, FPm); fi;
  od;
  Print("  ii_ok m for [w=y^m f, tau2*tau*w  (PRODUCER v3)] = ", FPok1, "\n");
  Print("  ii_ok m for [w=y^m f, w*tau*tau2]                = ", FPok2, "\n");
  Print("  ii_ok m for [w=f y^m, tau2*tau*w]                = ", FPok3, "\n");
  Print("  ii_ok m for [w=f y^m, w*tau*tau2 (AUTHORITY)]    = ", FPok4, "\n");
  Print("  iii_producer  <x, f^-1 y f>=M : ", Size(Group(FPmx, FPf^-1*FPmy*FPf))=Size(FPmb), "\n");
  Print("  iii_authority <x, f y f^-1>=M : ", Size(Group(FPmx, FPf*FPmy*FPf^-1))=Size(FPmb), "\n");
 od;
od;
Print("FP_DONE\n");
QUIT;
