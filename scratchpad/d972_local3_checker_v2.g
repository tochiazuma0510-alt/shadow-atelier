## scratchpad/d972_local3_checker_v2.g -- LOCAL-3 protocol (S1-S10, corrected v2), CHECKER system.
## Math source: scratchpad/local3_udih_anchor_and_s9_conventions_v1.md sec.A/B (sha16 55af94e165e4095d)
## Independent authorship: own GAP implementation, no shared code with the Python producer
## (scratchpad/d972_local3_producer_v2.py).

Read("search/probe/wac_v1/gap_output_prelude.g");
LoadPackage("json");;

Print("############################################################\n");
Print("# d972_local3_checker_v2.g -- LOCAL-3 anchor-corrected checker\n");
Print("############################################################\n");

u0inv := -1423828125/256;;
betaOld := 2;;
uDih := 1/128;;
Print("u0inv=",u0inv,"  u_dih=",uDih,"  (beta retained only for DC-7)\n");

ModFrac := function(fr, p)
  local num, den, deninv;
  num := NumeratorRat(fr) mod p;
  den := DenominatorRat(fr) mod p;
  deninv := den^-1 mod p;
  return (num * deninv) mod p;
end;;
CubeResidue := function(zModP, p) return PowerModInt(zModP, (p-1)/3, p); end;;
FindMu3Gen := function(p)
  local g, cand;
  for g in [2..p-1] do
    cand := PowerModInt(g, (p-1)/3, p);
    if cand <> 1 then return cand; fi;
  od;
  Error("no generator found");
end;;
DiscreteLogMu3 := function(val, omega, p)
  local cur, e;
  cur := 1;
  for e in [0,1,2] do
    if cur = val then return e; fi;
    cur := (cur * omega) mod p;
  od;
  Error("val not a power of omega");
end;;

## ================= corrected chain: S_anc := cube(u_dih) =================
RunChainAnchor := function(p, sgn, mu3GenPower, uExtraFactor, uDihVal)
  local out, s1, s2, uS4, uS4modp, uDihmodp, Su, Sanc, cprimeCode, omegaBase, omega, k3, psi;
  out := rec(p:=p, sgn:=sgn, anchor_source:="u_dih");;
  s1 := (p mod 9 = 1);;
  out.S1 := s1;;
  if not s1 then out.status := "STOP_S1_FAIL"; return out; fi;

  s2 := (NumeratorRat(u0inv) mod p <> 0) and (DenominatorRat(u0inv) mod p <> 0) and (p <> 2);;
  out.S2 := s2;;
  if not s2 then out.status := "STOP_S2_FAIL"; return out; fi;

  if sgn = 1 then uS4 := u0inv;;
  elif sgn = -1 then uS4 := 1/u0inv;;
  else Error("bad sgn"); fi;
  uS4 := uS4 * uExtraFactor;;

  uS4modp := ModFrac(uS4, p);;
  uDihmodp := ModFrac(uDihVal, p);;

  Su := CubeResidue(uS4modp, p);;
  Sanc := CubeResidue(uDihmodp, p);;
  out.Su := Su;;  out.Sanc := Sanc;;

  if (Su = 1) or (Sanc = 1) then out.status := "STOP_S5_FAIL_NONDISCRIMINATING"; return out; fi;

  if Su = Sanc then cprimeCode := 1;; else cprimeCode := 2;; fi;
  out.cprimeCode := cprimeCode;;
  if cprimeCode = 1 then out.cprime := 1;; else out.cprime := -1;; fi;

  omegaBase := FindMu3Gen(p);;
  omega := PowerModInt(omegaBase, mu3GenPower, p);;
  k3 := DiscreteLogMu3(Sanc, omega, p);;
  psi := DiscreteLogMu3(Su, omega, p);;
  out.k3anchor := k3;;  out.psi := psi;;
  out.S9_psi_eq_k3 := (psi = k3);;
  out.status := "OK";;
  return out;;
end;;

## ================= old beta-based chain (DC-7 comparison only) =================
RunChainOldBeta := function(p, sgn)
  local out, s1, s2, uS4, uS4modp, betamodp, Su, Sbeta, cprimeCode;
  out := rec(p:=p, sgn:=sgn, anchor_source:="beta_OLD");;
  s1 := (p mod 9 = 1);;
  if not s1 then out.status := "STOP_S1_FAIL"; return out; fi;
  s2 := (NumeratorRat(u0inv) mod p <> 0) and (DenominatorRat(u0inv) mod p <> 0) and (betaOld mod p <> 0);;
  if not s2 then out.status := "STOP_S2_FAIL"; return out; fi;
  if sgn = 1 then uS4 := u0inv;; else uS4 := 1/u0inv;; fi;
  uS4modp := ModFrac(uS4, p);;
  betamodp := betaOld mod p;;
  Su := CubeResidue(uS4modp, p);;
  Sbeta := CubeResidue(betamodp, p);;
  out.Su := Su;;  out.Sbeta := Sbeta;;
  if (Su=1) or (Sbeta=1) then out.status := "STOP_S5_FAIL_NONDISCRIMINATING"; return out; fi;
  if Su = Sbeta then cprimeCode := 1;; else cprimeCode := 2;; fi;
  if cprimeCode = 1 then out.cprime := 1;; else out.cprime := -1;; fi;
  out.status := "OK";;
  return out;;
end;;

RunStabilityAnchor := function(primes, sgn)
  local results, cprimes, agree, r, p;
  results := List(primes, p -> RunChainAnchor(p, sgn, 1, 1, uDih));;
  if not ForAll(results, r -> r.status = "OK") then
    return rec(primes:=primes, results:=results, agree:=fail);;
  fi;
  cprimes := List(results, r -> r.cprime);;
  agree := (Length(DuplicateFreeList(cprimes)) = 1);;
  return rec(primes:=primes, results:=results, cprimes:=cprimes, agree:=agree);;
end;;

## ================= prime scan =================
candidatePrimes := [19, 37, 73, 109, 127, 163, 181, 199, 271, 307, 379, 397];;
validPrimes := [];;  invalidPrimeDC4 := fail;;
Print("\n=== prime scan (anchor-based) ===\n");
for p in candidatePrimes do
  r := RunChainAnchor(p, 1, 1, 1, uDih);;
  Print("  p=",p,"  status=",r.status,"  Su=",r.Su,"  Sanc=",r.Sanc,"\n");
  if r.status = "OK" then Add(validPrimes, p);;
  elif r.status = "STOP_S5_FAIL_NONDISCRIMINATING" and invalidPrimeDC4 = fail then invalidPrimeDC4 := p;; fi;
od;
chosenPrimes := validPrimes{[1..3]};;
Print("chosen primes = ", chosenPrimes, "\n");

## ================= both D-5 branches =================
Print("\n=== both D-5 branches ===\n");
branchU0inv := RunStabilityAnchor(chosenPrimes, 1);;
branchU0 := RunStabilityAnchor(chosenPrimes, -1);;
Print("branch u_S4=u0inv_stored: cprimes=",branchU0inv.cprimes," agree=",branchU0inv.agree,"\n");
Print("branch u_S4=1/u0inv_stored: cprimes=",branchU0.cprimes," agree=",branchU0.agree,"\n");

## ================= 432-key canary (own independent JSON read) =================
Print("\n=== 432-key canary ===\n");
ReadFileRaw := function(path)
  local stream, content;
  stream := InputTextFile(path);;
  content := ReadAll(stream);;
  CloseStream(stream);;
  return content;;
end;;
censusData := JsonStringToGap(ReadFileRaw("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"));;
artifactData := JsonStringToGap(ReadFileRaw("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
cands := censusData.finite_index3_census.nonnormal_candidates;;
nn09 := fail;;  nn12 := fail;;
for c in cands do
  if c.candidate_id = "IDX3-NN-09" then nn09 := Set(c.row_indices);; fi;
  if c.candidate_id = "IDX3-NN-12" then nn12 := Set(c.row_indices);; fi;
od;
symdiff := Union(Difference(nn09,nn12), Difference(nn12,nn09));;
rows := artifactData.rows;;
badRows := [];;
for idx in symdiff do
  row := rows[idx+1];;
  key := row[2];;
  a1 := key[2][1][1];;
  k := (a1*5) mod 9;;
  if (k mod 3) = 0 then Add(badRows, idx);; fi;
od;
canaryPass := (Length(symdiff)=432) and (Length(badRows)=0);;
Print("|symdiff|=",Length(symdiff)," bad_rows=",badRows," PASS=",canaryPass,"\n");

## ================= DC-1 =================
Print("\n=== DC-1 (orientation flip) ===\n");
dc1U0inv := RunStabilityAnchor(chosenPrimes, -1);;
dc1U0 := RunStabilityAnchor(chosenPrimes, 1);;
Print("branch u0inv: orig=",branchU0inv.cprimes[1]," flipped=",dc1U0inv.cprimes[1],
      "  pass=",branchU0inv.cprimes[1]<>dc1U0inv.cprimes[1],"\n");
Print("branch u0: orig=",branchU0.cprimes[1]," flipped=",dc1U0.cprimes[1],
      "  pass=",branchU0.cprimes[1]<>dc1U0.cprimes[1],"\n");

## ================= DC-2 =================
Print("\n=== DC-2 (embedding flip) ===\n");
p0 := chosenPrimes[1];;
orig := RunChainAnchor(p0, 1, 1, 1, uDih);;
flippedGen := RunChainAnchor(p0, 1, 2, 1, uDih);;
dc2Pass := (orig.cprime = flippedGen.cprime) and (orig.S9_psi_eq_k3 = flippedGen.S9_psi_eq_k3);;
Print("orig cprime=",orig.cprime," flipped cprime=",flippedGen.cprime,"  pass=",dc2Pass,"\n");

## ================= DC-3 =================
Print("\n=== DC-3 (cube injection) ===\n");
a := 2;;  aPowNeg9 := a^(-9);;
orig2 := RunChainAnchor(p0, 1, 1, 1, uDih);;
injected := RunChainAnchor(p0, 1, 1, aPowNeg9, uDih);;
dc3Pass := (orig2.Su = injected.Su);;
Print("orig Su=",orig2.Su," injected Su=",injected.Su,"  pass=",dc3Pass,"\n");

## ================= DC-4 =================
Print("\n=== DC-4 (negative control) ===\n");
if invalidPrimeDC4 <> fail then
  dc4result := RunChainAnchor(invalidPrimeDC4, 1, 1, 1, uDih);;
  Print("p=",invalidPrimeDC4," status=",dc4result.status,
        "  pass=",dc4result.status="STOP_S5_FAIL_NONDISCRIMINATING","\n");
fi;

## ================= DC-6 (NEW: anchor flip) =================
Print("\n=== DC-6 (anchor flip, NEW) ===\n");
orig3 := RunChainAnchor(p0, 1, 1, 1, uDih);;
flippedAnchor := RunChainAnchor(p0, 1, 1, 1, 1/uDih);;
dc6Pass := (orig3.cprime <> flippedAnchor.cprime);;
Print("orig cprime=",orig3.cprime," flipped-anchor cprime=",flippedAnchor.cprime,"  pass=",dc6Pass,"\n");

## ================= DC-7 (NEW: vs old beta) =================
Print("\n=== DC-7 (vs old beta v1, NEW) ===\n");
oldU0inv := List(chosenPrimes, p -> RunChainOldBeta(p, 1));;
oldU0 := List(chosenPrimes, p -> RunChainOldBeta(p, -1));;
oldU0invC := oldU0inv[1].cprime;;
oldU0C := oldU0[1].cprime;;
newU0invC := branchU0inv.cprimes[1];;
newU0C := branchU0.cprimes[1];;
dc7a := (oldU0invC <> newU0invC);;
dc7b := (oldU0C <> newU0C);;
Print("branch u0inv: old(beta)=",oldU0invC," new(anchor)=",newU0invC,"  opposite=",dc7a,"\n");
Print("branch u0:    old(beta)=",oldU0C," new(anchor)=",newU0C,"  opposite=",dc7b,"\n");
if (not dc7a) or (not dc7b) then
  Print("*** DC-7 VIOLATION -- STOP ***\n");
fi;

Print("\nD972_LOCAL3_CHECKER_V2_DONE\n");
QUIT;
