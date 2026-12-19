## Consistency check requested by mathematician: locate nu(Rw,Sw):=(Rw^-1,Sw^-1)
## in the SAME orbit decomposition already computed for 486/432 (Test ORB).
## If nu(Rw,Sw) lands in orbit1 (same orbit as (Rw,Sw) itself), that DIRECTLY
## witnesses an automorphism alpha with alpha(Rw)=Rw^-1, alpha(Sw)=Sw^-1 --
## i.e. orbit1 IS reflexible, contradicting the earlier reflexible=false
## result -- a reflexibility-predicate bug. Expected: nu lands in orbit2.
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

CheckNu := function(label, Phat, Rw, Sw, ordR, ordS)
  local sizeP, Aut, candR, candS, M, r, s, seen, orbits, i, orbit, remaining,
        pair, elt, autOrbit, pos, nu, nuPos, ourPos, orbitOf, idx;

  Print("\n========== nu-check: ", label, " ==========\n");
  sizeP := Size(Phat);;
  Aut := AutomorphismGroup(Phat);;
  candR := Filtered(AsList(Phat), x -> Order(x) = ordR);;
  candS := Filtered(AsList(Phat), x -> Order(x) = ordS);;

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
  Print("|M| = ", Length(M), "\n");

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
        pos := Position(M, autOrbit);;
        if pos <> fail and not seen[pos] then
          seen[pos] := true;;
          Add(orbit, pos);;
          Add(remaining, pos);;
        fi;
      od;
    od;
    Add(orbits, orbit);;
  od;
  Print("# orbits = ", Length(orbits), "\n");

  orbitOf := function(idxPos)
    local rr;
    for rr in [1..Length(orbits)] do
      if idxPos in orbits[rr] then return rr; fi;
    od;
    return fail;
  end;;

  ourPos := Position(M, [Rw,Sw]);;
  idx := orbitOf(ourPos);;
  Print("(Rw,Sw) is at M-position ", ourPos, ", orbit ", idx, "\n");

  nu := [Rw^-1, Sw^-1];;
  nuPos := Position(M, nu);;
  if nuPos = fail then
    Print("[WARNING] nu(Rw,Sw)=(Rw^-1,Sw^-1) not found in M at all, ",
          "ord(Rw^-1)=", Order(Rw^-1), " ord(Sw^-1)=", Order(Sw^-1), "\n");
  else
    Print("nu(Rw,Sw)=(Rw^-1,Sw^-1) is at M-position ", nuPos, ", orbit ", orbitOf(nuPos), "\n");
    if orbitOf(nuPos) = idx then
      Print("[ALARM] nu is in the SAME orbit as (Rw,Sw) -- this DIRECTLY ",
            "witnesses an automorphism alpha with alpha(Rw)=Rw^-1 and ",
            "alpha(Sw)=Sw^-1, i.e. that orbit IS reflexible. This ",
            "CONTRADICTS the earlier reflexible=false finding -- ",
            "REFLEXIBILITY PREDICATE BUG, report immediately.\n");
    else
      Print("[OK] nu is in a DIFFERENT orbit (as expected) -- consistent ",
            "with reflexible=false for both orbits (no automorphism sends ",
            "(Rw,Sw) to its own inverse-pair).\n");
    fi;
  fi;

  if nuPos = fail then
    return rec(ourOrbit := idx, nuOrbit := fail);;
  else
    return rec(ourOrbit := idx, nuOrbit := orbitOf(nuPos));;
  fi;
end;;

pr486 := First(L2Pairs, p -> p.index = 486);;
w486 := BuildPhat(pr486.A);;
res486 := CheckNu("486", w486.Phat, w486.qa, w486.qa*w486.qb, 18, 3);;

pr432 := First(L2Pairs, p -> p.index = 432);;
w432 := BuildPhat(pr432.A);;
res432 := CheckNu("432", w432.Phat, w432.qa, w432.qa*w432.qb, 8, 3);;

Print("\n=== SUMMARY ===\n");
Print("486: our orbit=", res486.ourOrbit, " nu orbit=", res486.nuOrbit, "\n");
Print("432: our orbit=", res432.ourOrbit, " nu orbit=", res432.nuOrbit, "\n");
Print("ALL_DONE\n");
