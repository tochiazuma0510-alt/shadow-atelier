# Test D1 rewriting for a SINGLE relator index at a time (passed as a GAP
# global RELIDX set via -c or hardcoded per invocation) to isolate which
# relator (if any) causes the coset-table rewriting to be slow/hang.
Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
Fs1 := F.1;; Fs2 := F.2;; Fs3 := F.3;;
B := F / [ Fs1*Fs2*Fs1*(Fs2*Fs1*Fs2)^-1, Fs2*Fs3*Fs2*(Fs3*Fs2*Fs3)^-1, Fs1*Fs3*(Fs3*Fs1)^-1 ];;
Bg := GeneratorsOfGroup(B);;
s1 := Bg[1];; s2 := Bg[2];; s3 := Bg[3];;

hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;
Print("Kernel done\n");
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
Print("iso done\n");

sw := [s1,s2,s3];;
aWord := function(i,j)
  local w, k;
  w := sw[i]^2;
  for k in [i+1..j-1] do
    w := sw[k] * w * sw[k]^-1;
  od;
  return w;
end;;
aImg := [ aWord(1,2), aWord(1,3), aWord(1,4), aWord(2,3), aWord(2,4), aWord(3,4) ];;

relWords := [
  [-1,2,1,2,4,-2,-4,-2],
  [-1,4,1,2,-4,-2],
  [-1,3,1,3,5,-3,-5,-3],
  [-1,5,1,3,-5,-3],
  [-1,6,1,-6],
  [-2,3,2,3,6,-3,-6,-3],
  [-2,5,2,3,6,-3,-6,-5,6,3,-6,-3],
  [-2,6,2,3,-6,-3],
  [-4,3,4,-3],
  [-4,5,4,5,6,-5,-6,-5],
  [-4,6,4,5,-6,-5]
];;

evalWordInB := function(rw)
  local x, letter;
  x := One(B);
  for letter in rw do
    if letter > 0 then
      x := x * aImg[letter];
    else
      x := x * aImg[-letter]^-1;
    fi;
  od;
  return x;
end;;

idx := RELIDX;;
rw := relWords[idx];;
Print("relator ", idx, " length=", Length(rw), "\n");
bElt := evalWordInB(rw);;
Print("evaluated in B, word length (free-reduced)=", Length(bElt), "\n");
inKernel := (Image(hom, bElt) = ());;
Print("in_kernel=", inKernel, "\n");
Print("calling Image(iso, bElt)...\n");
pfpImg := Image(iso, bElt);;
Print("pfp_image=", pfpImg, "\n");
isIdentity := (pfpImg = One(Pfp));;
Print("RELATOR_", idx, "_RESULT is_identity=", isIdentity, "\n");
Print("SINGLE_DONE\n");
