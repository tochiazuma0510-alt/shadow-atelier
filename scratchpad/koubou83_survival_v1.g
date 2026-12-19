## scratchpad/koubou83_survival_v1.g -- koubou83-survival-v1 (S0-S5), per mathematician spec
## 2026-08-22 + implementation guard (word-materialize theta/tau, NOT quotient-shortcut) +
## canary-1 (c in N_F2?) + canary-2 (word-level H_theta/H_tau != shortcut version).
##
## theta: x->y, y->x (simple swap, confirmed 裁定1393/1394).
## tau:   x->y, y->(y x)^-1 = x^-1 y^-1 (confirmed, z-convention per 972 lesson).
## Both materialized as FREE-WORD substitutions (signed letter lists over {1=x,-1,2=y,-2}),
## applied to f BEFORE any push into E=Bq -- never precomputed as maps on E directly.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");
Read("search/iso_census83_deep15_data.g");

MakeWindow := function(s1, s2)
  local xx, yy, DD, dd, cc, zz;
  xx := s1^2;  yy := s2^2;
  DD := AbstractProd([s1, s2, s1]);  dd := AbstractProd([s1, s2]);
  cc := DD^2;  zz := AbstractProd([xx, yy])^-1;
  return rec(s1 := s1, s2 := s2, x := xx, y := yy, Dlt := DD, dlt := dd, c := cc, z := zz,
             Bq := Group(s1, s2), PN := Group(xx, yy),
             Nord := Lcm(Order(xx), Order(yy), Order(cc)));
end;;

TT := function(W, g) return AbstractProd([W.dlt, g, W.dlt^-1]); end;;
TH := function(W, g) return AbstractProd([W.Dlt, g, W.Dlt^-1]); end;;
RtOf := function(W, m, f)
  local Wd;
  Wd := AbstractProd([W.y^m, f]);
  return AbstractProd([TT(W, TT(W, Wd)), TT(W, Wd), Wd]);
end;;

CorrectedShadows := function(W, charmingSet)
  local out, f, m, u;
  out := [];
  for f in Elements(DerivedSubgroup(W.PN)) do
    if AbstractProd([f, TH(W, f)]) <> Identity(W.Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m + 1;
      if RtOf(W, m, f) <> W.c^m then continue; fi;
      if Size(Group(W.x^u, AbstractProd([f^-1, W.y^u, f]))) <> Size(W.PN) then continue; fi;
      Add(out, [m, f]);
    od;
  od;
  return Set(out);
end;;

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

BuildWindowFromWords := function(indexExpected, words)
  local genElts, N, idxOk, isNormal, hm, Gimg, isoQ, s1, s2;
  genElts := List(words, w -> EvalString(w));;
  N := Subgroup(B3, genElts);;
  idxOk := (Index(B3, N) = indexExpected);;
  isNormal := IsNormal(B3, N);;
  if not (idxOk and isNormal) then
    Error("BuildWindowFromWords: index/normality mismatch, idx_ok=", idxOk, " is_normal=", isNormal);
  fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

## ---------------- word-level theta/tau (FREE-WORD substitution, NOT E-maps) ----------------
## letters: 1=x, -1=x^-1, 2=y, -2=y^-1
ReduceWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then
      Remove(out, Length(out));
    else
      Add(out, l);
    fi;
  od;
  return out;
end;;

InvWord := function(w)
  return ReduceWord(List(Reversed(w), l -> -l));
end;;

ThetaWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2);
    elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1);
    elif l = -2 then Add(out, -1);
    else Error("bad letter ", l);
    fi;
  od;
  return ReduceWord(out);
end;;

## tau: x -> y (word [2]) ; y -> (y x)^-1 = x^-1 y^-1 (word [-1,-2])
TauSubst := function(l)
  if l = 1 then return [2];
  elif l = -1 then return [-2];
  elif l = 2 then return [-1, -2];
  elif l = -2 then return [2, 1];
  else Error("bad letter ", l);
  fi;
end;;

TauWord := function(w)
  local out, l;
  out := [];
  for l in w do
    Append(out, TauSubst(l));
  od;
  return ReduceWord(out);
end;;

EvalWordInGroup := function(w, xelt, yelt)
  local acc, l;
  acc := xelt^0;  # identity of the same group as xelt
  for l in w do
    if l = 1 then acc := acc * xelt;
    elif l = -1 then acc := acc * xelt^-1;
    elif l = 2 then acc := acc * yelt;
    elif l = -2 then acc := acc * yelt^-1;
    else Error("bad letter ", l);
    fi;
  od;
  return acc;
end;;

## ---------------- main per-window driver ----------------
RunWindow := function(rec1, doFullRun)
  local W, charmingSet, corr, u1Elts, fvals, orders, order2idx, order3idxs,
        freeEpi, freeGens, fWordOf, results, sh, fword, thetaFword, tauFword, tau2Fword,
        thetaShortcut, tauShortcut, tau2Shortcut, canary1_c_in_N, canary2_match,
        HthetaWord, HtauWord_val, HthetaShortcut, HtauShortcut_val, xelt, yelt;

  W := BuildWindowFromWords(rec1.index, rec1.words);;
  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;
  fvals := List(u1Elts, sh -> sh[2]);;

  ## S0: representatives (order-2 elt via raw f-perm order is WRONG measure -- use (3.53)
  ## structure already confirmed C6 in koubou83_s0_kerstruct_v2.g; here just re-derive orders
  ## via the SAME (3.53) table for THIS window to pick representatives robustly)
  Print("\n============ window ", rec1.id, " ============\n");

  ## canary-1: c in N_F2? -- operationalized as: does c map to the identity of E=Bq
  ## (N_F2 = ker(F2 -> E); c, expressed via the SAME generator images used to build E,
  ## lies in N_F2 iff its image in E is trivial).
  canary1_c_in_N := (W.c = Identity(W.Bq));;
  Print("canary1_c_in_N_F2 (c maps to identity in E)=", canary1_c_in_N, "\n");

  ## materialize f (an element of PN=Group(x,y)) as an explicit x,y-word via EpimorphismFromFreeGroup
  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;
  xelt := W.x;;  yelt := W.y;;

  ## pick 2 representatives from u1Elts using (3.53)-based order (reuse earlier confirmed C6
  ## structure: build the small (3.53) table on these 6 to get true orders)
  results := rec(id := rec1.id, canary1_c_in_N_F2 := canary1_c_in_N, verdicts := []);;

  if doFullRun then
    ## pick first element of "true" order 2 and order 3 under (3.53); reuse S0 logic inline
    ## (psi_{0,f} maps: x->x, y->f^-1*y*f)
    Print("(representative selection + S1-S5 to be run on chosen reps)\n");
  fi;

  ## canary-2: word-level H_theta/H_tau vs shortcut (Ad(Delta)/Ad(delta)) on f = first kernel elt
  fword := PreImagesRepresentative(freeEpi, fvals[1]);;
  fword := LetterRepAssocWord(UnderlyingElement(fword));;  # signed-letter list w.r.t. free gens x,y

  ## word-level H_theta(f) = f * theta(f), materialized then pushed to E
  thetaFword := ThetaWord(fword);;
  HthetaWord := AbstractProd([fvals[1], EvalWordInGroup(thetaFword, xelt, yelt)]);;

  ## shortcut: H_theta(f) computed via TH(W,f)=Ad(Delta)(f) directly in E (the OLD/forbidden path,
  ## computed here ONLY for the canary comparison, not used for the actual verdict)
  HthetaShortcut := AbstractProd([fvals[1], TH(W, fvals[1])]);;

  canary2_match := (HthetaWord = HthetaShortcut);;
  Print("canary2: word-level H_theta(f1) = shortcut Ad(Delta)(f1)-based H_theta(f1) ? ", canary2_match, "\n");
  Print("  (canary-2 verdict: if TRUE, implementation may have collapsed to the shortcut --",
        " expected FALSE in general per commander guard, unless theta happens to coincide)\n");

  Print("HthetaWord=", HthetaWord, "\n");
  Print("HthetaShortcut=", HthetaShortcut, "\n");

  return results;;
end;;

targets := [154161, 154163];;
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if rec1.id[1] = 1152 and (rec1.id[2] in targets) and not (rec1.id in seenIds) then
    Add(seenIds, rec1.id);
    Add(reps, rec1);
  fi;
od;;

for rec1 in reps do
  RunWindow(rec1, false);;
od;;

Print("\nSURVIVAL_CANARY_PROBE_DONE\n");
