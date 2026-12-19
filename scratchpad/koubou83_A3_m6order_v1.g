## scratchpad/koubou83_A3_m6order_v1.g -- A-3 (mathematician instruction 2026-08-22, closure §5.2):
## (3.53) order of the m=6 layer (6 elements x 2 windows), using the CONFIRMED-CORRECT composition
## (order P: fnew := f1 * Image(psi1,f2), per COMP-1's 7/7-canary arbitration).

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

M6_154161 := [ [1,2,-1,-2], [-1,-2,1,2], [1,2,-1,2,1], [1,1,1,1,1,1], [1,1,1,2,1,1], [1,1,1,2,2,1] ];;
M6_154163 := [ [1,1,1], [2,1,1], [2,2,1], [1,2,-1,-2], [-1,-2,1,2], [1,2,1,-2,-1,-2] ];;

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

  if r1.id[2] = 154161 then m6list := M6_154161;; else m6list := M6_154163;; fi;

  evXY := function(w, xelt, yelt)
    local acc, l;
    acc := xelt^0;;
    for l in w do
      if l=1 then acc := acc*xelt; elif l=-1 then acc := acc*xelt^-1;
      elif l=2 then acc := acc*yelt; elif l=-2 then acc := acc*yelt^-1;
      else Error("bad xy letter ", l); fi;
    od;
    return acc;;
  end;;

  Nord := Lcm(Order(x), Order(y), Order(c));;

  Compose := function(sh1, sh2)
    local m1, f1, m2, f2, u1, psi1, fnew, mnew;
    m1 := sh1[1];;  f1 := sh1[2];;  m2 := sh2[1];;  f2 := sh2[2];;
    u1 := 2*m1+1;;
    psi1 := GroupHomomorphismByImages(PN, PN, [x,y], [x^u1, f1^-1*y^u1*f1]);;
    fnew := f1 * Image(psi1, f2);;   ## CONFIRMED order P (paper order, 7/7 canaries)
    mnew := (2*m1*m2 + m1 + m2) mod Nord;;
    return [mnew, fnew];;
  end;;

  idElt := [0, Identity(PN)];;

  Print("m=6 layer (3.53) orders:\n");
  ordsM6 := [];;
  for i in [1..Length(m6list)] do
    fval := evXY(m6list[i], x, y);;
    sh := [6, fval];;
    acc := sh;;  cnt := 1;;
    while acc <> idElt do
      acc := Compose(acc, sh);;  cnt := cnt+1;;
      if cnt > 300 then break; fi;
    od;
    Add(ordsM6, cnt);;
    Print("  m6-elt", i, ": order=", cnt, "\n");
  od;
  Print("m6 layer order multiset: ", ordsM6, "\n");
od;;

Print("\nA3_M6ORDER_DONE\n");
