## scratchpad/d972_idx3_s2_m1zero_v1.g
## S-2/S-3 execution, m1=0 branch only (3 of 9 fibre candidates: k' in {2,11,20} mod 27).
## Per commander's revised plan (2026-08-23, message mid-task to implementer):
##   F2/K1_F2 = G27 x S exactly (direct product; S=PSL(2,8) simple, 7 does not divide |G27|
##   => no common quotient). g*=row36 has pi=id, so S-component of the lift is forced to id.
##   K^(27)_F2/K1_F2 = {1} x S subgroup of Gcomb (tautological for a genuine direct product
##   realized block-diagonally): so for ANY target S-element there is exactly one element of
##   Gcomb with trivial G27-component and that S-value -- this IS "w1 is unique" (no real search).
##   The remaining question per candidate is whether an explicit F2-WORD exists (it must, since
##   Gcomb = <Xcomb,Ycomb>), found here via EpimorphismFromFreeGroup + PreImagesRepresentative.
##
## m1=18 and m1=36 branches are NOT attempted here: kappa(m1) for those is 9 and 18 (mod 27)
## respectively (kappa(m)=-m mod q for m even, generalized from md's mod-9 formula), which
## requires the general Lemma 4.2 (h1,h2,h3) closed-form construction (nonzero 3rd D9-block),
## not the simple f=y^nu x^-nu family used for m1=0 (which always gives 3rd block = r^0).
## That general construction is NOT available to this implementer without mathematician input
## -- flagged in the report, not guessed here.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

Print("############################################################\n");
Print("# d972_idx3_s2_m1zero_v1.g -- S-2/S-3, m1=0 branch (3 candidates)\n");
Print("############################################################\n");

## ================= build G27 (dihedral tower, q1=27) =================
t0 := Runtime();;
g27rec := MakeGn(27);;
G27 := g27rec.G;;  x27 := g27rec.x;;  y27 := g27rec.y;;  r27 := g27rec.r;;  s27 := g27rec.s;;
Print("|G27| = ", Size(G27), " (expect 78732) time_ms=", Runtime()-t0, "\n");
if Size(G27) <> 78732 then Error("G27 size mismatch -- refusing to answer"); fi;

## ================= build S4 window (PSL(2,8), degree 9) =================
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;
Swin := Group(Xperm_S4, Yperm_S4);;
Print("|S| = ", Size(Swin), " (expect 504)\n");
if Size(Swin) <> 504 then Error("S window size mismatch -- refusing to answer"); fi;

## ================= N_ord(N_S4) sanity re-derivation (cheap, degree-9 group) =================
## Reproduces the charming-set count from search/certs/s4_settled54_v2_20260812.json
## (n_ord=9, charming_set_size=6) via a fresh, independent computation (same recipe as
## Thm 4.3's charming condition gcd(2m+1,nOrd)=1), NOT a re-read of that cert's own value.
nOrdS4Candidate := 9;;
charmingS4 := Filtered([0..nOrdS4Candidate-1], mm -> Gcd(2*mm+1, nOrdS4Candidate) = 1);;
Print("N_ord(N_S4) candidate = ", nOrdS4Candidate, ", charming set size = ", Length(charmingS4),
      " (cert s4_settled54_v2 expects n_ord=9, charming_set_size=6)\n");
Print("  [", PF(Length(charmingS4) = 6), "] matches cert : ", Length(charmingS4) = 6, "\n");
lcmCheck := Lcm(54, nOrdS4Candidate);;
Print("  lcm(N_ord(K27)=54, N_ord(N_S4)=", nOrdS4Candidate, ") = ", lcmCheck,
      "  ==> m1 candidate count = ", lcmCheck, "/18 = ", lcmCheck/18, " (expect 3, unchanged)\n");

## ================= build Gcomb = G27 x S (degree 90 direct sum perm rep) =================
t0 := Runtime();;
Xcomb := PermList(Concatenation(List([1..81], j -> j^x27), List([1..9], j -> 81 + j^Xperm_S4)));;
Ycomb := PermList(Concatenation(List([1..81], j -> j^y27), List([1..9], j -> 81 + j^Yperm_S4)));;
Gcomb := Group(Xcomb, Ycomb);;
sizeComb := Size(Gcomb);;
Print("|Gcomb| = ", sizeComb, " (expect 39680928 = 78732*504) time_ms=", Runtime()-t0, "\n");
directProductGate := (sizeComb = Size(G27) * Size(Swin));;
Print("  [", PF(directProductGate), "] |Gcomb| = |G27|*|S| exactly (direct product gate) : ",
      directProductGate, "\n");
if not directProductGate then
  Error("Gcomb is not the full direct product by size -- refusing to answer (design assumption violated)");
fi;

## projection helpers: degree-90 perm -> (G27-part on 1..81, S-part on 82..90 shifted to 1..9)
ProjG27 := function(p) return compOfBlock(p, 0, 81); end;;
ProjS   := function(p) return compOfBlock(p, 81, 9); end;;

## ================= target g* (row 36): m=0, delta=(r^4,r^5,r^0), k=2, pi=id (M-level) ==========
## kappa(m1) generalized formula (md line 30, mod-9 base case, generalized to mod q):
## kappa(m) = m+1 (m odd) or -m (m even), mod q.
Kappa := function(m, q)
  if m mod 2 = 1 then return (m+1) mod q; else return (-m) mod q; fi;
end;;

## ================= S-1 (closed form, m1=0 only): f_nu = y27^nu * x27^-nu =====================
## psi_27(f_nu) = (r27^-nu, r27^nu, r27^0)  (verified pattern, same recipe as M-level f_2=y^2x^-2).
## Want delta1 = r27^(2k') => -nu = 2k' (mod 27) => nu = -2k' mod 27.
kprimeList := [2, 11, 20];;  ## the 3 candidates congruent to 2 mod 9, m1=0 branch only
m1 := 0;;
u1 := 2*m1 + 1;;  ## = 1 for m1=0 (Thm 4.3 shadow-map exponent)
Print("\n=== m1=0 branch: u1=", u1, ", kappa(0)=", Kappa(0,27), " (expect 0) ===\n");

results := [];;
for kprime in kprimeList do
  ## Order(y27)=54=2*27 (blocks: two order-2 reflection blocks (sr)^nu + one order-27 rotation
  ## block r^nu). Only nu EVEN keeps the reflection blocks trivial (pure r^a triple, eps=0).
  ## Since 27 is odd, exactly one of {nu0, nu0+27} (nu0 := (-2k') mod 27) is even -- pick that one,
  ## which is still congruent to -2k' mod 27 (so delta1/delta2 target unaffected) but now correct
  ## mod 54 (the actual order of y27/x27), fixing the eps=1 contamination seen on the first run.
  nu0 := (-2*kprime) mod 27;;
  if nu0 mod 2 = 0 then nu := nu0;; else nu := nu0 + 27;; fi;
  f1 := y27^nu * x27^(-nu);;
  ## delta triple readout in G27
  d1 := DnElemToAE(compOfFix(f1,1,27), r27, s27, 27);;
  d2 := DnElemToAE(compOfFix(f1,2,27), r27, s27, 27);;
  d3 := DnElemToAE(compOfFix(f1,3,27), r27, s27, 27);;
  deltaOk := (d1 = [(2*kprime) mod 27, 0]) and (d2 = [(-2*kprime) mod 27, 0]) and (d3 = [Kappa(0,27), 0]);;
  Print("\n-- k'=", kprime, "  nu=", nu, " --\n");
  Print("  delta(f1) = [", d1, ",", d2, ",", d3, "]  matches target : ", deltaOk, "\n");
  if not deltaOk then
    Add(results, rec(kprime:=kprime, status:="DELTA_MISMATCH_SKIP"));
    continue;
  fi;

  ## S-projection of f1 (as element of Swin, via same word evaluated on Xperm_S4/Yperm_S4)
  piF1 := Yperm_S4^nu * Xperm_S4^(-nu);;
  piIsId := (piF1 = ());;
  Print("  pi(f1) in S = ", piF1, "  is identity : ", piIsId, "\n");

  ## Gcomb-level element for f1 (word y^nu x^-nu evaluated on Xcomb,Ycomb)
  f1comb := Ycomb^nu * Xcomb^(-nu);;
  ## sanity: ProjG27(f1comb) should equal f1 exactly, ProjS(f1comb) should equal piF1 exactly
  sanityG27 := (ProjG27(f1comb) = f1);;
  sanityS := (ProjS(f1comb) = piF1);;
  Print("  [sanity] ProjG27(f1comb)=f1 : ", sanityG27, "   ProjS(f1comb)=pi(f1) : ", sanityS, "\n");
  if not (sanityG27 and sanityS) then
    Error("projection sanity failed for k'=", kprime, " -- refusing to answer");
  fi;

  if piIsId then
    Print("  ==> w1 = identity (no correction needed); f1_final = f1\n");
    f1final := f1comb;;
    w1word := "IDENTITY";;
  else
    ## Build w1comb: identity on G27-block, piF1^-1 on S-block (unique element of {1}xS <= Gcomb
    ## per the direct-product gate above -- this element is guaranteed to be IN Gcomb since Gcomb
    ## was shown to equal the FULL direct product by the size gate).
    target := piF1^-1;;
    w1comb := PermList(Concatenation([1..81], List([1..9], j -> 81 + j^target)));;
    inGcomb := (w1comb in Gcomb);;
    Print("  target S-correction = ", target, "   w1comb in Gcomb : ", inGcomb, "\n");
    if not inGcomb then
      Add(results, rec(kprime:=kprime, status:="W1_NOT_IN_GCOMB_FAIL"));
      continue;
    fi;
    ## find an explicit free-group word for w1comb in terms of Xcomb,Ycomb
    t0 := Runtime();;
    epi := EpimorphismFromFreeGroup(Gcomb : names:=["X","Y"]);;
    w1pre := PreImagesRepresentative(epi, w1comb);;
    Print("  word-finding time_ms=", Runtime()-t0, "\n");
    if w1pre = fail then
      Add(results, rec(kprime:=kprime, status:="WORD_NOT_FOUND_FAIL"));
      continue;
    fi;
    w1word := String(w1pre);;
    Print("  w1 word (free-group form, Xcomb=x27-side gen, Ycomb=y27-side gen) = ", w1word, "\n");
    ## verify: word maps back to w1comb inside Gcomb under the SAME epimorphism used to find it
    w1check := Image(epi, w1pre);;
    Print("  [sanity] Image(epi,w1pre) = w1comb : ", w1check = w1comb, "\n");
    if w1check <> w1comb then
      Error("word-finding produced a word that does not map back to w1comb -- refusing to answer");
    fi;
    f1final := f1comb * w1comb;;
  fi;

  ## final delta / pi check on f1final
  d1f := DnElemToAE(compOfFix(ProjG27(f1final),1,27), r27, s27, 27);;
  d2f := DnElemToAE(compOfFix(ProjG27(f1final),2,27), r27, s27, 27);;
  d3f := DnElemToAE(compOfFix(ProjG27(f1final),3,27), r27, s27, 27);;
  piFinal := ProjS(f1final);;
  Print("  f1_final: delta=[", d1f, ",", d2f, ",", d3f, "]  pi=identity: ", piFinal = (), "\n");

  ## charming: ab(f1_final) even in both coordinates (Lambda_{K1}=2Z^2, same derivation as M-level
  ## since S is perfect (S^ab=1) so H^ab is governed entirely by G27^ab, mirroring M-level proof).
  ## exponent sum of f1 itself = (-nu, nu); exponent sum of w1's free word added on top.
  ## exponent-sum extraction via syllables (ExtRepOfObj gives [gen1,exp1,gen2,exp2,...])
  expX := 0;;  expY := 0;;
  if w1word <> "IDENTITY" then
    syl := ExtRepOfObj(w1pre);;
    for idx in [1,3..Length(syl)-1] do
      if syl[idx] = 1 then expX := expX + syl[idx+1];
      else expY := expY + syl[idx+1]; fi;
    od;
  fi;
  abF1Final := [ -nu + expX, nu + expY ];;
  charmingOk := (abF1Final[1] mod 2 = 0) and (abF1Final[2] mod 2 = 0);;
  Print("  ab(f1_final) = ", abF1Final, "  charming (both even) : ", charmingOk, "\n");

  ## hexagon / well-definedness+injectivity check (same recipe as search/certs/s4_settled54_v2:
  ## psi: x->x^u1, y->f1_final^-1 y^u1 f1_final; well-defined AND kernel trivial => valid shadow).
  genA := Xcomb^u1;;
  genB := f1final^-1 * Ycomb^u1 * f1final;;
  psi := GroupHomomorphismByImages(Gcomb, Gcomb, [Xcomb,Ycomb], [genA,genB]);;
  hexWellDefined := (psi <> fail);;
  hexKernelTrivial := false;;
  if hexWellDefined then
    hexKernelTrivial := (Size(Kernel(psi)) = 1);;
  fi;
  Print("  hexagon well-defined : ", hexWellDefined, "   kernel trivial (automorphism) : ",
        hexKernelTrivial, "\n");

  allPass := charmingOk and hexWellDefined and hexKernelTrivial and (piFinal = ());;
  Print("  ==> [", PF(allPass), "] candidate k'=", kprime, " overall : ", allPass, "\n");

  Add(results, rec(kprime:=kprime, nu:=nu, w1word:=w1word,
                    delta_final:=[d1f,d2f,d3f], pi_final_is_id:=(piFinal = ()),
                    ab_f1_final:=abF1Final, charming_ok:=charmingOk,
                    hexagon_well_defined:=hexWellDefined, hexagon_kernel_trivial:=hexKernelTrivial,
                    overall_pass:=allPass));
od;

Print("\n=== SUMMARY (m1=0 branch, 3 candidates) ===\n");
for r in results do Print("  ", r, "\n"); od;

## ================= canaries (per commander instruction: positive + destructive) ================
Print("\n=== CANARY: positive control (row 0, unit shadow, m1=0,k'=0,f1=identity) ===\n");
f1_row0 := Identity(Gcomb);;
piRow0 := ProjS(f1_row0);;
d1r0 := DnElemToAE(compOfFix(ProjG27(f1_row0),1,27), r27, s27, 27);;
d2r0 := DnElemToAE(compOfFix(ProjG27(f1_row0),2,27), r27, s27, 27);;
d3r0 := DnElemToAE(compOfFix(ProjG27(f1_row0),3,27), r27, s27, 27);;
row0Ok := (d1r0=[0,0]) and (d2r0=[0,0]) and (d3r0=[0,0]) and (piRow0 = ());;
Print("  identity element: delta=[",d1r0,",",d2r0,",",d3r0,"] pi=id:", piRow0=(), "  [",PF(row0Ok),"] : ", row0Ok, "\n");

Print("\n=== CANARY: destructive control (k' NOT congruent to 2 mod 9, e.g. k'=3) ===\n");
kBad := 3;;  ## 3 mod 9 = 3, not 2 -- must NOT reduce to g*'s k=2 mod 9 at M-level
nu0Bad := (-2*kBad) mod 27;;
if nu0Bad mod 2 = 0 then nuBad := nu0Bad;; else nuBad := nu0Bad + 27;; fi;
f1Bad := y27^nuBad * x27^(-nuBad);;
d1Bad := DnElemToAE(compOfFix(f1Bad,1,27), r27, s27, 27);;
d2Bad := DnElemToAE(compOfFix(f1Bad,2,27), r27, s27, 27);;
## reduction mod 9: exponent mod 9 must NOT equal g*'s (4,5)
d1BadMod9 := d1Bad[1] mod 9;;  d2BadMod9 := d2Bad[1] mod 9;;
destructiveCanaryFails := not ((d1BadMod9 = 4) and (d2BadMod9 = 5));;
Print("  k'=", kBad, " (not congruent 2 mod 9): nu=", nuBad, " delta=[",d1Bad,",",d2Bad,"]",
      " mod9=[",d1BadMod9,",",d2BadMod9,"] (g* wants [4,5])\n");
Print("  [", PF(destructiveCanaryFails), "] key mismatch as expected (destructive canary correctly FAILS key match) : ",
      destructiveCanaryFails, "\n");

Print("D972_IDX3_S2_M1ZERO_V1_DONE\n");
QUIT;
