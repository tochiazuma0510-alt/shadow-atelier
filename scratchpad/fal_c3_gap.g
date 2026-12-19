# falsifier 3rd forpost -- THIRD implementation (GAP) of the two (star) solves.
# Independent of the cert's python and of my own python re-implementation.
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

fRS := MakeDn(9);;  fR := fRS[1];;  fS := fRS[2];;
fG9 := MakeGn(9);;
fBR := function(perm, offset, size)
  local images, j;
  images:=[];
  for j in [1..size] do images[j]:=(offset+j)^perm-offset; od;
  return PermList(images);
end;;
fXD := fBR(fG9.x,0,9);;  fYD := fBR(fG9.y,0,9);;  fZD := (fYD*fXD)^-1;;
fD9C := function(pp) local a,e;
  for a in [0..8] do for e in [0..1] do
    if pp = fR^a*fS^e then return [a,e]; fi; od; od; return fail; end;;

CheckGF8();;
fSp := MatToPermGF8(MakeMatGF8(1,0,1,1));;
fTp := MatToPermGF8(MakeMatGF8(4,3,1,5));;
fW  := fSp*fTp^-1;;  fXB := fW^2;;  fYB := fSp^-1*fXB*fSp;;
fP4 := Group(fXB,fYB);;
Print("GAP  Xbar = ", ListPerm(fXB,9), "  Ybar = ", ListPerm(fYB,9),
      "  |P4| = ", Size(fP4), "\n");
Print("GAP  Xbar_dih = ", ListPerm(fXD,9), "  Ybar_dih = ", ListPerm(fYD,9),
      "  z_dih = ", ListPerm(fZD,9), "\n");

fS9 := SymmetricGroup(9);;
fSH := PermList(Concatenation([2..9],[1]));;
fIV := PermList(List([1..9], j -> ((-(j-1)) mod 9)+1));;
fRM := First(Elements(fS9), g -> fXB^g = fXB^-1 and fYB^g = fYB^-1);;
fLB := First(Elements(fS9), g -> fSH^g = fXB and fIV^g = fRM);;
fRMD:= First(Elements(fS9), g -> fXD^g = fXD^-1 and fYD^g = fYD^-1);;
fLD := First(Elements(fS9), g -> fSH^g = fXD and fIV^g = fRMD);;
Print("GAP  RMIR = ", ListPerm(fRM,9), "  L = ", ListPerm(fLB,9), "\n");
Print("GAP  RMIR_dih = ", ListPerm(fRMD,9), "  L_dih = ", ListPerm(fLD,9),
      "  L_dih = SH^5 : ", fLD = fSH^5, "\n");
Print("GAP  Y_geom = L Ybar L^-1 = ", ListPerm(fLB*fYB*fLB^-1,9), "\n");
Print("GAP  Y_geom_dih = L_dih Ybar_dih L_dih^-1 = ", ListPerm(fLD*fYD*fLD^-1,9),
      "  = INV : ", fLD*fYD*fLD^-1 = fIV, "\n");

fRho := function(LL, chi, e)
  return LL^-1 * PermList(List([1..9], j -> ((chi*(j-1) - e) mod 9)+1)) * LL;
end;;

fFAM := List([0..8], a -> fXB^a*fYB^(-a));;
fCELLS := [[19,2,2],[19,7,7],[19,4,4],[37,4,7],[37,8,5],[37,1,4],[73,1,7],[73,5,8],[73,2,5]];;
for fC in fCELLS do
  fPP := fC[1];; fE0 := fC[2];; fED := fC[3];;
  fRB := fYB^(fRho(fLB, fPP, fE0));;
  fSOL := Filtered(Elements(fP4), pi -> pi*fYB^(fPP mod 9)*pi^-1 = fRB);;
  fHIT := Filtered(fSOL, x -> x in fFAM);;
  fA := fail;;
  if Length(fHIT) = 1 then fA := Position(fFAM, fHIT[1]) - 1; fi;
  fRD := fYD^(fRho(fLD, fPP, fED));;
  fSD := Filtered(List([0..8], a -> fR^a), pi -> pi*fYD*pi^-1 = fRD);;
  fD := fail;;
  if Length(fSD) = 1 then fD := fD9C(fSD[1])[1]; fi;
  Print("GAP  p=", fPP, " e0=", fE0, " edih=", fED,
        "  |starSols|=", Length(fSOL), " |famB hits|=", Length(fHIT),
        "  a=", fA, " (=e0:", fA = fE0, ")   d_00=", fD, " (=edih:", fD = fED, ")",
        "   pi=", ListPerm(fHIT[1],9), "\n");
od;

Print("GAP  DIR gate on the D9 window (rho^-1 Xd rho = Xd^chi):\n");
for fM in [0,2,3,5,6,8,9,11,12,14,15,17] do
  fCHI := 2*fM+1;;
  fO1 := ForAll([0..8], e -> fXD^(fRho(fLD,fCHI,e)) = fXD^(fCHI mod 9));;
  fO2 := ForAll([0..8], e -> fXD^(fRho(fLD,fCHI,e)^-1) = fXD^(fCHI mod 9));;
  Print("      m=", fM, " chi=", fCHI mod 9, "  dir1:", fO1, "  dir2:", fO2, "\n");
od;

Print("GAP  chi=19, d_00(e) for the four reading x direction combinations:\n");
for fRG in ["B","A"] do for fDR in ["dir1","dir2"] do
  fOUT := [];;
  for fE in [0..8] do
    fRHO := fRho(fLD, 19, fE);;
    if fDR = "dir1" then fRH := fYD^fRHO; else fRH := fYD^(fRHO^-1); fi;
    if fRG = "B" then
      fSD := Filtered(List([0..8], a -> fR^a), pi -> pi*fYD*pi^-1 = fRH);;
    else
      fSD := Filtered(List([0..8], a -> fR^a), pi -> pi^-1*fYD*pi = fRH);;
    fi;
    if Length(fSD)=1 then Add(fOUT, fD9C(fSD[1])[1]); else Add(fOUT, -1); fi;
  od;
  Print("      ", fRG, " x ", fDR, " : ", fOUT, "\n");
od; od;

Print("GAP  reflection solutions of (star)_dih at chi=19 (must exist, must be non-census):\n");
for fE in [0..8] do
  fRH := fYD^(fRho(fLD,19,fE));;
  fALL := Filtered(Elements(Group(fR,fS)), pi -> pi*fYD*pi^-1 = fRH);;
  Print("      e=", fE, " solutions ", List(fALL, fD9C), "\n");
od;
QUIT_GAP(0);
