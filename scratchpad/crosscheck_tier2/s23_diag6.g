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

t0 := Runtime();;
gens := [a, b, b^2];;  # a=a^-1(order2), b, b^2=b^-1(order3)
Reset(GlobalMersenneTwister, 12345);;
found := false;;  wordFound := fail;;
NTRIALS := 200000;;
for trial in [1..NTRIALS] do
  cur := IdentityMat(2, F);;
  wlen := Random([1..60]);;
  wc := [];;
  for step in [1..wlen] do
    gi := Random([1..3]);;
    cur := cur * gens[gi];;
    Add(wc, gi);;
  od;
  if cur = negI then found := true; wordFound := wc; break; fi;
od;
t1 := Runtime();;
Print("random search: found=", found, " trials_run=", trial,
      " elapsed=", t1-t0, "ms\n");
if found then Print("word=", wordFound, "\n"); fi;
QUIT;
