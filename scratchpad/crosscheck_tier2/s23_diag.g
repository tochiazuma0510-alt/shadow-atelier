q := 691;;
F := GF(q);;
Print("F built\n");

omega := fail;;
for cand in Elements(F) do
  if cand<>Zero(F) and cand^3=One(F) and cand<>One(F) then omega:=cand; break; fi;
od;
Print("omega found: ", omega, "\n");

Dmat := [[One(F),Zero(F)],[Zero(F),-One(F)]];;
Bmat := [[omega,Zero(F)],[Zero(F),omega^-1]];;
Print("D,B matrices built\n");

MyRandomInvertibleMat := function(F)
  local M, det;
  repeat
    M := RandomMat(2, 2, F);;
    det := DeterminantMat(M);;
  until det <> Zero(F);
  return M;;
end;;

t0 := Runtime();;
g := MyRandomInvertibleMat(F);;
t1 := Runtime();;
Print("g built, elapsed=", t1-t0, "ms  g=", g, "\n");

h := MyRandomInvertibleMat(F);;
t2 := Runtime();;
Print("h built, elapsed=", t2-t1, "ms\n");

a := g*Dmat*g^-1;;
b := h*Bmat*h^-1;;
t3 := Runtime();;
Print("a,b built, elapsed=", t3-t2, "ms\n");
Print("a=", a, "\n");
Print("b=", b, "\n");

Ggrp := Group(a,b);;
t4 := Runtime();;
Print("Group() constructed, elapsed=", t4-t3, "ms\n");
Print("IsMatrixGroup=", IsMatrixGroup(Ggrp), "\n");

Print("Starting Size()...\n");
S := Size(Ggrp);;
t5 := Runtime();;
Print("Size = ", S, "  elapsed=", t5-t4, "ms\n");
QUIT;
