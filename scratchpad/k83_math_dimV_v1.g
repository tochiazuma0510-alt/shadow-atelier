## Independent linear-algebra validation of dim V for the koubou83 R-b recipe.
## V = H_1(N;F2) = (Ker D / im(cbar^-1 - 1)) (+) F2[t],  Ker D = M^ab (x) F2 via Fox.
## D : F2[G]^2 -> F2[G], (u,v) -> u(xbar-1) + v(ybar-1),  G = PN (order 192).
## Prediction: dim Ker D = 193 ; dim V = |G|/kappa + 2.

Read("search/iso_census83_deep15_data.g");

BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
a := B3.1;; b := B3.2;;

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

one := One(GF(2));; zero := Zero(GF(2));;

for r1 in reps do
  Print("\n======== window ", r1.id, "\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, a));;  s2 := Image(iso, Image(hm, b));;
  x := s1^2;; y := s2^2;; c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Els := Elements(PN);;  n := Length(Els);;
  pos := function(g) return Position(Els, g); end;;
  kappa := Order(c);;
  ## Dmat : 2n x n over GF(2), rows indexed by (comp,h)
  Dmat := NullMat(2*n, n, GF(2));;
  for i in [1..n] do
    Dmat[i][pos(Els[i]*x)] := Dmat[i][pos(Els[i]*x)] + one;
    Dmat[i][i]           := Dmat[i][i] + one;
    Dmat[n+i][pos(Els[i]*y)] := Dmat[n+i][pos(Els[i]*y)] + one;
    Dmat[n+i][n+i-n]       := Dmat[n+i][i] + one;   ## placeholder, fixed below
  od;;
  ## rebuild cleanly (avoid index confusion)
  Dmat := NullMat(2*n, n, GF(2));;
  for i in [1..n] do
    Dmat[i][pos(Els[i]*x)] := Dmat[i][pos(Els[i]*x)] + one;
    Dmat[i][i]           := Dmat[i][i] + one;
    Dmat[n+i][pos(Els[i]*y)] := Dmat[n+i][pos(Els[i]*y)] + one;
    Dmat[n+i][i]           := Dmat[n+i][i] + one;
  od;;
  Print("rank D = ", RankMat(Dmat), " (expect |G|-1 = ", n-1, ")\n");
  KD := NullspaceMat(Dmat);;
  Print("dim Ker D = ", Length(KD), " (expect 193)\n");
  ## left multiplication by cbar^-1 on F2[G]^2
  cinv := c^-1;;
  Pmat := NullMat(2*n, 2*n, GF(2));;
  for i in [1..n] do
    Pmat[i][pos(cinv*Els[i])] := one;
    Pmat[n+i][n+pos(cinv*Els[i])] := one;
  od;;
  img := List(KD, v -> v*Pmat - v);;
  rk := RankMat(img);;
  Print("kappa = ", kappa, "   rank((phi-1)|KerD) = ", rk,
        "   dim coinv = ", Length(KD) - rk, "\n");
  Print("dim V = ", Length(KD) - rk + 1, "   (formula |G|/kappa + 2 = ", n/kappa + 2, ")\n");
  ## also: is Ker D closed under phi?
  Print("KerD phi-stable = ", ForAll(KD, v -> IsZero((v*Pmat)*Dmat)), "\n");
od;;

Print("\nK83_DIMV_DONE\n");
