# koubou158_completeness_d1_reproduce_v1.g
# Independent second-system reproduction of theta' (commander instruction
# 2026-08-22, third followup, item 1): re-runs the SAME procedure as
# search/koubou158_completeness_d1_v1.g (build B4, Kernel(B4->S4),
# IsomorphismFpGroup(P), Image(iso, a_ij sigma-word)) from a SEPARATE
# script file, and additionally re-derives Pfp's 11 relators
# (search/koubou158_completeness_tzcheck2_v1.g's output) in the SAME run,
# then machine-compares both against the previously recorded values.
# Independence note: this is the SAME producer-side procedure re-executed
# (not an alternate algorithm) -- its purpose is byte-reproducibility of a
# GAP computation across runs (same inputs, same deterministic algorithm
# -> same coset table -> same output), NOT an independent mathematical
# cross-check (that is crosscheck/check_koubou158_completeness_d1_v1.py's
# job, a from-scratch reimplementation of the judgement logic).
Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
Fs1 := F.1;; Fs2 := F.2;; Fs3 := F.3;;
B := F / [ Fs1*Fs2*Fs1*(Fs2*Fs1*Fs2)^-1, Fs2*Fs3*Fs2*(Fs3*Fs2*Fs3)^-1, Fs1*Fs3*(Fs3*Fs1)^-1 ];;
Bg := GeneratorsOfGroup(B);;
s1 := Bg[1];; s2 := Bg[2];; s3 := Bg[3];;

hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;
Print("kernel_index=", Index(B,P), "\n");
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
Print("pfp_gen_count=", Length(GeneratorsOfGroup(Pfp)), "\n");
Print("pfp_rel_count=", Length(RelatorsOfFpGroup(Pfp)), "\n");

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

theta_a12 := Image(iso, a12w);;
theta_a13 := Image(iso, a13w);;
theta_a14 := Image(iso, a14w);;
theta_a23 := Image(iso, a23w);;
theta_a24 := Image(iso, a24w);;
theta_a34 := Image(iso, a34w);;
Print("theta_a12 = ", theta_a12, "\n");
Print("theta_a13 = ", theta_a13, "\n");
Print("theta_a14 = ", theta_a14, "\n");
Print("theta_a23 = ", theta_a23, "\n");
Print("theta_a24 = ", theta_a24, "\n");
Print("theta_a34 = ", theta_a34, "\n");

rels := RelatorsOfFpGroup(Pfp);;
Print("pfp_relator_count=", Length(rels), "\n");
for i in [1..Length(rels)] do
  Print("pfp_relator_", i, " = ", rels[i], "\n");
od;

# Previously recorded values (search/koubou158_completeness_d1_v1.g +
# search/koubou158_completeness_tzcheck2_v1.g output, transcribed into
# search/koubou158_completeness_d1_python_v1.py THETA_PRIME/PFP_RELATORS),
# reproduced here as GAP words for a direct machine comparison (same free
# group F1..F6 = Pfp's generators) rather than string-eyeball comparison.
prevF := FreeGroup("F1","F2","F3","F4","F5","F6");;
pv := GeneratorsOfGroup(prevF);;
PF1:=pv[1];;PF2:=pv[2];;PF3:=pv[3];;PF4:=pv[4];;PF5:=pv[5];;PF6:=pv[6];;
prev_theta_a12 := PF1^-1;;
prev_theta_a13 := PF1*PF2*PF4^-1*PF2^-1*PF1^-1;;
prev_theta_a14 := PF1*PF2*PF4*PF2^-1*PF3*PF5*PF6^-1*PF5^-1*PF3^-1*PF2*PF4^-1*PF2^-1*PF1^-1;;
prev_theta_a23 := PF2^-1;;
prev_theta_a24 := PF2*PF3*PF5^-1*PF3^-1*PF2^-1;;
prev_theta_a34 := PF3^-1;;

prev_rels := [
  PF3*PF1*PF3^-1*PF1^-1,
  PF6*PF2^-1*PF6^-1*PF2,
  PF4*PF1*PF4^-1*PF2^-1*PF1^-1*PF2,
  PF5*PF2*PF3*PF5^-1*PF3^-1*PF2^-1,
  PF6*PF4*PF3*PF6^-1*PF3^-1*PF4^-1,
  PF5*PF6*PF1*PF6^-1*PF5^-1*PF1^-1,
  PF2*PF4*PF2^-1*PF1^-1*PF4^-1*PF1,
  PF3*PF5*PF2*PF5^-1*PF3^-1*PF2^-1,
  PF6*PF1*PF5^-1*PF1^-1*PF6^-1*PF5,
  PF6*PF4*PF6^-1*PF3^-1*PF4^-1*PF3,
  PF2^-1*PF5^-1*PF2*PF4*PF2^-1*PF5*PF2*PF4^-1
];;

# Machine comparison: rewrite THIS run's theta_a_ij / rels (words in
# Pfp's generators, an fp-group quotient of the free group prevF) via the
# free-group projection prevF -> Pfp (same generator index correspondence
# F1..F6 <-> Pfp's own generators 1..6) and compare as FREE WORDS (no
# group-relation reduction needed on either side -- both this run's values
# and the previous transcription are already fully free-reduced signed-
# letter sequences over the same 6 symbols).
toList := function(w) return LetterRepAssocWord(w); end;;

thisRun := [theta_a12, theta_a13, theta_a14, theta_a23, theta_a24, theta_a34];;
prevRun := [prev_theta_a12, prev_theta_a13, prev_theta_a14, prev_theta_a23, prev_theta_a24, prev_theta_a34];;

# Comparison: compare LetterRepAssocWord of thisRun[i] (an element of
# Pfp, an fp-group) against prevRun[i] (a free-group element over the
# SAME generator names/order) -- both reduce to the canonical signed-
# letter list GAP itself uses internally.
thetaMatch2 := true;;
thetaDetails := [];;
for i in [1..6] do
  local_this := LetterRepAssocWord(UnderlyingElement(thisRun[i]));
  local_prev := LetterRepAssocWord(prevRun[i]);
  Add(thetaDetails, rec(index := i, this_run := local_this, prev_run := local_prev, match := local_this = local_prev));
  if local_this <> local_prev then thetaMatch2 := false; fi;
od;
Print("theta_prime_reproduction_match (6/6)=", thetaMatch2, "\n");
Print("theta_details=", thetaDetails, "\n");

relsMatch := (Length(rels) = Length(prev_rels));;
relDetails := [];;
if relsMatch then
  for i in [1..Length(rels)] do
    local_this := LetterRepAssocWord(rels[i]);
    local_prev := LetterRepAssocWord(prev_rels[i]);
    Add(relDetails, rec(index := i, this_run := local_this, prev_run := local_prev, match := local_this = local_prev));
    if local_this <> local_prev then relsMatch := false; fi;
  od;
fi;
Print("pfp_relators_reproduction_match (11/11)=", relsMatch, "\n");
Print("rel_details=", relDetails, "\n");

PrintTo("search/certs/koubou158_completeness_d1_reproduce_v1_raw.json",
  "{\n",
  "  \"kernel_index\": ", Index(B,P), ",\n",
  "  \"pfp_gen_count\": ", Length(GeneratorsOfGroup(Pfp)), ",\n",
  "  \"pfp_rel_count\": ", Length(RelatorsOfFpGroup(Pfp)), ",\n",
  "  \"all_a_ij_words_in_kernel\": ", memcheck, ",\n",
  "  \"theta_prime_reproduction_match\": ", thetaMatch2, ",\n",
  "  \"pfp_relators_reproduction_match\": ", relsMatch, "\n",
  "}\n"
);

Print("D1_REPRODUCE_DONE\n");
