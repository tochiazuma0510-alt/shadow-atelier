## koubou158 M2 sweep: generalized hexagon word builder.
## Builds H1(m,f), H2(m,f) per mathematician spec (commander msg 2026-08-22):
##   H1(m,f) := [s1 x12^m f^-1 s2 x23^m f] * [f^-1 s1 s2 (x13 x23)^m]^-1
##   H2(m,f) := [f^-1 s2 x23^m f s1 x12^m] * [s2 s1 (x12 x13)^m f]^-1
## at B3 level (s1,s2 = Artin generators; x12,x13,x23 = PB3 pure-braid
## generators expressed as Artin words via the standard aij formula),
## then rewrites the result (which must land in PB3) into a word over
## [x12,x13,x23] via GAP's own Reidemeister-Schreier machinery
## (IsomorphismFpGroupByGenerators) -- no hand-rolled coset rewriting.
##
## f is FIXED_WORD (2-letter alphabet 1,2) embedded via letter1->x12,
## letter2->x23 (matching the existing codebase's embed_f2_pb3/X0=[4]
## convention: FIXED_WORD's slot "1" plays the role of the PURE braid
## generator x12, not the raw Artin generator s1 -- confirmed by X0=[4]
## in search/koubou158_L3_core_v1_1.py corresponding exactly to
## coface(x12,slot=0)=a23=index4 in the q3_chief receipt).
##
## Output: for each requested m, prints H1(m,f) and H2(m,f) as words over
## {1,2,3} (1=x12,2=x13,3=x23), one per line, machine-parseable.

FIXED_WORD := [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1];;

F := FreeGroup("s1","s2");;
fs1 := F.1;; fs2 := F.2;;
B3 := F / [fs1*fs2*fs1*(fs2*fs1*fs2)^-1];;
b1 := B3.1;; b2 := B3.2;;
s1 := b1;; s2 := b2;;

x12 := b1^2;;
x13 := b2*b1^2*b2^-1;;
x23 := b2^2;;

PB3 := Subgroup(B3, [x12,x13,x23]);;
idx := Index(B3,PB3);;
Print("PB3_INDEX ", idx, "\n");;
if idx <> 6 then Error("157m2: PB3 index is not 6"); fi;

## f = FIXED_WORD embedded via letter1->x12, letter2->x23
EmbedF2ToPB3Elt := function(word)
  local out, letter;
  out := One(B3);;
  for letter in word do
    if letter = 1 then out := out*x12;
    elif letter = -1 then out := out*x12^-1;
    elif letter = 2 then out := out*x23;
    elif letter = -2 then out := out*x23^-1;
    else Error("157m2: bad F2 letter ", letter);
    fi;
  od;
  return out;
end;;

f := EmbedF2ToPB3Elt(FIXED_WORD);;
Print("F_IN_PB3 ", f in PB3, "\n");;

## Reidemeister-Schreier: isomorphism PB3 -> fp group on [x12,x13,x23]
iso := IsomorphismFpGroupByGenerators(PB3, [x12,x13,x23]);;
FPB3 := Range(iso);;

WordFromFpElt := function(fpElt)
  local ext, out, i, gen, exp;
  ext := ExtRepOfObj(UnderlyingElement(fpElt));;
  out := [];;
  for i in [1,3..Length(ext)-1] do
    gen := ext[i];; exp := ext[i+1];;
    if exp > 0 then Append(out, ListWithIdenticalEntries(exp, gen));
    else Append(out, ListWithIdenticalEntries(-exp, -gen)); fi;
  od;
  return out;
end;;

PB3WordOf := function(elt)
  if not (elt in PB3) then Error("157m2: element not in PB3, cannot rewrite"); fi;
  return WordFromFpElt(Image(iso, elt));
end;;

MyPrintWord := function(tag, w)
  local s, x;
  s := tag;;
  for x in w do s := Concatenation(s, " ", String(x)); od;
  Print(s, "\n");
end;;

BuildH1H2 := function(m)
  local xm12, xm23, xm13, A, Bw, H1, A2, B2, H2;
  xm12 := x12^m;; xm23 := x23^m;; xm13 := x13^m;;
  A := s1 * xm12 * f^-1 * s2 * xm23 * f;;
  Bw := f^-1 * s1 * s2 * (x13*x23)^m;;
  H1 := A * Bw^-1;;
  A2 := f^-1 * s2 * xm23 * f * s1 * xm12;;
  B2 := s2 * s1 * (x12*x13)^m * f;;
  H2 := A2 * B2^-1;;
  Print("M ", m, " H1_IN_PB3 ", H1 in PB3, " H2_IN_PB3 ", H2 in PB3, "\n");;
  if (H1 in PB3) and (H2 in PB3) then
    MyPrintWord(Concatenation("H1_WORD_M", String(m)), PB3WordOf(H1));;
    MyPrintWord(Concatenation("H2_WORD_M", String(m)), PB3WordOf(H2));;
  else
    Print("NOT_PURE_M ", m, "\n");;
  fi;
end;;

for mm in [0,2,3,5,6,8] do
  BuildH1H2(mm);;
od;

Print("DONE\n");;
QUIT;
