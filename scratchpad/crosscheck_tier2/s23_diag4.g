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

t0 := Runtime();;
Fr := FreeGroup("x","y");;
epi := GroupHomomorphismByImagesNC(Fr, Himg, GeneratorsOfGroup(Fr), [permA,permB]);;
t1 := Runtime();;
Print("epi (NC) built: ", t1-t0, "ms\n");

ker := Kernel(epi);;
t2 := Runtime();;
Print("Kernel computed: ", t2-t1, "ms\n");
kerGens := GeneratorsOfGroup(ker);;
Print("num kernel generators = ", Length(kerGens), "\n");

# evaluate first few kernel generator WORDS using matrices a,b
EvalFreeWordAsMatrix := function(w, a, b, F)
  local letters, syl, i, gen, expo, cur, k;
  cur := IdentityMat(2, F);;
  letters := ExtRepOfObj(w);;   # [gen1,exp1,gen2,exp2,...]
  for i in [1,3..Length(letters)-1] do
    gen := letters[i];;  expo := letters[i+1];;
    if gen = 1 then cur := cur * a^expo;;
    else cur := cur * b^expo;; fi;
  od;
  return cur;;
end;;

negI := -IdentityMat(2,F);;
foundNegI := false;;
t3 := Runtime();;
for i in [1..Minimum(Length(kerGens), 20)] do
  w := kerGens[i];;
  M := EvalFreeWordAsMatrix(w, a, b, F);;
  Print("kernel gen ", i, ": word length=", Length(ExtRepOfObj(w))/2, " matrix = I? ",
        M=IdentityMat(2,F), " = -I? ", M=negI, "\n");
  if M = negI then foundNegI := true;; fi;
od;
t4 := Runtime();;
Print("evaluation loop elapsed = ", t4-t3, "ms\n");
Print("foundNegI (kernel=2) = ", foundNegI, "\n");
QUIT;
