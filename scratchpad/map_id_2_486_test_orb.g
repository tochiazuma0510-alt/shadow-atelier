## MAP-ID-2 (docs/notes/theorem_check_mirrorall_l3vacuous_v1.md sec F.8)
## Test ORB for the 486 window (main path), plus free bonus: same Test ORB
## for the 432 window (type {3,8}) to confirm "all orbits chiral".
Read("search/gaplib_common.g");
Read("search/probe/wac_v1/gap_output_prelude.g");

BF3 := FreeGroup("a", "b");;
ga := BF3.1;;  gb := BF3.2;;
brel := ga * gb * ga * (gb * ga * gb)^-1;;
B3 := BF3 / [brel];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

Read("search/twin_witness_l2_data_v1_generated.g");   # defines L2Pairs

EvalWordB3 := function(wordStr) return EvalString(wordStr); end;;

## helper: build Phat := B3/N from a member's word list, return record
BuildPhat := function(words)
  local gens, Nsub, hm, Phat, qa, qb;
  gens := List(words, EvalWordB3);;
  Nsub := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, Nsub);;
  Phat := Image(hm);;
  qa := ImageElm(hm, ga);;
  qb := ImageElm(hm, gb);;
  return rec(Phat := Phat, qa := qa, qb := qb, hm := hm);;
end;;

## helper: run Test ORB for a given window (Phat, Rw, Sw, ordR, ordS)
TestORB := function(label, Phat, Rw, Sw, ordR, ordS)
  local sizeP, canaryPow, canaryNontrivial, elems, Aut, M, r, s, prodrs,
        pair, orbits, seen, remaining, orbit, rep, elt, autOrbit,
        isReflexive, ourPair, ourOrbitIdx, i, ordersR, ordersS, t0, t1,
        nR, nS, candR, candS;

  Print("\n========== Test ORB: ", label, " ==========\n");
  sizeP := Size(Phat);;
  Print("|Phat| = ", sizeP, "\n");
  Print("ord(Rw)=", Order(Rw), " (expect ", ordR, ")  ord(Sw)=", Order(Sw), " (expect ", ordS, ")\n");

  ## Step 0 canary: (Rw*Sw)^2 = 1, Rw*Sw <> 1
  prodrs := Rw*Sw;;
  canaryPow := (prodrs^2 = One(Phat));;
  canaryNontrivial := (prodrs <> One(Phat));;
  Print("canary: (Rw*Sw)^2=1 ? ", canaryPow, "   Rw*Sw<>1 ? ", canaryNontrivial, "\n");
  if not (canaryPow and canaryNontrivial) then
    Print("[STOP] canary FAILED for ", label, " -- convention or window construction broken\n");
    return fail;
  fi;

  t0 := GAPLIB_WallElapsedMs();
  Aut := AutomorphismGroup(Phat);;
  t1 := GAPLIB_WallElapsedMs();
  Print("|Aut(Phat)| = ", Size(Aut), "  (built in ", t1-t0, " ms)\n");

  elems := AsList(Phat);;

  ## candidate elements by order (much smaller than full double loop)
  candR := Filtered(elems, x -> Order(x) = ordR);;
  candS := Filtered(elems, x -> Order(x) = ordS);;
  Print("# elements of order ", ordR, ": ", Length(candR), "   # elements of order ", ordS, ": ", Length(candS), "\n");

  M := [];;
  for r in candR do
    for s in candS do
      if (r*s)^2 = One(Phat) and r*s <> One(Phat) then
        if Size(Subgroup(Phat, [r,s])) = sizeP then
          Add(M, [r,s]);;
        fi;
      fi;
    od;
  od;
  t0 := GAPLIB_WallElapsedMs();
  Print("|M| (marked pairs, type {", ordS, ",", ordR, "} generating Phat) = ", Length(M), "  (elapsed_ms so far=", t0-t1, ")\n");

  ## orbit decomposition of M under Aut, acting by alpha.(r,s) = (alpha(r),alpha(s))
  seen := BlistList([1..Length(M)], []);;
  orbits := [];;
  for i in [1..Length(M)] do
    if seen[i] then continue; fi;
    orbit := [i];;
    seen[i] := true;;
    remaining := [i];;
    while Length(remaining) > 0 do
      pair := M[remaining[1]];;
      Remove(remaining, 1);;
      for elt in GeneratorsOfGroup(Aut) do
        autOrbit := [ImageElm(elt, pair[1]), ImageElm(elt, pair[2])];;
        r := Position(M, autOrbit);;
        if r <> fail and not seen[r] then
          seen[r] := true;;
          Add(orbit, r);;
          Add(remaining, r);;
        fi;
      od;
    od;
    Add(orbits, orbit);;
  od;
  t1 := GAPLIB_WallElapsedMs();
  Print("# orbits under Aut(Phat) = ", Length(orbits), "  (elapsed_ms=", t1-t0, ")\n");

  ## reflexibility of each orbit's representative
  for i in [1..Length(orbits)] do
    rep := M[orbits[i][1]];;
    isReflexive := ForAny(Aut, alpha -> ImageElm(alpha, rep[1]) = rep[1]^-1 and ImageElm(alpha, rep[2]) = rep[2]^-1);;
    Print("  orbit ", i, ": size=", Length(orbits[i]), " reflexible=", isReflexive, "\n");
  od;

  ## locate our pair (Rw,Sw)
  ourOrbitIdx := fail;;
  for i in [1..Length(M)] do
    if M[i][1] = Rw and M[i][2] = Sw then
      for r in [1..Length(orbits)] do
        if i in orbits[r] then ourOrbitIdx := r; break; fi;
      od;
      break;
    fi;
  od;

  if ourOrbitIdx = fail then
    Print("[WARNING] our pair (Rw,Sw) not found in M -- checking why...\n");
    Print("  (Rw,Sw) satisfies ord/canary but maybe <Rw,Sw> != Phat? size=",
          Size(Subgroup(Phat,[Rw,Sw])), " vs |Phat|=", sizeP, "\n");
  else
    rep := M[orbits[ourOrbitIdx][1]];;
    isReflexive := ForAny(Aut, alpha -> ImageElm(alpha, rep[1]) = rep[1]^-1 and ImageElm(alpha, rep[2]) = rep[2]^-1);;
    Print("*** OUR PAIR (Rw,Sw) is in orbit ", ourOrbitIdx, " of ", Length(orbits),
          " -- reflexible=", isReflexive, " ***\n");
    if isReflexive then
      Print("[STOP -- REFLEXIBLE ORBIT, CONFLICTS WITH 裁定602] our pair landed in a REFLEXIBLE orbit\n");
    else
      Print("[OK] our pair is in a CHIRAL orbit, as expected (P-MAP-3 confirmed)\n");
    fi;
  fi;

  return rec(nOrbits := Length(orbits), ourOrbitIdx := ourOrbitIdx);;
end;;

## ---------------- 486 window (main path) ----------------
pr486 := First(L2Pairs, p -> p.index = 486);;
w486 := BuildPhat(pr486.A);;
Rw486 := w486.qa;;
Sw486 := w486.qa * w486.qb;;
res486 := TestORB("486 (pair_uid=b2bef4dba95b, A side)", w486.Phat, Rw486, Sw486, 18, 3);;

## ---------------- 432 window (free bonus) ----------------
pr432 := First(L2Pairs, p -> p.index = 432);;
w432 := BuildPhat(pr432.A);;
Rw432 := w432.qa;;
Sw432 := w432.qa * w432.qb;;
res432 := TestORB("432 (pair_uid=4b717d423b93, A side)", w432.Phat, Rw432, Sw432, 8, 3);;

Print("\n=== SUMMARY ===\n");
if res486 <> fail then
  Print("486: nOrbits=", res486.nOrbits, " ourOrbit=", res486.ourOrbitIdx, "\n");
fi;
if res432 <> fail then
  Print("432: nOrbits=", res432.nOrbits, " ourOrbit=", res432.ourOrbitIdx, "\n");
fi;

Print("ALL_DONE\n");
