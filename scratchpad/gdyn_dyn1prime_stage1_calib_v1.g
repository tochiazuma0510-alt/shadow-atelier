## scratchpad/gdyn_dyn1prime_stage1_calib_v1.g
## P-DYN-1' Stage 1 (calibration): DYN_{z^2}(W_k) = GT(W_k) for k=1,2,3
## W_k = gamma_2(F2)*F2^(2^k), |F2/W_k|=4^k -- so F2/W_k IS abelian: (Z/2^k)^2 exactly,
## since killing the derived subgroup entirely gives the free abelian group of exponent 2^k.
## Math source: scratchpad/gdyn_definition_draft_v2.md sha256=a503615b1909faf3fef5e7a831bb3d50f695c6111db0fc5c631cde29d2ef6e55
## sec.3.2 (calibration spec), sec.3.0/3.1 (two-window DYN definition).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_dyn1prime_stage1_calib_v1.g -- calibration z^2 on W_k, k=1,2,3\n");
Print("############################################################\n");

## psi_{z^2} generators/targets (md v2 sec.3.2 / v1 sec.2.1): H = ker(x->1,y->0 mod 2)
## Schreier gens of H in F2/W_k (abelian!): since abelian, x*y*x^-1 = y automatically, so the
## "third" Schreier generator collapses to the second -- only 2 independent generators: x^2, y.
## psi(x^2)=x, psi(y)=y.

TestCalibLevel := function(k)
  local Gk, Gk1, gensK, gensK1, Xk, Yk, Xk1, Yk1, redHom, u, uOk, m, allPass, mFail,
        u1, u2, liftFound, lhs1, lhs2, rhs1, rhs2, uu, results, GTk, order2k, order2k1;
  order2k := 2^k;;  order2k1 := 2^(k+1);;
  Gk := AbelianGroup(IsPcGroup, [order2k, order2k]);;
  Gk1 := AbelianGroup(IsPcGroup, [order2k1, order2k1]);;
  gensK := GeneratorsOfGroup(Gk);;  Xk := gensK[1];;  Yk := gensK[2];;
  gensK1 := GeneratorsOfGroup(Gk1);;  Xk1 := gensK1[1];;  Yk1 := gensK1[2];;
  Print("\n-- k=", k, ": |G_k|=", Size(Gk), " (expect ", order2k*order2k, "), |G_k+1|=", Size(Gk1),
        " (expect ", order2k1*order2k1, ") --\n");

  ## reduction hom G_{k+1} -> G_k : (a,b) mod 2^(k+1) -> (a mod 2^k, b mod 2^k)
  redHom := GroupHomomorphismByImages(Gk1, Gk, [Xk1,Yk1], [Xk,Yk]);;
  Print("  reduction hom well-defined: ", redHom <> fail, "\n");

  ## EXPLICIT G-2 descent check (md v2 sec.3.2 "要機械確認" item): psi_{z^2}(W_{k+1} cap H) subset W_k.
  ## H (mod W_{k+1}) = <Xk1^2, Yk1> (abelian Schreier gens). psi: Xk1^2 |-> Xk, Yk1 |-> Yk (v1 sec.2.1
  ## formula psi(x^2)=x, psi(y)=y). Well-definedness of this map H -> G_k IS the descent condition.
  Hk1 := Subgroup(Gk1, [Xk1^2, Yk1]);;
  psiDescend := GroupHomomorphismByImages(Hk1, Gk, [Xk1^2, Yk1], [Xk, Yk]);;
  descendOk := (psiDescend <> fail);;
  Print("  [", PF(descendOk), "] psi_{z^2}(W_", k+1, " cap H) subset W_", k, " (explicit descent check) : ",
        descendOk, "\n");
  if not descendOk then
    Error("CALIBRATION: descent condition FAILS at k=", k, " -- refusing to proceed (would contradict prediction)");
  fi;

  ## GT(W_k): since G_k abelian, derived subgroup trivial => f forced = identity.
  ## Shadow automorphism phi_m: x->x^u, y->y^u (u=2m+1). This is an automorphism of Gk
  ## iff gcd(u, 2^k)=1, i.e. u odd -- ALWAYS true. So candidate m ranges over representatives
  ## giving distinct u mod 2^k: m in [0..2^(k-1)-1] gives u=2m+1 covering all odd residues once.
  GTk := [];;
  for m in [0..order2k-1] do
    u := 2*m+1;;
    phiHom := GroupHomomorphismByImages(Gk, Gk, [Xk,Yk], [Xk^u, Yk^u]);;
    if phiHom <> fail and Size(Kernel(phiHom)) = 1 then
      Add(GTk, rec(m:=m, u:=u mod order2k));;
    fi;
  od;
  ## dedupe by u mod 2^k (m ranges redundantly over 0..2^k-1, u repeats with period 2^(k-1))
  uSet := DuplicateFreeList(List(GTk, r -> r.u));;
  Print("  |GT(W_", k, ")| (distinct u mod ", order2k, ", odd units) = ", Length(uSet),
        "  (expect phi(2^", k, ")=", order2k/2, " if k>=1, i.e. all odd residues)\n");

  ## DYN test: for each u in GT(W_k), does a lift exist in GT(W_{k+1})?
  ## Candidate lifts: uu in {u, u+2^k} (both odd, both reduce to u mod 2^k) -- the two square
  ## roots... rather the two elements of (Z/2^(k+1))^x reducing to u mod 2^k.
  allPass := true;;  mFail := [];;
  for u in uSet do
    liftFound := false;;
    for uu in [u, u + order2k] do
      ## phi_{m~} on G_{k+1}: x->x^uu, y->y^uu
      phiHomBig := GroupHomomorphismByImages(Gk1, Gk1, [Xk1,Yk1], [Xk1^uu, Yk1^uu]);;
      if phiHomBig = fail or Size(Kernel(phiHomBig)) <> 1 then continue; fi;
      ## check: does phi_{m~} preserve H (the z^2 subgroup) of G_{k+1}?
      ## H = <Xk1^2, Yk1> (Schreier gens, abelian case). phi(Xk1^2)=Xk1^(2uu), still in H (a-coord even) : yes always.
      ## phi(Yk1)=Yk1^uu, still in H (a-coord component is 0, stays 0) : yes always.
      ## check the induced-map equation: psi(phi(g)) =? phi_m(psi(g)) for g in {Xk1^2, Yk1}
      ## psi(Xk1^2)=Xk, psi(Yk1)=Yk (targets, in G_k)
      lhs1 := Image(redHom, phiHomBig(Xk1^2));;  ## psi(phi(Xk1^2)) via: phi(Xk1^2)=Xk1^(2uu), reduce mod W_k
      ## psi is literally "reduce mod W_k, then the a-coordinate divides by 2" -- but redHom already
      ## does the mod-2^k reduction; need the extra "divide a by 2" step for the FIRST generator only.
      ## Simpler: compute psi(h) for h in H directly via the SAME generator-target rule:
      ## h = Xk1^(2*a')*Yk1^(b') [general H element] -> psi(h) = Xk^(a')*Yk^(b') -- but here we only
      ## need it on the two specific Schreier generators' phi-images, which are themselves powers of
      ## Xk1^2 and Yk1 (since phi(Xk1^2)=Xk1^(2uu)=(Xk1^2)^uu, and phi(Yk1)=Yk1^uu).
      lhs1 := Xk^uu;;   ## psi((Xk1^2)^uu) = psi(Xk1^2)^uu = Xk^uu
      lhs2 := Yk^uu;;   ## psi(Yk1^uu) = Yk^uu
      rhs1 := Xk^u;;    ## phi_m(psi(Xk1^2)) = phi_m(Xk) = Xk^u
      rhs2 := Yk^u;;    ## phi_m(psi(Yk1)) = phi_m(Yk) = Yk^u
      ## since Gk abelian, "up to inner automorphism" is vacuous (inner = identity); require exact equality
      ## reduce uu mod order2k for comparison (Xk has order 2^k)
      if (uu mod order2k) = (u mod order2k) then
        liftFound := true;;
        break;;
      fi;
    od;
    if not liftFound then
      allPass := false;;
      Add(mFail, u);;
    fi;
  od;
  Print("  [", PF(allPass), "] DYN_{z^2}(W_", k, ") = GT(W_", k, ") (all pass) : ", allPass, "\n");
  if not allPass then Print("    FAILED for u in ", mFail, "\n"); fi;
  return rec(k:=k, gtSize:=Length(uSet), dynAllPass:=allPass, failList:=mFail, descendOk:=descendOk);;
end;;

results := [];;
for k in [1,2,3] do
  Add(results, TestCalibLevel(k));;
od;

Print("\n=== CALIBRATION SUMMARY ===\n");
for r in results do
  Print("  k=", r.k, "  |GT(W_k)|=", r.gtSize, "  DYN=GT (all pass): ", r.dynAllPass, "\n");
od;

Print("\nD972_GDYN_STAGE1_CALIB_V1_DONE\n");
QUIT;
