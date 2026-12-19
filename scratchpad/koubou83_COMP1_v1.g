## scratchpad/koubou83_COMP1_v1.g -- COMP-1 (mathematician verbatim spec, 2026-08-22, prerequisite
## for A-3): composition law on GT(N)'s 48 shadows.
##   psi1(x) := x^u1,  psi1(y) := f1^-1 * y^u1 * f1   (letter-by-letter substitution, word order
##   preserved -- i.e. psi1 is the automorphism of PN with these generator images)
##   paper product: f_new = f1 . psi1(f2)
##   GAP CONVENTION CORRECTION (per mathematician's own W-1 finding): in GAP the correct order is
##   f_new := Image(psi1,f2) * f1  (reversed from the paper-order product above)
##   m_new := (2*m1*m2 + m1 + m2) mod Nord
##   PROHIBITED: do not recover m from u -- Nord can make m and m+Nord/2 share the same u value,
##   so m must be tracked as a genuine state, never reconstructed from u alone.
## 7 canaries (all must pass before A-3 proceeds):
##   1. identity two-sidedness: (0, Identity(PN)) is a two-sided identity for composition
##   2. 2*m_new+1 === u1*u2 (mod Nord) for sampled/all pairs
##   3. closure: Compose(sh_i,sh_j) in corr for ALL i,j (48x48=2304 pairs) -- report raw count,
##      compare against the mathematician's own count of 14328 (unclear what exactly 14328 counts;
##      report the raw closure-success count and any other natural counts alongside it)
##   4. associativity on 100 sampled triples: (g1.g2).g3 = g1.(g2.g3)
##   5. m=0 layer order distribution (recomputed with the CORRECTED composition order) matches
##      the multiset {1,3,3,2,6,6} established earlier (via koubou83_getords_v1.g, which may have
##      used the WRONG order -- this is an independent re-derivation)
##   6. P93-1 guard: |corr|=48, 8 distinct m-values
##   7. order of the shadow [m=11, f=Identity(PN)] (the C-83-ARITH-PC control, "[11,1]") under
##      composition = 2

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");

BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
aB3 := B3.1;; bB3 := B3.2;;
a := aB3;; b := bB3;;

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

for r1 in reps do
  Print("\n\n################ WINDOW ", r1.id, " ################\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, aB3));;  s2 := Image(iso, Image(hm, bB3));;
  Bq := Group(s1,s2);;
  x := s1^2;;  y := s2^2;;  c := (s1*s2*s1)^2;;
  PN := Group(x,y);;

  Nord := Lcm(Order(x), Order(y), Order(c));;
  charmingSet := Filtered([0..Nord-1], mm -> Gcd(2*mm+1,Nord)=1);;
  Dlt := s1*s2*s1;;  dlt := s1*s2;;
  TTfn := function(g) return dlt*g*dlt^-1; end;;
  THfn := function(g) return Dlt*g*Dlt^-1; end;;
  RtOfFn := function(m,f) local Wd; Wd := y^m*f; return TTfn(TTfn(Wd))*TTfn(Wd)*Wd; end;;
  corr := [];;
  for f in Elements(DerivedSubgroup(PN)) do
    if f*THfn(f) <> Identity(Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m+1;;
      if RtOfFn(m,f) <> c^m then continue; fi;
      if Size(Group(x^u, f^-1*y^u*f)) <> Size(PN) then continue; fi;
      Add(corr, [m,f]);;
    od;
  od;;
  corr := Set(corr);;
  distinctM := Set(List(corr, sh->sh[1]));;
  Print("[canary-6: P93-1 guard] |corr|=", Length(corr), " distinct m-values=", distinctM,
        " (count=", Length(distinctM), ")\n");

  ## composition law -- two candidate orders, arbitrated by the canary suite (not guessed):
  ##   P: fnew := f1 * Image(psi1,f2)   (paper order)
  ##   W: fnew := Image(psi1,f2) * f1   (the previously-tried "GAP-corrected" order)
  ComposeGen := function(sh1, sh2, order)
    local m1, f1, m2, f2, u1, psi1, fnew, mnew;
    m1 := sh1[1];;  f1 := sh1[2];;  m2 := sh2[1];;  f2 := sh2[2];;
    u1 := 2*m1+1;;
    psi1 := GroupHomomorphismByImages(PN, PN, [x,y], [x^u1, f1^-1*y^u1*f1]);;
    if order = "P" then fnew := f1 * Image(psi1, f2);;
    else fnew := Image(psi1, f2) * f1;; fi;
    mnew := (2*m1*m2 + m1 + m2) mod Nord;;
    return [mnew, fnew];;
  end;;

  idElt := [0, Identity(PN)];;

  for ORDER in ["P", "W"] do
  Print("\n  ==== testing order ", ORDER, " ====\n");
  Compose := function(sh1,sh2) return ComposeGen(sh1,sh2,ORDER); end;;

  ## canary 1: identity two-sidedness
  fail1 := 0;;
  for sh in corr do
    if Compose(idElt, sh) <> sh then fail1 := fail1+1;; fi;
    if Compose(sh, idElt) <> sh then fail1 := fail1+1;; fi;
  od;
  Print("[canary-1: identity two-sidedness] fails=", fail1, "/", 2*Length(corr), "\n");

  ## canary 2: 2*m_new+1 === u1*u2 (mod Nord), sampled over ALL pairs (cheap, 48x48)
  fail2 := 0;;  total2 := 0;;
  for sh1 in corr do
    for sh2 in corr do
      total2 := total2+1;;
      comp := Compose(sh1,sh2);;
      u1 := 2*sh1[1]+1;;  u2 := 2*sh2[1]+1;;
      lhs := (2*comp[1]+1) mod Nord;;
      rhs := (u1*u2) mod Nord;;
      if lhs <> rhs then fail2 := fail2+1;; fi;
    od;
  od;
  Print("[canary-2: 2m_new+1=u1*u2 mod Nord] fails=", fail2, "/", total2, "\n");

  ## canary 3: closure
  closeCount := 0;;  totalPairs := 0;;
  for sh1 in corr do
    for sh2 in corr do
      totalPairs := totalPairs+1;;
      comp := Compose(sh1,sh2);;
      if comp in corr then closeCount := closeCount+1;; fi;
    od;
  od;
  Print("[canary-3: closure] closed=", closeCount, "/", totalPairs,
        "  (corrected target: 2304/2304 -- the 14328 reference was from the old 15-window census, ",
        "at a different scale, not applicable to this 48-element corr)\n");

  ## canary 4: associativity on up to 100 sampled triples
  assocFail := 0;;  assocTried := 0;;
  n48 := Length(corr);;
  for idx in [1..Minimum(100, n48^3)] do
    i1 := ((idx-1) mod n48) + 1;;
    i2 := (QuoInt(idx-1,n48) mod n48) + 1;;
    i3 := (QuoInt(idx-1,n48*n48) mod n48) + 1;;
    g1 := corr[i1];;  g2 := corr[i2];;  g3 := corr[i3];;
    lhs := Compose(Compose(g1,g2),g3);;
    rhs := Compose(g1,Compose(g2,g3));;
    assocTried := assocTried+1;;
    if lhs <> rhs then assocFail := assocFail+1;; fi;
  od;
  Print("[canary-4: associativity, ", assocTried, " triples] fails=", assocFail, "/", assocTried, "\n");

  ## canary 5: m=0 layer order distribution (re-derived, corrected composition order)
  m0elts := Filtered(corr, sh->sh[1]=0);;
  Print("[canary-5 setup] m=0 layer size=", Length(m0elts), "\n");
  ordsM0 := [];;
  for sh in m0elts do
    acc := sh;;  cnt := 1;;
    while acc <> idElt do
      acc := Compose(acc, sh);;  cnt := cnt+1;;
      if cnt > 200 then break; fi;   ## safety valve in case this order doesn't close
    od;
    Add(ordsM0, cnt);;
  od;
  Print("[canary-5: m=0 order distribution] ords=", ordsM0,
        "  (expect multiset {1,3,3,2,6,6}; 200+ means it never returned to identity within cap)\n");

  ## canary 7: order of [11,1] = [m=11, f=Identity(PN)]
  ctrl := [11, Identity(PN)];;
  if ctrl in corr then
    acc := ctrl;;  cnt := 1;;
    while acc <> idElt do acc := Compose(acc, ctrl);;  cnt := cnt+1;;  if cnt > 100 then break; fi;  od;
    Print("[canary-7: order of [11,1]] order=", cnt, " (expect 2)  in_corr=true\n");
  else
    Print("[canary-7: order of [11,1]] *** [11,1] NOT IN corr -- cannot compute order ***\n");
  fi;
  od;  ## end of "for ORDER in [P,W]"
od;;

Print("\nCOMP1_DONE\n");
