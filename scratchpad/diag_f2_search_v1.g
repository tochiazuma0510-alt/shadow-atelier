## scratchpad/diag_f2_search_v1.g -- find which raw GAP word has coord (1,1) in the (v1,v2) basis,
## to fix the self-test's f2 (currently x^-2*y^2, coord comes out (0,3) not the required (1,1)).
## Diagnostic only -- reuses already-fast (post-fix) window construction, no raw fp-B3 equality.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

Read("search/iso_census83_deep15_data.g");;
Rec154161 := First(DEEP15, r -> r.id = [1152, 154161]);;

genElts := List(Rec154161.words, w -> EvalString(w));;
N := Subgroup(B3, genElts);;
hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
Gimg := Image(hm);;
isoQ := IsomorphismPermGroup(Gimg);;
s1 := Image(isoQ, Image(hm, ga));;
s2 := Image(isoQ, Image(hm, gb));;

xx := s1^2;;  yy := s2^2;;
PN := Group(xx, yy);;
P := DerivedSubgroup(PN);;
D := DerivedSubgroup(P);;
q := NaturalHomomorphismByNormalSubgroup(P, D);;
Pab := Image(q);;
Print("Pab invariants: ", AbelianInvariants(Pab), "\n");

s := xx^-1 * yy;;
v1 := Image(q, s);;
v2 := Image(q, s^(xx^-1));;
Print("v1 order=", Order(v1), " v2 order=", Order(v2), "\n");

coord := function(w)
  local target, aa, bb;
  target := Image(q, w);;
  for aa in [0..3] do
    for bb in [0..3] do
      if v1^aa * v2^bb = target then return [aa, bb]; fi;
    od;
  od;
  return fail;
end;;

Print("coord(v1 itself, sanity)=", coord(s), "\n");
Print("coord(x^-1*y) [=s, should be (1,0)]=", coord(xx^-1*yy), "\n");

candidates := [
  ["x^-2*y^2", xx^-2*yy^2],
  ["y^2*x^-2", yy^2*xx^-2],
  ["x^-1*y*x^-1*y", xx^-1*yy*xx^-1*yy],
  ["x*y^-1", xx*yy^-1],
  ["y^-1*x", yy^-1*xx],
  ["y^-2*x^2", yy^-2*xx^2],
  ["x^2*y^-2", xx^2*yy^-2],
  ["x^-1*y^-1", xx^-1*yy^-1],
  ["y*x^-1", yy*xx^-1],
  ["(y*x^-1)^2", (yy*xx^-1)^2],
  ["y*x^-2*y", yy*xx^-2*yy],
  ["x^-1*y^2*x^-1", xx^-1*yy^2*xx^-1],
];;

for c in candidates do
  if c[2] in P then
    Print("coord(", c[1], ") = ", coord(c[2]), "\n");
  else
    Print("coord(", c[1], ") = NOT IN P\n");
  fi;
od;

## TT operator from the theory: TT(g) = dlt*g*dlt^-1, dlt=s1*s2. Test on s (=w_1).
dlt := s1*s2;;
TTop := function(g) return dlt*g*dlt^-1; end;;
tts := TTop(s);;
if tts in P then
  Print("coord(TT(s)) = ", coord(tts), "\n");
else
  Print("coord(TT(s)) = NOT IN P\n");
fi;

## also try Delta = s1*s2*s1 twist: TH(g) = Delta*g*Delta^-1
Dlt := s1*s2*s1;;
THop := function(g) return Dlt*g*Dlt^-1; end;;
ths := THop(s);;
if ths in P then
  Print("coord(TH(s)) = ", coord(ths), "\n");
else
  Print("coord(TH(s)) = NOT IN P\n");
fi;

## direct search: enumerate ALL elements of P and report the (unique?) one(s) with coord (1,1),
## to see what such an element even "looks like" isn't needed -- just confirm existence/uniqueness
elemsWithCoord11 := Filtered(Elements(P), w -> coord(w) = [1,1]);;
Print("count of P-elements with coord (1,1): ", Length(elemsWithCoord11), "\n");

Print("DONE\n");
QUIT;
