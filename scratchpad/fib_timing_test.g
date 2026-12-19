## scratchpad/fib_timing_test.g -- timing test for the FIB-COUNT window-fiber function
## on a spread of sample orders, to extrapolate total sweep cost over U.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

S3 := SymmetricGroup(3);;

FiberSizeWindow := function(G)
  local classes, elts, total, c, a0, cnt, b, hom, autOrd, quo;
  # cheap pre-filter: does G even admit an epimorphism onto S3?
  quo := GQuotients(G, S3);
  if Length(quo) = 0 then
    return rec(fiber:=0, aut_ord:=0, pruned:=true);
  fi;
  classes := ConjugacyClasses(G);
  elts := Elements(G);
  total := 0;
  for c in classes do
    a0 := Representative(c);
    cnt := 0;
    for b in elts do
      if a0*b*a0 = b*a0*b then
        if Size(Subgroup(G,[a0,b])) = Size(G) then
          hom := GroupHomomorphismByImages(G, S3, [a0,b], [(1,2),(2,3)]);
          if hom <> fail then
            cnt := cnt + 1;
          fi;
        fi;
      fi;
    od;
    total := total + Size(c) * cnt;
  od;
  autOrd := Size(AutomorphismGroup(G));
  return rec(fiber:=total/autOrd, aut_ord:=autOrd, pruned:=false);
end;;

## sample: spread of orders/ids across small/medium/large, all divisible by 6
samples := [
  [6,1],[6,2],
  [12,3],[12,4],
  [24,3],[24,12],
  [60,5],       # A5 (no S3 quotient expected)
  [120,34],     # S5
  [168,42],     # PSL(3,2)xC1-ish, pick something valid
  [336,208],    # PSL(3,2):C2 -- known from census, order 336
  [750,6],      # census group
  [1000,1],
  [1200,5],
];;

for s in samples do
  ord := s[1];;  idx := s[2];;
  if idx > NumberSmallGroups(ord) then
    Print("SKIP (idx out of range): order=", ord, " id=", idx, " (max=", NumberSmallGroups(ord), ")\n");
    continue;
  fi;
  G := SmallGroup(ord, idx);;
  t0 := GAPLIB_WallElapsedMs();;
  r := FiberSizeWindow(G);;
  t1 := GAPLIB_WallElapsedMs();;
  Print("order=", ord, " id=", idx, " fiber=", r.fiber, " pruned=", r.pruned, " ms=", t1-t0, "\n");
od;

Print("total_elapsed_ms=", GAPLIB_WallElapsedMs(), "\n");
QUIT;
