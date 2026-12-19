## scratchpad/fib_timing_test2.g -- worst-case timing: LARGE groups that DO admit an S3
## quotient (i.e. NOT pruned), since these drive the sweep's total cost.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

S3 := SymmetricGroup(3);;

FiberSizeWindow := function(G)
  local classes, elts, total, c, a0, cnt, b, hom, autOrd, quo;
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

## S3 x C_n direct products (definitely admit S3 quotient via projection), various sizes
testOrders := [30, 60, 96, 198, 300, 600, 996, 1200, 1998];;
for ord in testOrders do
  n := ord / 6;;
  G := DirectProduct(S3, CyclicGroup(n));;
  t0 := GAPLIB_WallElapsedMs();;
  r := FiberSizeWindow(G);;
  t1 := GAPLIB_WallElapsedMs();;
  Print("S3xC", n, " order=", Size(G), " fiber=", r.fiber, " pruned=", r.pruned,
        " ms=", t1-t0, " |classes|=", Length(ConjugacyClasses(G)), "\n");
od;

Print("total_elapsed_ms=", GAPLIB_WallElapsedMs(), "\n");
QUIT;
