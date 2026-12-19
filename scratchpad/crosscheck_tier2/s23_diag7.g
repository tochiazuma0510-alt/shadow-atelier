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
negI := -IdentityMat(2,F);;

IsSquareF := function(x, F)
  # x nonzero in F=GF(691); Euler criterion: x^((q-1)/2) = 1 if square, else -1(=q-1 rep)
  return x^345 = One(F);;
end;;

# class(v) = (t, squarebit) as described
ClassOf := function(v, F)
  if v[2] <> Zero(F) then
    return [v[1]/v[2], IsSquareF(v[2], F)];;
  else
    return [infinity, IsSquareF(v[1], F)];;
  fi;;
end;;

# build 1384-point set: for t in F(691 vals) x {true,false}, plus (infinity,true/false)
pts2 := [];;
for t in Elements(F) do
  Add(pts2, [t, true]);;
  Add(pts2, [t, false]);;
od;
Add(pts2, [infinity, true]);;
Add(pts2, [infinity, false]);;
n2 := Length(pts2);;
Print("|action set| = ", n2, " (expect 1384)\n");
ptIndex2 := NewDictionary(pts2[1], true);;
for i in [1..n2] do AddDictionary(ptIndex2, pts2[i], i);; od;

# need canonical vector REPRESENTATIVE per class to compute action of M on class:
# pick rep: for (t,s): if t<>infinity, rep = (t,1) if s=IsSquareF(1)=true rep works when s matches;
# actually simplest: represent class by a CHOSEN vector, e.g. for (t,true): find v=(t,1) has
# squarebit IsSquareF(1,F); if that's not "true" we need to scale by a NONSQUARE to flip bit.
oneIsSquare := IsSquareF(One(F), F);;   # true always (1 is a square)
nonSq := fail;;
for cand in Elements(F) do
  if cand <> Zero(F) and not IsSquareF(cand, F) then nonSq := cand; break; fi;
od;
Print("a chosen nonsquare = ", nonSq, "\n");

RepOfClass := function(cls, F)
  local t, s, v;
  t := cls[1];;  s := cls[2];;
  if t = infinity then v := [One(F), Zero(F)];;
  else v := [t, One(F)];; fi;;
  # v currently has squarebit = oneIsSquare (true); if we want s=false, scale by nonSq
  if s <> oneIsSquare then v := nonSq * v;; fi;;
  return v;;
end;;

MatToPerm2 := function(M, F)
  local images, i, cls, v, w, wcls, idx;
  images := [];;
  for i in [1..n2] do
    cls := pts2[i];;
    v := RepOfClass(cls, F);;
    w := [M[1][1]*v[1] + M[1][2]*v[2], M[2][1]*v[1] + M[2][2]*v[2]];;
    wcls := ClassOf(w, F);;
    idx := LookupDictionary(ptIndex2, wcls);;
    if idx = fail then Error("class not found -- bug, w=", w, " wcls=", wcls); fi;
    images[i] := idx;;
  od;
  return PermList(images);;
end;;

t0 := Runtime();;
permNegI := MatToPerm2(negI, F);;
Print("permNegI = identity? ", permNegI = (), "  order=", Order(permNegI), "\n");
t1 := Runtime();;
Print("permNegI built: ", t1-t0, "ms\n");

permA2 := MatToPerm2(a, F);;
permB2 := MatToPerm2(b, F);;
t2 := Runtime();;
Print("permA2,permB2 built: ", t2-t1, "ms\n");

Himg2 := Group(permA2, permB2);;
sz2 := Size(Himg2);;
t3 := Runtime();;
Print("Size(Himg2) = ", sz2, "  (期待 659877360 か 329938680)  elapsed=", t3-t2, "ms\n");
QUIT;
