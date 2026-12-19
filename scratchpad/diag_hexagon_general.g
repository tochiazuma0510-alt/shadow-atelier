Read("search/probe/wac_v1/gap_output_prelude.g");
JUDGE_LIBRARY_ONLY := true;;
Read("search/kerchi-judge.g");

n := 24;;
a1 := ( 1,13)( 2, 9)( 3, 5)( 4,24)( 6, 8)( 7,21)(10,12)(11,20)(14,16)(15,22)(17,19)(18,23);;
b1 := ( 1,12, 9)( 2, 8, 5)( 3, 4,24)( 6, 7,21)(10,11,20)(13,19,16)(14,15,22)(17,18,23);;
Snn := SymmetricGroup(n);;

aE := a1 * (n+1, n+3);;
bE := b1 * (n+1, n+3, n+2);;
s1 := bE^-1 * aE;;
s2 := aE * bE^2;;
W := MakeWindow(s1, s2);;

w0 := b1^-1 * a1;;
v := a1 * b1^-1;;
Cv := Centralizer(Snn, v);;

# take a handful of known-good SURV witness f's (m=0 shadows, already known to
# pass the ORIGINAL wall2_cert.g hand-written eq1/eq2 at m=0) and test them
# against the general-m HexagonHolds(W,0,f) formula transcribed from
# docs/week1-定義ノート.md (3.3)(3.4).
HexagonHolds := function(W, m, f)
  local u, lhs1, rhs1, lhs2, rhs2;
  u := 2*m + 1;
  lhs1 := W.s1^u * f^-1 * W.s2^u * f;
  rhs1 := f^-1 * W.s1 * W.s2 * W.x^(-m) * W.c^m;
  lhs2 := f^-1 * W.s2^u * f * W.s1^u;
  rhs2 := W.s2 * W.s1 * W.y^(-m) * W.c^m * f;
  return rec(eq1 := (lhs1 = rhs1), eq2 := (lhs2 = rhs2));
end;;

OldEq := function(s1,s2,f)
  return rec(eq1 := (s1*f^-1*s2*f = f^-1*s1*s2), eq2 := (f^-1*s2*f*s1 = s2*s1*f));
end;;

cnt := 0;;
tested := 0;;
mismatchCount := 0;;
for z in Elements(Cv) do
  f := (a1^z) * a1;
  if SignPerm(f) <> 1 then continue; fi;
  oldRes := OldEq(s1, s2, f);;
  if not (oldRes.eq1 and oldRes.eq2) then continue; fi;
  if Group(W.x, W.y^f) <> W.PN then continue; fi;
  cnt := cnt + 1;
  tested := tested + 1;
  newRes := HexagonHolds(W, 0, f);;
  if not (newRes.eq1 and newRes.eq2) then
    mismatchCount := mismatchCount + 1;
    if mismatchCount <= 3 then
      Print("MISMATCH at z (witness #", cnt, "): old=PASS new.eq1=", newRes.eq1,
            " new.eq2=", newRes.eq2, "\n");
      Print("  f=", f, "\n");
    fi;
  fi;
  if tested >= 300 then break; fi;
od;
Print("tested(subset)=", tested, "  known-good count so far (full loop stopped early at 300)=", cnt, "\n");
Print("mismatchCount(within tested subset)=", mismatchCount, "\n");
Print("DIAG_DONE\n");
QUIT;
