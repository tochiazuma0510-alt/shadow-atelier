#############################################################################
## koubou157f_iota_i0c_v1.g
##
## Lane koubou157f-iota-v2 step S5 (docs/notes/iota_column_action_v1.md
## section 3.2, gate I0-c -- the single deciding fork for whether iota
## descends to E4 = Q4 x Pi4[3]).
##
## Builds Gamma_Q := <(a_i_perm, w_i_perm)> <= Q4 x Q4 and
##        Gamma_Pi := <(a_i_pc,   w_i_pc)>   <= Pi4[3] x Pi4[3]
## from the SAME frozen data already used for the iota a-word computation
## (no new group theory; Q4 is built as a plain GAP permutation group from
## the pinned marked_permutations, Pi4[3] is built from the pinned pc
## power/conjugate tables via GAP's standard SingleCollector -- this is the
## textbook way to realize a polycyclic presentation, not a new
## construction), and checks |Gamma_Q| = |Q4| and |Gamma_Pi| = |Pi4[3]|
## (per-factor sufficiency per the spec: E4 = Q4 x Pi4[3] direct product).
##
## Self-test / expected runtime: no ANUPQ, no heavy search. Building Q4 as a
## permutation group of degree 144 and Pi4[3] as a pc group of order 3^10 =
## 59049, then two small diagonal-subgroup Size() calls. Expected wall time
## a few seconds to low tens of seconds.
#############################################################################

Read("search/probe/wac_v1/gap_output_prelude.g");;
if LoadPackage("json") <> true then Error("157i0c: json package unavailable"); fi;

## Reuse D972Q3JointBlocks / D972Q3CheckedWrite / HexSHA256-availability from
## the TRACKED library-only prefix search/koubou157f_q3_chief_lib_v1.g
## (falsifier repair 2026-08-21, item 1: this used to Read an untracked
## scratchpad copy with only the whole original file's SHA pinned -- a
## decorative pin that says nothing about the untracked copy's own bytes,
## and a file absent in a fresh clone or GHA runner).
D972I0C_Q3ChiefWholeFileSha := "b95fc29b326c3d6a378249cdeb03595eed8d0211a7fe0358fc02447d70d5f755";;
D972I0C_Q3ChiefWholeFileBytes := 76867;;
D972I0C_Q3ChiefLibPath := "search/koubou157f_q3_chief_lib_v1.g";;
D972I0C_Q3ChiefLibSha := "35dc3e655cb22bc549f1ee919e9ab2d8023c0ba588d4b6c08d7f6917f437ea0d";;
D972I0C_Q3ChiefLibBytes := 76368;;
D972I0C_Q3ChiefWhole := StringFile("search/d972_b345_q3_chief_v1.g");;
if HexSHA256(D972I0C_Q3ChiefWhole) <> D972I0C_Q3ChiefWholeFileSha or
    Length(D972I0C_Q3ChiefWhole) <> D972I0C_Q3ChiefWholeFileBytes then
  Error("157i0c: search/d972_b345_q3_chief_v1.g SHA/byte drift vs pin");
fi;
D972I0C_Q3ChiefLib := StringFile(D972I0C_Q3ChiefLibPath);;
if D972I0C_Q3ChiefLib = fail then
  Error("157i0c: missing tracked library prefix ", D972I0C_Q3ChiefLibPath);
fi;
if HexSHA256(D972I0C_Q3ChiefLib) <> D972I0C_Q3ChiefLibSha or
    Length(D972I0C_Q3ChiefLib) <> D972I0C_Q3ChiefLibBytes then
  Error("157i0c: ", D972I0C_Q3ChiefLibPath, " SHA/byte drift vs pin");
fi;
if D972I0C_Q3ChiefWhole{[1..Length(D972I0C_Q3ChiefLib)]} <> D972I0C_Q3ChiefLib then
  Error("157i0c: ", D972I0C_Q3ChiefLibPath,
    " is not a byte-identical prefix of search/d972_b345_q3_chief_v1.g");
fi;
Read(D972I0C_Q3ChiefLibPath);;

D972I0C_Q3ChiefPath := "ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json";;
D972I0C_Q3ChiefSha := "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72";;
D972I0C_Q3ChiefBytes := 231570;;
D972I0C_IotaWordsPath := "ci/out/koubou157f_iota_rewrite_v1.json";;
D972I0C_IotaWordsSha := "651291a073a33632301e17965a7212bca9f00c86bbc66ad5e9a61536c92ef48f";;
D972I0C_IotaWordsBytes := 2057;;

D972I0C_RequireSha := function(path, sha, bytes, label)
  local raw;
  raw := StringFile(path);;
  if raw = fail then Error("157i0c: missing pinned ", label, ": ", path); fi;
  if Length(raw) <> bytes then Error("157i0c: byte drift ", label); fi;
  if HexSHA256(raw) <> sha then Error("157i0c: SHA drift ", label); fi;
  return raw;;
end;;

D972I0C_WordFromCoords := function(coords, gens)
  local z, k;
  z := One(gens[1]);;
  for k in [1..Length(coords)] do
    z := z * gens[k]^coords[k];;
  od;
  return z;;
end;;

D972I0C_Run := function()
  local q3raw, q3, pb4, q4model, degree, p4, gensF, F, orders, coll, i, j, con, invcon,
    Pi4, pcgs4, powerWords, markPc, iotaraw, iotaData, iotaWords, pairs,
    q4perms, Q4, markPerm, wPerm, wPc, k, letter, gi, wi, r, relImage,
    diagQperms, GammaQ, sizeGammaQ, sizeQ4, markPcGenerateSize, markPermGenerateSize,
    diagPiElts, DPPi, embed1, embed2, GammaPi, sizePi4, sizeGammaPi,
    verdictQ, verdictPi, verdict, out, x, wellDefinedGap;

  q3raw := D972I0C_RequireSha(D972I0C_Q3ChiefPath, D972I0C_Q3ChiefSha,
    D972I0C_Q3ChiefBytes, "q3_chief_receipt");;
  q3 := JsonStringToGap(q3raw);;
  iotaraw := D972I0C_RequireSha(D972I0C_IotaWordsPath, D972I0C_IotaWordsSha,
    D972I0C_IotaWordsBytes, "iota_rewrite_output");;
  iotaData := JsonStringToGap(iotaraw);;

  # Falsifier repair item 5: require and record the three upstream gates
  # already computed by koubou157f_iota_rewrite_v1.g (the iota a-words are
  # meaningless if these are false; I0-c must not silently proceed).
  if iotaData.all_roundtrip_pass <> true then
    Error("157i0c: upstream all_roundtrip_pass is false");
  fi;
  if iotaData.all_adjacent_checks_pass <> true then
    Error("157i0c: upstream all_adjacent_checks_pass is false");
  fi;
  if iotaData.all_iota_squared_pass <> true then
    Error("157i0c: upstream all_iota_squared_pass is false");
  fi;

  pb4 := q3.groups.PB4;;
  q4model := q3.coarse_models.Q4;;
  degree := q4model.degree;;
  # Reused (not redefined) from the tracked library prefix, for the
  # falsifier-requested item-7 well-definedness cross-check below.
  p4 := D972Q3BuildPureFp(4);;
  pairs := List(iotaData.pairs, p -> [p[1],p[2]]);;
  iotaWords := [];;
  for x in iotaData.results do
    iotaWords[x.component] := List(x.iota_a_word, Int);;
  od;
  if Length(iotaWords) <> 6 then Error("157i0c: iota word count drift"); fi;

  #########################################################################
  ## Q4 factor: plain permutation group, degree q4model.degree (falsifier
  ## repair item 6: no hardcoded 144).
  #########################################################################
  q4perms := List(q4model.marked_permutations, row -> PermList(List(row,Int)));;
  if Length(q4perms) <> 6 then Error("157i0c: Q4 marked permutation count drift"); fi;
  Q4 := Group(q4perms);;
  sizeQ4 := Size(Q4);;
  # Falsifier repair item 3 (Q4-side precondition, matching probe TEST A1):
  # the six marked permutations must generate the WHOLE Q4, not a proper
  # subgroup (this is automatic here since Q4 := Group(q4perms), but the
  # explicit assert makes the generation property a checked fact of this
  # cert rather than an unstated construction detail).
  markPermGenerateSize := Size(Group(q4perms));;
  if markPermGenerateSize <> sizeQ4 then
    Error("157i0c: marked permutations do not generate the whole Q4 (impossible by construction; drift)");
  fi;

  wPerm := function(word)
    local z, letter;
    z := ();;
    for letter in word do
      if letter > 0 then z := z * q4perms[letter];;
      else z := z * q4perms[-letter]^-1;; fi;
    od;
    return z;;
  end;;

  diagQperms := List([1..6], k -> D972Q3JointBlocks([q4perms[k]], degree,
    [wPerm(iotaWords[k])], degree));;
  GammaQ := Group(diagQperms);;
  sizeGammaQ := Size(GammaQ);;
  verdictQ := sizeGammaQ = sizeQ4;;

  #########################################################################
  ## Pi4[3] factor: standard polycyclic presentation via SingleCollector.
  #########################################################################
  if ForAny(pb4.relative_orders, o -> o <> 3) then
    Error("157i0c: PB4 pc relative orders are not all 3");
  fi;
  F := FreeGroup(pb4.generator_count);;
  gensF := GeneratorsOfGroup(F);;
  orders := List([1..pb4.generator_count], i -> 3);;
  coll := SingleCollector(F, orders);;
  for i in [1..pb4.generator_count] do
    SetPower(coll, i, D972I0C_WordFromCoords(
      List(pb4.power_relations[i], Int), gensF));;
  od;
  for con in pb4.conjugate_relations do
    SetConjugate(coll, con.i, con.j, D972I0C_WordFromCoords(
      List(con.coords, Int), gensF));;
  od;
  ## Inverse-conjugate data (pc[i]^(pc[j]^-1)) is not separately settable via
  ## SetConjugate with a negative second index in this GAP version; the
  ## collector derives it from the pc[i]^pc[j] relations already set above.
  ## The receipt's inverse_conjugate_relations are still cross-checked below
  ## (post-construction, via direct group arithmetic) rather than fed in.
  Pi4 := GroupByRwsNC(coll);;
  pcgs4 := Pcgs(Pi4);;
  if Length(pcgs4) <> pb4.generator_count then
    Error("157i0c: reconstructed Pi4 pcgs length drift");
  fi;
  sizePi4 := Size(Pi4);;
  if sizePi4 <> 3^pb4.generator_count then
    Error("157i0c: reconstructed Pi4 order is not 3^generator_count");
  fi;

  ## Cross-check: the receipt's inverse_conjugate_relations (pc[i]^(pc[j]^-1))
  ## were NOT fed into the collector; verify our reconstructed Pi4 reproduces
  ## them anyway (independent confirmation the SingleCollector reconstruction
  ## matches the frozen q3_chief pc collector exactly, not just its power/
  ## conjugate-forward data).
  for invcon in pb4.inverse_conjugate_relations do
    if pcgs4[invcon.i]^(pcgs4[invcon.j]^-1) <>
        PcElementByExponents(pcgs4, List(invcon.coords, Int)) then
      Error("157i0c: reconstructed Pi4 inverse-conjugate mismatch i=",
        invcon.i, " j=", invcon.j);
    fi;
  od;
  for con in pb4.conjugate_relations do
    if pcgs4[con.i]^pcgs4[con.j] <>
        PcElementByExponents(pcgs4, List(con.coords, Int)) then
      Error("157i0c: reconstructed Pi4 forward-conjugate mismatch i=",
        con.i, " j=", con.j);
    fi;
  od;

  markPc := List(pb4.marked_generators, row -> PcElementByExponents(
    pcgs4, List(row.coords, Int)));;

  # Falsifier repair item 3 (Pi4-side precondition, matching probe TEST A1
  # PROBE_A1 marked_generate_Pi4): the six marked pc elements must generate
  # the WHOLE Pi4[3], size 3^generator_count, not a proper subgroup.  This
  # is NOT automatic the way the Q4 case is (Pi4 was built independently
  # via SingleCollector from the full pc presentation, then markPc was
  # taken as a specific 6-element subset of it) -- so this is a genuine
  # check, not a restatement of the construction.
  markPcGenerateSize := Size(Group(markPc));;
  if markPcGenerateSize <> sizePi4 then
    Error("157i0c: the six marked pc elements do not generate the whole Pi4[3]: |<markPc>|=",
      markPcGenerateSize, " |Pi4|=", sizePi4);
  fi;

  wPc := function(word)
    local z, letter;
    z := One(Pi4);;
    for letter in word do
      if letter > 0 then z := z * markPc[letter];;
      else z := z * markPc[-letter]^-1;; fi;
    od;
    return z;;
  end;;

  # Falsifier repair item 7: well-definedness cross-check at the GAP level
  # (independent of the Python koubou157f_iota_v1.py cert which already
  # checked this) -- replay all 11 PB4 defining relations with each a_ij
  # substituted by (its Q4-permutation image, its Pi4-pc image) under
  # iota, demand both project to the identity.  Cheap (tens of ms).
  wellDefinedGap := true;;
  for r in p4.relations do
    relImage := rec(perm := (), pc := One(Pi4));;
    for letter in r do
      if letter > 0 then
        relImage.perm := relImage.perm * wPerm(iotaWords[letter]);;
        relImage.pc := relImage.pc * wPc(iotaWords[letter]);;
      else
        relImage.perm := relImage.perm * wPerm(iotaWords[-letter])^-1;;
        relImage.pc := relImage.pc * wPc(iotaWords[-letter])^-1;;
      fi;
    od;
    if relImage.perm <> () or relImage.pc <> One(Pi4) then
      wellDefinedGap := false;;
    fi;
  od;
  if wellDefinedGap <> true then
    Error("157i0c: GAP-level well-definedness cross-check failed (a PB4 relation does not map to the E4 identity under iota)");
  fi;

  #########################################################################
  ## Pi4 x Pi4 diagonal.
  #########################################################################
  DPPi := DirectProduct(Pi4, Pi4);;
  embed1 := Embedding(DPPi, 1);; embed2 := Embedding(DPPi, 2);;
  diagPiElts := List([1..6], k ->
    Image(embed1, markPc[k]) * Image(embed2, wPc(iotaWords[k])));;
  GammaPi := Group(diagPiElts);;
  sizeGammaPi := Size(GammaPi);;
  verdictPi := sizeGammaPi = sizePi4;;

  verdict := verdictQ and verdictPi;;

  out := rec(
    schema := "koubou157f-iota-i0c/v1",
    lane := "koubou157f-iota-v2",
    input_reused := rec(
      q3_chief_receipt := rec(path := D972I0C_Q3ChiefPath, sha256 := D972I0C_Q3ChiefSha,
        bytes := D972I0C_Q3ChiefBytes),
      iota_rewrite_output := rec(path := D972I0C_IotaWordsPath, sha256 := D972I0C_IotaWordsSha,
        bytes := D972I0C_IotaWordsBytes)),
    method := Concatenation(
      "docs/notes/iota_column_action_v1.md section 3.2 gate I0-c; ",
      "per-factor split (Q4 x Q4, Pi4 x Pi4) per spec sufficiency note. ",
      "FALSIFIER FINDING (2026-08-21, repair applied): the per-factor ",
      "booleans are NOT an independent double confirmation -- the Pi4 ",
      "factor's |Gamma_Pi|=|Pi4| test is satisfied even by a KNOWN-WRONG ",
      "map (naive letterwise a_i -> a_i^-1, which is not a homomorphism ",
      "of the non-abelian PB4 and demonstrably differs from the true ",
      "iota on non-adjacent pairs), so it carries little discriminating ",
      "power on its own. THE DECISIVE JUDGEMENT IS CARRIED BY THE Q4 ",
      "FACTOR ALONE (Gamma_Q = |Q4| genuinely rejects that same wrong ",
      "map in local falsifier probes). Both factors are still required ",
      "for the mathematical AND (E4 = Q4 x Pi4[3] is a direct product, ",
      "so iota descends to E4 iff it descends to BOTH factors -- this ",
      "remains true), but Pi4's contribution should not be read as ",
      "adding independent statistical confidence beyond Q4's. Separately: ",
      "I0-c does NOT test whether the SIX WORDS w_i are themselves the ",
      "correct images of iota (a wrong-but-well-defined substitution ",
      "could still pass I0-c) -- that correctness is the job of the ",
      "three upstream gates (all_roundtrip_pass, all_adjacent_checks_pass, ",
      "all_iota_squared_pass, required and Error-checked above) plus the ",
      "X1 (d1=0) canary in koubou157f_iota_v2.py, not of I0-c itself."),
    upstream_gates_required := rec(
      all_roundtrip_pass := iotaData.all_roundtrip_pass,
      all_adjacent_checks_pass := iotaData.all_adjacent_checks_pass,
      all_iota_squared_pass := iotaData.all_iota_squared_pass,
      note := "all three required true above (Error otherwise); recorded here for audit, not re-decided"),
    generation_preconditions := rec(
      marked_permutations_generate_Q4 := markPermGenerateSize = sizeQ4,
      marked_pc_elements_generate_Pi4 := markPcGenerateSize = sizePi4),
    gap_level_well_definedness_cross_check := rec(
      relation_count := Length(p4.relations),
      all_11_relations_map_to_identity := wellDefinedGap,
      note := "independent GAP-level replay of the same well-definedness fact koubou157f_iota_v1.py already checked in Python; required true above (Error otherwise)"),
    pi4_reconstruction_cross_check := "all forward and inverse conjugate_relations from the receipt independently re-verified against the SingleCollector-built Pi4 (pass or Error, not merely trusted)",
    q4_factor := rec(size_Q4 := String(sizeQ4), size_Gamma_Q := String(sizeGammaQ),
      pass := verdictQ,
      decisive := true),
    pi4_factor := rec(size_Pi4 := String(sizePi4), size_Gamma_Pi := String(sizeGammaPi),
      pass := verdictPi,
      decisive := false,
      non_discriminating_caveat := "passes even for the known-wrong naive a_i->a_i^-1 map; see method field"),
    verdict_iota_descends_to_E4 := verdict,
    frz_i0c := rec(
      predicate := "|Gamma| = |E4| (per-factor: |Gamma_Q|=|Q4| and |Gamma_Pi|=|Pi4[3]|)",
      pass_meaning := "iota descends to E4; wall7 (2x, multiplicative) fires; FRZ-I1' items 1-3,5 are canaries only",
      fail_meaning := "iota does NOT descend to E4; wall7 dies; FC-21-B4 closes (first-class negative result)",
      result := verdict));;

  D972Q3CheckedWrite("ci/out/koubou157f_iota_i0c_v1.json", out);;
  Print("KOUBOU157F_IOTA_I0C_V1 size_Q4=", sizeQ4, " size_GammaQ=", sizeGammaQ,
    " verdictQ=", verdictQ, " size_Pi4=", sizePi4, " size_GammaPi=", sizeGammaPi,
    " verdictPi=", verdictPi, " OVERALL_VERDICT=", verdict, "\n");;
  return out;;
end;;

D972I0C_Run();;
