# koubou158_completeness_d1_v1.g
# Task 3 (D1): the one-directional check. Key insight tested here: the a_ij
# -> sigma-word formula images automatically lie in P = ker(B4->S4) (they
# are products of conjugates of squares), so IsomorphismFpGroup(P)'s coset-
# table-based rewriting (NOT general B4 word-problem solving, NOT kbmag)
# can compute their image directly in Pfp's generators. This gives theta'
# (a_ij -> word in Pfp gens) mechanically. Then Phat's 11 relators, pushed
# through theta', must reduce to Pfp's identity for D1 to hold.
Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
Fs1 := F.1;; Fs2 := F.2;; Fs3 := F.3;;
B := F / [ Fs1*Fs2*Fs1*(Fs2*Fs1*Fs2)^-1, Fs2*Fs3*Fs2*(Fs3*Fs2*Fs3)^-1, Fs1*Fs3*(Fs3*Fs1)^-1 ];;
Bg := GeneratorsOfGroup(B);;
s1 := Bg[1];; s2 := Bg[2];; s3 := Bg[3];;

hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
Print("Pfp gens=", Length(GeneratorsOfGroup(Pfp)), " rels=", Length(RelatorsOfFpGroup(Pfp)), "\n");

# a_ij -> sigma-word formula (design doc sec 7.3): a_ij -> sigma_{j-1}...
# sigma_{i+1} sigma_i^2 sigma_{i+1}^-1 ... sigma_{j-1}^-1  (all as elements
# of B, using B's own generators s1,s2,s3).
sw := [s1,s2,s3];;
aWord := function(i,j)
  local w, k;
  w := sw[i]^2;
  for k in [i+1..j-1] do
    w := sw[k] * w * sw[k]^-1;
  od;
  return w;
end;;

a12w := aWord(1,2);; a13w := aWord(1,3);; a14w := aWord(1,4);;
a23w := aWord(2,3);; a24w := aWord(2,4);; a34w := aWord(3,4);;

memcheck := ForAll([a12w,a13w,a14w,a23w,a24w,a34w], w -> Image(hom,w) = ());;
Print("all_a_ij_words_in_kernel=", memcheck, "\n");

# Test: can Image(iso, .) rewrite an arbitrary P-element (given as a B-word)
# directly, via the coset-table machinery (not general word-problem)?
Print("Attempting Image(iso, a12w)...\n");
theta_a12 := Image(iso, a12w);;
Print("theta_a12 = ", theta_a12, "\n");
theta_a13 := Image(iso, a13w);;
Print("theta_a13 = ", theta_a13, "\n");
theta_a14 := Image(iso, a14w);;
Print("theta_a14 = ", theta_a14, "\n");
theta_a23 := Image(iso, a23w);;
Print("theta_a23 = ", theta_a23, "\n");
theta_a24 := Image(iso, a24w);;
Print("theta_a24 = ", theta_a24, "\n");
theta_a34 := Image(iso, a34w);;
Print("theta_a34 = ", theta_a34, "\n");

Print("D1_STAGE1_DONE\n");
