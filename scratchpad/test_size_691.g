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

t0 := GAPLIB_WallElapsedMs();;
H := Subgroup(GLp, [a,b]);;
t1 := GAPLIB_WallElapsedMs();;
Print("Subgroup() construction: ", t1-t0, "ms\n");

S := Size(H);;
t2 := GAPLIB_WallElapsedMs();;
Print("Size(H) = ", S, "  computed in ", t2-t1, "ms\n");
QUIT;
