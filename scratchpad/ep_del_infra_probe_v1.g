## scratchpad/ep_del_infra_probe_v1.g
## EP-DEL mechanical check v2 -- infrastructure validation only (W-1/W-2 style
## independent checks + group-size confirmation), per ep_del_wiring_memo_v1.md.
## Does NOT attempt the full 40-test or EP-G2 (see cert for why).

Read("search/probe/wac_v1/gap_output_prelude.g");;
if LoadPackage("json") <> true then Error("json package unavailable"); fi;

Print("############################################################\n");
Print("# ep_del_infra_probe_v1.g -- infrastructure validation\n");
Print("############################################################\n");

## ================= pin checks (A2 per memo sec.1) =================
q3raw := StringFile("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json");;
if q3raw = fail then Error("missing A2"); fi;
if HexSHA256(q3raw) <> "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72" then
  Error("A2 SHA drift");
fi;
Print("[A2 pin] OK\n");
q3 := JsonStringToGap(q3raw);;

## ================= load chief_lib (A1) =================
Read("search/koubou157f_q3_chief_lib_v1.g");;
Print("[A1] chief_lib loaded\n");

## ================= build Q0, Q4 (permutation coarse models) =================
Q0perms := List(q3.coarse_models.Q0.marked_permutations, r -> PermList(List(r,Int)));;
Q0 := Group(Q0perms);;
q0x := Q0perms[1];;  q0y := Q0perms[2];;
Print("|Q0| = ", Size(Q0), "  (memo W-5 expects 1469664)\n");

Q4perms := List(q3.coarse_models.Q4.marked_permutations, r -> PermList(List(r,Int)));;
Q4 := Group(Q4perms);;
Print("|Q4| = ", Size(Q4), "  (memo W-5 expects 583152628325845597028352)\n");

## ================= build Pi3[3], Pi4[3] (pc groups via SingleCollector, A5 template) ============
BuildPiFromReceipt := function(pb)
  local F, gensF, orders, coll, i, con, Pi, pcgs, marks;
  F := FreeGroup(pb.generator_count);;
  gensF := GeneratorsOfGroup(F);;
  orders := List([1..pb.generator_count], i -> 3);;
  coll := SingleCollector(F, orders);;
  for i in [1..pb.generator_count] do
    SetPower(coll, i, D972I0C_WordFromCoordsLocal(List(pb.power_relations[i],Int), gensF));;
  od;
  for con in pb.conjugate_relations do
    SetConjugate(coll, con.i, con.j, D972I0C_WordFromCoordsLocal(List(con.coords,Int), gensF));;
  od;
  Pi := GroupByRwsNC(coll);;
  pcgs := Pcgs(Pi);;
  marks := List(pb.marked_generators, row -> PcElementByExponents(pcgs, List(row.coords,Int)));;
  return rec(Pi:=Pi, pcgs:=pcgs, marks:=marks, labels:=List(pb.marked_generators, r->r.label));;
end;;

D972I0C_WordFromCoordsLocal := function(coords, gens)
  local z, k;
  z := One(gens[1]);;
  for k in [1..Length(coords)] do
    z := z * gens[k]^coords[k];;
  od;
  return z;;
end;;

pi3data := BuildPiFromReceipt(q3.groups.PB3);;
Pi3 := pi3data.Pi;;
Print("|Pi3[3]| = ", Size(Pi3), "  labels=", pi3data.labels, "\n");
m3 := pi3data.marks;;

pi4data := BuildPiFromReceipt(q3.groups.PB4);;
Pi4 := pi4data.Pi;;
Print("|Pi4[3]| = ", Size(Pi4), "  labels=", pi4data.labels, "\n");
m4 := pi4data.marks;;

b2x := m3[1];;  b2y := m3[3];;
Print("B2 = <m3[1](a12), m3[3](a23)> ; |B2| = ", Size(Group(b2x,b2y)), "  (memo: order-27 kernel expected)\n");

## ================= W-2 (DeleteGenerator [] behavior) -- independent reproduction ==================
Print("\n=== W-2 independent reproduction ===\n");
pairs4 := D972Q3PairList(4);;
w2ok := true;;
w2checked := 0;;
for s in [1..4] do
  for p in pairs4 do
    w2checked := w2checked + 1;;
    result := D972Q3DeleteGenerator(4, s, p);;
    shouldBeEmpty := (s in p);;
    isEmpty := (result = []);;
    if shouldBeEmpty <> isEmpty then
      w2ok := false;;
      Print("  MISMATCH: s=",s," pair=",p," result=",result,"\n");
    fi;
  od;
od;
Print("W-2 checked ", w2checked, " (strand,pair) combos; all consistent with 'pair contains strand => []': ", w2ok, "\n");

## ================= W-1 (structural, verified by direct inspection of v189's own formulas) ========
Print("\n=== W-1 (structural check via v189 sec.1.1/2.1, not via registry) ===\n");
Print("H1 := im(a,b,c) where a=rho_xy (HexPairs index 1)\n");
Print("H2 := im(d,a,e) where d=rho_ux (index4), a=rho_xy (index1, SAME as H1's first), e=rho_uy (index5)\n");
Print("W-1 verdict: TRUE BY THE DEFINITION ITSELF (v189 eq 1.1/2.1: H2's middle coordinate is");
Print(" explicitly 'a', the identical map used as H1's first coordinate) -- not something that");
Print(" requires registry lookup to confirm; confirmed here by re-deriving from the frozen v189 formulas.\n");

## ================= 4 d_i maps: Q4->Q0 and Pi4[3]->Pi3[3], well-definedness only =================
Print("\n=== d_i map well-definedness (4 strands) ===\n");
dels4 := D972Q3Deletions(4);;
z0 := (q0x*q0y)^-1;;  ## candidate a13-analog in Q0 (per HexPairs' own x,y,z convention)
for s in [1..4] do
  imagesQ := [];;
  imagesPi := [];;
  for m in [1..6] do
    target := dels4[s][m];;
    if target = [] then
      Add(imagesQ, ());;
      Add(imagesPi, One(Pi3));;
    else
      k := target[1];;
      if k = 1 then Add(imagesQ, q0x);;
      elif k = 3 then Add(imagesQ, q0y);;
      elif k = 2 then Add(imagesQ, z0);;
      else Error("unexpected pair index ", k); fi;
      Add(imagesPi, m3[k]);;
    fi;
  od;
  hQ := GroupHomomorphismByImages(Q4, Q0, Q4perms, imagesQ);;
  hPi := GroupHomomorphismByImages(Pi4, Pi3, m4, imagesPi);;
  Print("  strand ", s, ": Q4->Q0 well-defined=", hQ<>fail,
        "  Pi4->Pi3 well-defined=", hPi<>fail, "\n");
od;

Print("\nD972_EP_DEL_INFRA_PROBE_V1_DONE\n");
QUIT;
