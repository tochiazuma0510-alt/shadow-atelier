## scratchpad/koubou83_A4_torusgap1_v1.g -- A-4 (mathematician instruction 2026-08-22, closure §5.2):
## TORUS-GAP-1 re-search with EXPANDED radius. Prior bounded search (per commander relay): m in
## [-8,8], syllable length <=3, exponents +-1,+-2 -- found no second "integral" family (type (i))
## besides the known torus family T. This run EXPANDS the search: m in [-12,12], syllable length
## <=4, exponents +-1,+-2,+-3.
##
## Test (pure free-group symbolic, NO group relations at all -- reused verbatim from
## koubou83_taskZ_v1.g): for a candidate g' := y^m * g (g an alternating x/y-syllable xy-word,
## mirroring the y^m*f pattern used throughout this campaign's RtOfFn/TTfn constructions),
##   theta: x<->y (swap)
##   tau:   x->y, y->y^-1 x^-1
## "integral" criterion: g'*theta(g')=1 (free) AND tau^2(g')*tau(g')*g'=1 (free).
## CUTOFF (pre-registered, systematic enumeration, NOT random): m in [-12,12] (25 values),
## g ranges over ALL alternating-syllable xy-words with 1 to 4 syllables (each syllable a run of
## a single generator with exponent in {+-1,+-2,+-3}, syllables alternating x-type/y-type,
## starting with either x or y), free-reduced. Total words enumerated and search space size are
## reported explicitly. A negative result is reported as "absent up to radius R" with R defined
## exactly by these bounds -- NOT presented as a general non-existence proof.

Read("search/probe/wac_v1/gap_output_prelude.g");

FreeReduce := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;
InvWord := function(w) return List(Reversed(w), l -> -l); end;;
RepWord := function(w, k)
  local out, i;
  out := [];
  if k >= 0 then for i in [1..k] do Append(out, w); od;
  else for i in [1..(-k)] do Append(out, InvWord(w)); od; fi;
  return out;
end;;

ThetaWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2); elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1); elif l = -2 then Add(out, -1);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
end;;
TauWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Append(out, [2]);
    elif l = -1 then Append(out, [-2]);
    elif l = 2 then Append(out, [-2,-1]);
    elif l = -2 then Append(out, [1,2]);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
end;;

IsIntegral := function(gword)
  local Htheta, tau1, tau2, Htau;
  Htheta := FreeReduce(Concatenation(gword, ThetaWordFree(gword)));;
  tau1 := TauWordFree(gword);;
  tau2 := TauWordFree(tau1);;
  Htau := FreeReduce(Concatenation(tau2, Concatenation(tau1, gword)));;
  return (Htheta = []) and (Htau = []);;
end;;

## enumerate ALL alternating-syllable xy-words: 1..maxSyl syllables, exponents in
## {-maxExp..-1,1..maxExp}, syllables alternate between x-type(gen=1) and y-type(gen=2),
## starting with either generator.
EnumerateWords := function(maxSyl, maxExp)
  local expChoices, results, BuildRec, k, startGen;
  expChoices := Concatenation([-maxExp..-1],[1..maxExp]);;
  results := [];;
  BuildRec := function(prefix, gensLeft, k)
    local g, e, newprefix;
    if k = 0 then Add(results, ShallowCopy(prefix)); return; fi;
    g := gensLeft[1];;
    for e in expChoices do
      newprefix := ShallowCopy(prefix);;
      Append(newprefix, RepWord([g], e));;
      BuildRec(newprefix, [3-gensLeft[1]], k-1);;
    od;
  end;;
  for k in [1..maxSyl] do
    for startGen in [1,2] do
      BuildRec([], [startGen], k);;
    od;
  od;
  return results;;
end;;

maxSyl := 4;;  maxExp := 3;;  mRange := [-12..12];;

words := EnumerateWords(maxSyl, maxExp);;
Print("TORUS-GAP-1 re-search: maxSyl=", maxSyl, " maxExp=", maxExp, " mRange=", mRange,
      "  |words enumerated|=", Length(words), "  |m values|=", Length(mRange),
      "  total (m,g) pairs=", Length(words)*Length(mRange), "\n");

foundAdditional := [];;
triedCount := 0;;
for mm in mRange do
  ym := RepWord([2], mm);;
  for g in words do
    gprime := FreeReduce(Concatenation(ym, g));;
    triedCount := triedCount + 1;;
    if gprime <> [] and IsIntegral(gprime) then
      Add(foundAdditional, rec(m:=mm, g:=g, gprime:=gprime));;
    fi;
  od;
od;;

Print("tried=", triedCount, "  integral pairs found (excluding trivial gprime=[]): ",
      Length(foundAdditional), "\n");
if Length(foundAdditional) > 0 then
  Print("FOUND non-trivial integral candidates (ALL ", Length(foundAdditional), "):\n");
  for rr in foundAdditional do
    Print("  m=", rr.m, " g=", rr.g, " g'=", rr.gprime, "\n");
  od;
  distinctGprime := Set(List(foundAdditional, rr->rr.gprime));;
  Print("DISTINCT g' values (deduplicated): ", Length(distinctGprime), "\n");
  for dg in distinctGprime do Print("  ", dg, "\n"); od;
else
  Print("NONE FOUND -- absent up to radius R (maxSyl=", maxSyl, ", maxExp=", maxExp,
        ", mRange=", mRange, ")\n");
fi;

Print("\nA4_TORUSGAP1_DONE\n");
