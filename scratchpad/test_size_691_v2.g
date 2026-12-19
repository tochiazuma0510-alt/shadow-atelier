Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

p := 691;;
Fp := GF(p);;
GLp := GL(2, p);;

g691 := PrimitiveRootMod(691);;
omega := PowerModInt(g691, 690/3, 691) * One(Fp);;
omega2 := omega^2;;

diag1neg1 := DiagonalMat([One(Fp), -One(Fp)]);;
diagOmegaOmega2 := DiagonalMat([omega, omega2]);;

RandomConjugate := function(M)
  local g;
  g := PseudoRandom(GLp);
  return g * M * g^-1;
end;;

Reset(GlobalMersenneTwister, 42);;

a := RandomConjugate(diag1neg1);;
b := RandomConjugate(diagOmegaOmega2);;

## canonical projective point: normalize so first nonzero coord = 1
Canon := function(v)
  if v[1] <> Zero(Fp) then
    return v / v[1];
  else
    return v / v[2];
  fi;
end;;

t0 := GAPLIB_WallElapsedMs();;
projPts := [];;
for x in Fp do
  Add(projPts, Canon([x, One(Fp)]));
od;
Add(projPts, Canon([One(Fp), Zero(Fp)]));
projPts := Set(projPts);;
t1 := GAPLIB_WallElapsedMs();;
Print("num projective points: ", Length(projPts), " (expect 692) computed in ", t1-t0, "ms\n");

## action on projective points: v -> Canon(v*M) (row vector convention) or M*v (column) --
## use column-vector convention v |-> Canon(M*v)
ActOnProjPt := function(v, M)
  return Canon(M * v);
end;;

posOf := function(v) return Position(projPts, v); end;;
imgA := List(projPts, v -> posOf(ActOnProjPt(v, a)));;
imgB := List(projPts, v -> posOf(ActOnProjPt(v, b)));;
t2 := GAPLIB_WallElapsedMs();;
Print("images computed in ", t2-t1, "ms\n");

permA := PermList(imgA);;
permB := PermList(imgB);;
Print("perms built: ", permA <> fail, " ", permB <> fail, "\n");

t3 := GAPLIB_WallElapsedMs();;
Gperm := Group(permA, permB);;
sizePerm := Size(Gperm);;
t4 := GAPLIB_WallElapsedMs();;
Print("Size via permutation action on P^1(691): ", sizePerm, " computed in ", t4-t3, "ms\n");
QUIT;
