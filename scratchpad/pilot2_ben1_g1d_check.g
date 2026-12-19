# PILOT-2 ben1 -- [G1'-d] GAP side of the GAP<->Julia round-trip.
# Recomputes the same battery natively in GAP (whose * is already left-to-right for
# permutations) and compares against the Julia export, entry by entry.

Read("scratchpad/pilot2_s1_triple_v1.g");;
SizeScreen([4096,0]);;
PermToList := function(p,n) return List([1..n], i -> i^p); end;;
BoolStr := function(b) if b then return "true"; else return "false"; fi; end;;

tri := P2Passport[2];;
sa := tri[1];; sb := tri[2];; sc := tri[3];;
xx := sc;; yy := sb;; zz := sa;;
S9 := SymmetricGroup(9);;
gg := RepresentativeAction(S9, [xx,yy,zz], [yy,zz,xx], OnTuples);;
SS := RepresentativeAction(S9, [xx,yy], [yy,xx], OnTuples);;
CheckGF8_dummy := 0;;
Read("search/week3-psl-common.g");;
CheckGF8();;
Spm := MatToPermGF8(MakeMatGF8(1,0,1,1));; Tpm := MatToPermGF8(MakeMatGF8(4,3,1,5));;
X4 := (Spm*Tpm^-1)^2;; Y4 := Spm^-1*X4*Spm;; Z4 := (X4*Y4)^-1;;
cc := RepresentativeAction(S9, [xx,yy,zz], [X4,Y4,Z4], OnTuples);;

battery := rec(
  sa_sb        := sa*sb,
  sb_sa        := sb*sa,
  sc_sb_sa     := sc*sb*sa,
  sa_sb_sc     := sa*sb*sc,
  sa_inv       := sa^-1,
  sa_pow5      := sa^5,
  sa_pow9      := sa^9,
  conj_sa_by_g := sa^gg,
  conj_sc_by_S := sc^SS,
  conj_x_by_c  := sc^cc,
  word_bAcB    := sb*sa^-1*sc*sb^-1 );;

# read the Julia export (plain-text parse: the file is machine-generated JSON with integer lists)
jtxt := StringFile("scratchpad/pilot2_ben1_g1d_roundtrip_out.json");;
GetJ := function(key)
  local i, j, k, s, parts, out, tok;
  i := PositionSublist(jtxt, Concatenation("\"", key, "\""));
  if i = fail then return fail; fi;
  j := Position(jtxt, '[', i);
  k := Position(jtxt, ']', j);
  s := jtxt{[j+1..k-1]};
  parts := SplitString(s, ",");
  out := [];
  for tok in parts do Add(out, Int(NormalizedWhitespace(tok))); od;
  return out;
end;;

allok := true;;
nm := 0;;
for nm in RecNames(battery) do
  jl := GetJ(nm);
  gp := PermToList(battery.(nm), 9);
  if jl = fail then
    Print("G1d_", nm, "= MISSING_IN_JULIA\n"); allok := false;
  else
    Print("G1d_", nm, "  GAP= ", gp, "  JULIA= ", jl, "  MATCH= ", BoolStr(gp = jl), "\n");
    if gp <> jl then allok := false; fi;
  fi;
od;
Print("G1d_ROUNDTRIP_ALL_MATCH= ", BoolStr(allok), "\n");
Print("G1d_RELATOR_sc_sb_sa_IS_ID= ", BoolStr(sc*sb*sa = ()), "\n");
Print("DONE\n");
QUIT;
