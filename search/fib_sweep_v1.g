## search/fib_sweep_v1.g -- FIB-SWEEP (hunting_chapter_v1.md SS3.2; scope/pipeline per 裁定798/801).
##
## Universe (frozen, 裁定798, UNCHANGED by this run -- no arbitrary narrowing):
##   U = {n : 6|n, n<=2000, NrSmallGroups(n)<=50000}  (excludes orders 768/1152/1536/1920,
##   whose group counts are 1,090,235 / 157,877 / 408,641,062 / 241,004 respectively -- 99.6%
##   of the naive full count is order 1536 alone).
## This run's actual scope (裁定801 stage-1): U1 = U cap {n<=600} = {6|n, n<=600, NrSmallGroups<=50000}.
##   U2 = U cap (600,1000] is NOT run here (extrapolated from this run's real timing data, per
##   裁定801 point 2, reported separately -- not attempted in-script to avoid re-deriving a
##   go/no-go decision that belongs to the commander).
##   U3 = U cap (1000,2000] is explicitly NOT run (裁定801 point 3) -- recorded as an UNKNOWN
##   band in this cert, on the same footing as the 4 excluded high-count orders (not a claim
##   of non-existence).
##
## Pipeline (裁定801 point 1, restructured for efficiency -- AutomorphismGroup avoided where
## possible, since implementer's own timing test showed it dominates cost for large groups):
##   (1) prune: GQuotients(G,S3) empty => window-fiber=0, settle immediately (path=pruned_no_s3_quotient)
##   (2) E := #{(a,b) in G^2 : aba=bab, <a,b>=G, exists epi G->S3 with a|->(1,2),b|->(2,3)}
##       (computed via conjugacy-class pruning: for each class C, one representative a0, count
##       matching b over all of G, multiply by |C| -- NO AutomorphismGroup call in this step)
##       E=0 => window-fiber=0, settle (path=E_zero)
##   (3) Inn upper bound (no Aut call): Aut(G) >= Inn(G), |Inn(G)|=|G|/|Z(G)|, so
##       window-fiber = E/|Aut(G)| <= E*|Z(G)|/|G| =: inn_bound. If inn_bound < 3, settle with
##       fiber < 3 KNOWN (exact value not computed) -- path=inn_bound_lt_3, record inn_bound only.
##   (4) otherwise (survivor): AutomorphismGroup(G) computed exactly, window-fiber = E/|Aut(G)| exactly.
## Cert records the settle-path breakdown (counts per path) plus every survivor's exact fiber,
## flagging (raw boolean, no verdict language) any fiber>=3 found.
##
## IF-FIRST frozen prediction (hunting_chapter_v1.md SS3.2, unchanged by the rescope): "sweep
## domain: zero fiber>=3 found" -- extrapolating v6's observed trend (all known window fibers
## to index 1000 are <=2, per L2=15+L3=13 mirror pairs, h^win>1000).
##
## Canary: reproduce the known window-fiber values for the L3 (in_PB3=True, c not in N) window
## quotients that fall within U1's scope (index<=600): 4 of the 13 registered L3 pairs
## (idx252=[252,18], idx378=[378,21], idx468=[468,21], idx504=[504,44] -- extracted from
## search/certs/r6a_scope_freeze_v1_20260806.json's set_iii_L3, all documented as MIRROR pairs,
## i.e. expected window-fiber EXACTLY 2 for each). L2's 15 pairs are NOT included (no id_group
## data available for L2 in any existing cert this implementer could locate -- disclosed, not
## silently substituted).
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
    return rec(path:="pruned_no_s3_quotient");
  fi;
  E := ComputeE(G);
  if E = 0 then
    return rec(path:="E_zero", E:=E);
  fi;
  Z := Center(G);
  innBound := E * Size(Z) / Size(G);
  if innBound < 3 then
    return rec(path:="inn_bound_lt_3", E:=E, inn_bound:=innBound);
  fi;
  aut := AutomorphismGroup(G);
  fiber := E / Size(aut);
  return rec(path:="full_aut_computed", E:=E, aut_ord:=Size(aut), fiber:=fiber);
end;;

## ================= canary (run first) =================
CANARY := [
  rec(index:=252, id_group:=[252,18]),
  rec(index:=378, id_group:=[378,21]),
  rec(index:=468, id_group:=[468,21]),
  rec(index:=504, id_group:=[504,44]),
];;

canaryResults := [];;
canaryAllPass := true;;
for cItem in CANARY do
  G := SmallGroup(cItem.id_group[1], cItem.id_group[2]);;
  r := FiberPipeline(G);;
  fVal := fail;;
  if r.path = "full_aut_computed" then fVal := r.fiber; fi;
  passB := (fVal = 2);;
  if not passB then canaryAllPass := false; fi;
  Add(canaryResults, rec(index:=cItem.index, id_group:=cItem.id_group, path:=r.path, fiber:=fVal, expected:=2, pass:=passB));
  Print("CANARY idx=", cItem.index, " id_group=", cItem.id_group, " path=", r.path, " fiber=", fVal, " pass=", passB, "\n");
od;
Print("canary_all_pass=", canaryAllPass, "\n");

## ================= U1 universe assembly =================
U1orders := [];;
for n in [6,12..600] do
  if SmallGroupsAvailable(n) then
    if NumberSmallGroups(n) <= 50000 then
      Add(U1orders, n);
    fi;
  fi;
od;

## ================= main sweep over U1 =================
pathCounts := rec(pruned_no_s3_quotient:=0, E_zero:=0, inn_bound_lt_3:=0, full_aut_computed:=0);;
survivors := [];;   # full_aut_computed entries, esp. any with fiber>=3
exceptions3plus := [];;
totalGroupsSwept := 0;;
sweepT0 := GAPLIB_WallElapsedMs();;

for ord in U1orders do
  nr := NumberSmallGroups(ord);;
  for i in [1..nr] do
    G := SmallGroup(ord, i);;
    r := FiberPipeline(G);;
    totalGroupsSwept := totalGroupsSwept + 1;;
    if r.path = "pruned_no_s3_quotient" then
      pathCounts.pruned_no_s3_quotient := pathCounts.pruned_no_s3_quotient + 1;
    elif r.path = "E_zero" then
      pathCounts.E_zero := pathCounts.E_zero + 1;
    elif r.path = "inn_bound_lt_3" then
      pathCounts.inn_bound_lt_3 := pathCounts.inn_bound_lt_3 + 1;
    else
      pathCounts.full_aut_computed := pathCounts.full_aut_computed + 1;
      Add(survivors, rec(order:=ord, id:=i, fiber:=r.fiber, E:=r.E, aut_ord:=r.aut_ord));
      if r.fiber >= 3 then
        Add(exceptions3plus, rec(order:=ord, id:=i, fiber:=r.fiber));
      fi;
    fi;
  od;
  Print("order=", ord, " (nr=", nr, ") done. cumulative swept=", totalGroupsSwept,
        " elapsed_ms=", GAPLIB_WallElapsedMs()-sweepT0, " paths=", pathCounts, "\n");
od;

sweepElapsedMs := GAPLIB_WallElapsedMs() - sweepT0;;
Print("U1 SWEEP COMPLETE. total_swept=", totalGroupsSwept, " elapsed_ms=", sweepElapsedMs, "\n");
Print("path_counts=", pathCounts, "\n");
Print("exceptions_fiber_ge_3=", exceptions3plus, "\n");

## ================= JSON output =================
JCanary := function(r)
  local fStr;
  if r.fiber = fail then fStr := "null"; else fStr := String(r.fiber); fi;
  return Concatenation("{",
    "\"index\":", String(r.index), ",",
    "\"id_group\":", JPair(r.id_group[1], r.id_group[2]), ",",
    "\"path\":", JStr(r.path), ",",
    "\"fiber\":", fStr, ",",
    "\"expected\":", String(r.expected), ",",
    "\"pass\":", JB(r.pass),
    "}");
end;;

JSurvivor := function(r)
  return Concatenation("{",
    "\"order\":", String(r.order), ",",
    "\"id\":", String(r.id), ",",
    "\"fiber\":", String(r.fiber), ",",
    "\"E\":", String(r.E), ",",
    "\"aut_ord\":", String(r.aut_ord),
    "}");
end;;

JExc := function(r)
  return Concatenation("{",
    "\"order\":", String(r.order), ",",
    "\"id\":", String(r.id), ",",
    "\"fiber\":", String(r.fiber),
    "}");
end;;

out := Concatenation(
  "{",
  "\"schema\":\"shadow-atelier/fib_sweep_v1\",",
  "\"authority\":\"", "\\u88c1\\u5b9a798/801 -- docs/notes/hunting_chapter_v1.md \\u00a73.2 (FIB-COUNT/FIB-SWEEP)\",",
  "\"universe_U_definition\":\"6|n, n<=2000, NrSmallGroups(n)<=50000 -- excludes orders 768(1090235)/1152(157877)/1536(408641062)/1920(241004)\",",
  "\"this_run_scope\":\"U1 = U cap {n<=600}\",",
  "\"U1_orders_count\":", String(Length(U1orders)), ",",
  "\"U2_note\":\"U2 = U cap (600,1000] NOT run in this script -- extrapolated separately from this run's real per-order timing data and reported to the commander (go/no-go for U2 execution is the commander's decision per 裁定801 point 2)\",",
  "\"U3_note\":\"U3 = U cap (1000,2000] NOT run -- explicit UNKNOWN band (裁定801 point 3), same footing as the 4 excluded high-count orders. Not a claim of non-existence of fiber>=3 groups in this range.\",",
  "\"excluded_high_count_orders\":[[768,1090235],[1152,157877],[1536,408641062],[1920,241004]],",
  "\"pipeline_note\":\"prune(GQuotients)->E(no Aut)->Inn upper bound(E*|Z|/|G|,no Aut, settles fiber<3 without exact value)->survivors get exact AutomorphismGroup. Settle-path counts recorded below.\",",
  "\"if_first_prediction\":\"sweep domain (as originally scoped, U up to n<=2000): zero fiber>=3 found -- extrapolating v6's observed trend. THIS RUN covers U1 only (n<=600); U2/U3 remain open for the prediction's full domain.\",",
  "\"canary\":{",
    "\"note\":\"4 of the 13 registered L3 window quotients (in_PB3=True, index<=600) from search/certs/r6a_scope_freeze_v1_20260806.json set_iii_L3, all documented MIRROR pairs (expected window-fiber=2 exactly). L2's 15 pairs NOT included (no id_group data located in any existing cert).\",",
    "\"results\":[", JoinC(List(canaryResults, JCanary), ","), "],",
    "\"all_pass\":", JB(canaryAllPass),
  "},",
  "\"U1_sweep\":{",
    "\"total_groups_swept\":", String(totalGroupsSwept), ",",
    "\"elapsed_ms\":", String(sweepElapsedMs), ",",
    "\"path_counts\":{",
      "\"pruned_no_s3_quotient\":", String(pathCounts.pruned_no_s3_quotient), ",",
      "\"E_zero\":", String(pathCounts.E_zero), ",",
      "\"inn_bound_lt_3\":", String(pathCounts.inn_bound_lt_3), ",",
      "\"full_aut_computed\":", String(pathCounts.full_aut_computed),
    "},",
    "\"survivors_full_aut_computed\":[", JoinC(List(survivors, JSurvivor), ","), "],",
    "\"exceptions_fiber_ge_3\":[", JoinC(List(exceptions3plus, JExc), ","), "],",
    "\"exceptions_fiber_ge_3_count\":", String(Length(exceptions3plus)),
  "},",
  "\"no_verdict_note\":\"raw path counts, fiber values, and booleans only. \\u5224\\u5b9a\\u8a9e\\u306f\\u4e00\\u5207\\u66f8\\u304b\\u306a\\u3044 -- \\u767a\\u52b9\\u306f\\u53f8\\u4ee4\\u5854\\u5c02\\u6a29\\u3002\"",
  "}"
);;

WriteFile("search/certs/fib_sweep_v1_20260811.json", out);;
Print("Wrote search/certs/fib_sweep_v1_20260811.json\n");
Print("FIB_SWEEP_U1_DONE\n");
QUIT;
