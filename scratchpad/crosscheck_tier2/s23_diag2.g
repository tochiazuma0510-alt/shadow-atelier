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

t0 := Runtime();;
Reset(GlobalMersenneTwister, 20260812);;
g := MyRandomInvertibleMat(F);;
h := MyRandomInvertibleMat(F);;
a := g*Dmat*g^-1;;
b := h*Bmat*h^-1;;
t1 := Runtime();;
Print("a,b built: ", t1-t0, "ms\n");

permA := MatToPerm(a, F);;
permB := MatToPerm(b, F);;
t2 := Runtime();;
Print("perms built: ", t2-t1, "ms\n");

Himg := Group(permA, permB);;
t3 := Runtime();;
Print("Himg Group() constructed: ", t3-t2, "ms\n");

sz := Size(Himg);;
t4 := Runtime();;
Print("Size(Himg) = ", sz, "  elapsed=", t4-t3, "ms\n");
QUIT;
