q := 691;;
F := GF(q);;
omega := fail;;
for cand in Elements(F) do
  if cand<>Zero(F) and cand^3=One(F) and cand<>One(F) then omega:=cand; break; fi;
od;
Dmat := [[One(F),Zero(F)],[Zero(F),-One(F)]];;
Bmat := [[omega,Zero(F)],[Zero(F),omega^-1]];;
MyRandomInvertibleMat := function(F)
  local M, det;
  repeat
    M := RandomMat(2, 2, F);;
    det := DeterminantMat(M);;
  until det <> Zero(F);
  return M;;
end;;
Reset(GlobalMersenneTwister, 20260812);;
g := MyRandomInvertibleMat(F);;
h := MyRandomInvertibleMat(F);;
a := g*Dmat*g^-1;;
b := h*Bmat*h^-1;;

# Build P^1 rep to get Himg fast (692 pts)
BuildProjectiveLine := function(F)
  local pts, t;
  pts := [];;
  for t in Elements(F) do Add(pts, [t, One(F)]);; od;
  Add(pts, [One(F), Zero(F)]);;
  return pts;;
end;;
NormalizePoint := function(v, F)
  if v[2] <> Zero(F) then return [v[1]/v[2], One(F)];;
  else return [One(F), Zero(F)];; fi;;
end;;
points := BuildProjectiveLine(F);;
nPts := Length(points);;
ptIndex := NewDictionary(points[1], true);;
for i in [1..nPts] do AddDictionary(ptIndex, points[i], i);; od;
MatToPerm := function(M, F)
  local images, i, v, w, wn, idx;
  images := [];;
  for i in [1..nPts] do
    v := points[i];;
    w := [M[1][1]*v[1] + M[1][2]*v[2], M[2][1]*v[1] + M[2][2]*v[2]];;
    wn := NormalizePoint(w, F);;
    idx := LookupDictionary(ptIndex, wn);;
    images[i] := idx;;
  od;
  return PermList(images);;
end;;
permA := MatToPerm(a, F);;
permB := MatToPerm(b, F);;
Himg := Group(permA, permB);;
Print("|Himg (P^1)| = ", Size(Himg), "\n");

# Now: does -I act trivially in a SLIGHTLY bigger but still cheap representation?
# Try: action on the set of ORDERED PAIRS (P,Q) of DISTINCT points of P^1 (692*691 pts) is too big.
# Cheaper alternative: action on P^1 x {sign} is contrived. Instead: directly test membership of negI
# in <a,b> using RepresentativeAction / just try: is there SOME orbit-based cheap test?
#
# Simplest robust approach: build BOTH the P^1 action (kills -I, gives Himg fast) AND a
# SEPARATE 2-point-set action that distinguishes sign: act on pairs (line L, orientation) --
# equivalently, act on the punctured plane MODULO a LARGER subgroup than scalars: e.g. mod
# squares of scalars (order 690/gcd... ) -- too fiddly for remaining time.
#
# FASTEST practical approach: use the natural action on ALL 477480 nonzero vectors DIRECTLY,
# but only to test membership of negI (not full Size()) via ORBIT computation: check if -I times
# some point differs from all group-orbit-generated images... actually simplest: build the perm
# rep on nonzero vectors ONLY for negI, permA, permB and test if negI's permutation image equals
# a PRODUCT achievable by permA,permB by checking if negI's permutation is IN Group(permA2,permB2)
# built on the bigger set. Test timing of just building this and running Size():
t0 := Runtime();;
vecs := Filtered(F^2, v -> v <> Zero(F^2));;
Print("nonzero vector count = ", Length(vecs), "\n");
t1 := Runtime();;
Print("vecs enumerated: ", t1-t0, "ms\n");
QUIT;
