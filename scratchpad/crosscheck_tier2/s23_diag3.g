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

Reset(GlobalMersenneTwister, 20260812);;
g := MyRandomInvertibleMat(F);;
h := MyRandomInvertibleMat(F);;
a := g*Dmat*g^-1;;
b := h*Bmat*h^-1;;
permA := MatToPerm(a, F);;
permB := MatToPerm(b, F);;
Himg := Group(permA, permB);;
Print("|Himg| = ", Size(Himg), "\n");

negI := -IdentityMat(2,F);;

# bounded random word search for -I (cheap: matrix mults only)
t0 := Runtime();;
found := false;;
gens := [a, a^-1, b, b^-1];;
cur := IdentityMat(2, F);;
maxLen := 200;;
wordFound := fail;;
Reset(GlobalMersenneTwister, 999);;
for trial2 in [1..500] do
  cur := IdentityMat(2, F);;
  wlen := Random([5..40]);;
  wordChoice := [];;
  for step in [1..wlen] do
    gi := Random([1..4]);;
    cur := cur * gens[gi];;
    Add(wordChoice, gi);;
  od;
  if cur = negI then
    found := true;;
    wordFound := wordChoice;;
    break;;
  fi;
od;
t1 := Runtime();;
Print("random word search for -I: found=", found, " elapsed=", t1-t0, "ms (500 trials, len 5-40)\n");
if found then Print("word (gen indices, 1=a,2=a^-1,3=b,4=b^-1) = ", wordFound, "\n"); fi;
QUIT;
