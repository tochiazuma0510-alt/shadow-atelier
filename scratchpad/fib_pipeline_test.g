## scratchpad/fib_pipeline_test.g -- test the restructured pipeline (裁定801):
##  prune(GQuotients) -> E (no Aut) -> Inn upper bound (E*|Z|/|G|, no Aut) -> only survivors get AutomorphismGroup.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

S3 := SymmetricGroup(3);;

ComputeE := function(G)
  local classes, elts, total, c, a0, cnt, b, hom;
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
  return total;
end;;

FiberPipeline := function(G)
  local quo, E, Z, innBound, aut, fiber;
  quo := GQuotients(G, S3);
  if Length(quo) = 0 then
    return rec(path:="pruned_no_s3_quotient", fiber:=0);
  fi;
  E := ComputeE(G);
  if E = 0 then
    return rec(path:="E_zero", fiber:=0, E:=E);
  fi;
  Z := Center(G);
  innBound := E * Size(Z) / Size(G);  # = E / |Inn(G)|, upper bound on fiber = E/|Aut(G)|
  if innBound < 3 then
    return rec(path:="inn_bound_lt_3", fiber_upper_bound:=innBound, E:=E);
  fi;
  aut := AutomorphismGroup(G);
  fiber := E / Size(aut);
  return rec(path:="full_aut_computed", fiber:=fiber, E:=E, aut_ord:=Size(aut));
end;;

## same test set as before, now measure per-step timing breakdown
samples := [[6,1],[24,12],[198,1],[600,50],[996,20],[1200,100],[1998,1]];;
# for the S3xCn direct-product tests, use those directly (order 600/996/1200/1998 unpruned worst cases)
testDP := [100,166,200,333];;
for n in testDP do
  G := DirectProduct(S3, CyclicGroup(n));;
  t0 := GAPLIB_WallElapsedMs();;
  r := FiberPipeline(G);;
  t1 := GAPLIB_WallElapsedMs();;
  Print("S3xC", n, " order=", Size(G), " path=", r.path, " fiber=", r.fiber, " ms=", t1-t0, "\n");
od;
Print("total_elapsed_ms=", GAPLIB_WallElapsedMs(), "\n");
QUIT;
