## scratchpad/koubou83_W1W2_v1.g -- mathematician instruction 2026-08-22 (via commander):
## W-1: (a,b) abelianization of f'=f*w for the SURVIVES order3 witnesses (C6-elt2,C6-elt3,
##      both windows), computed on the ACTUAL PRODUCT (not f,w separately) -- prediction P-83-3: (0,0).
## W-2: free-group symbolic test (no relations) f'*theta(f')=1 and tau^2(f')*tau(f')*f'=1 --
##      prediction: FALSE (a TRUE result would indicate a second integral family -- report immediately).
## Requires witness_word (sigma-word) for C6-elt2 and C6-elt3 in both windows, extracted from the
## main augmented-system sweep (koubou83_K3_verdict_v1.g)'s WITNESS_WORD[...] print lines.

Read("search/probe/wac_v1/gap_output_prelude.g");

FreeReduce := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;
InvWord := function(w) return List(Reversed(w), l -> -l); end;;

PB_next := [ [2,3], [1,4], [5,1], [6,2], [3,6], [4,5] ];;
PB_valw := [ [ [], [] ], [ [1], [] ], [ [], [2] ], [ [], [-2,-1] ], [ [-1,-2], [] ], [ [2], [1] ] ];;
PB_valk := [ [0,0], [0,0], [0,0], [0,1], [1,0], [0,0] ];;
PBcoords := function(W)
  local i, accW, acck, l, letter, nexti, val, kx;
  i := 1;;  accW := [];;  acck := 0;;
  for l in W do
    letter := AbsInt(l);;
    if l > 0 then
      nexti := PB_next[i][letter];;  val := PB_valw[i][letter];;  kx := PB_valk[i][letter];;
      Append(accW, val);;  acck := acck + kx;;  i := nexti;;
    else
      nexti := PB_next[i][letter];;  val := PB_valw[nexti][letter];;  kx := PB_valk[nexti][letter];;
      Append(accW, InvWord(val));;  acck := acck - kx;;  i := nexti;;
    fi;
  od;
  if i <> 1 then Error("PBcoords: not in PB3"); fi;
  return [FreeReduce(accW), acck];;
end;;

## reverse of xy-doubling: sigma-word (doubled letters) -> xy-word
UndoubleSigmaToXY := function(sigmaWord)
  local out, i, l1, l2;
  out := [];
  i := 1;;
  while i <= Length(sigmaWord) do
    l1 := sigmaWord[i];;  l2 := sigmaWord[i+1];;
    if l1 <> l2 then Error("UndoubleSigmaToXY: not a valid doubling at position ", i, ": ", l1, ",", l2); fi;
    if l1 = 1 then Add(out, 1); elif l1 = -1 then Add(out, -1);
    elif l1 = 2 then Add(out, 2); elif l1 = -2 then Add(out, -2);
    else Error("bad sigma letter ", l1); fi;
    i := i + 2;;
  od;
  return out;;
end;;

ThetaWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2); elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1); elif l = -2 then Add(out, -1);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
end;;

TauWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Append(out, [2]);
    elif l = -1 then Append(out, [-2]);
    elif l = 2 then Append(out, [-2,-1]);
    elif l = -2 then Append(out, [1,2]);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
end;;

ComputeLinking := function(sigmaWord)
  local perm, lk12, lk13, lk23, l, k, s, sA, sB, pr, tmp;
  perm := [1,2,3];;
  lk12 := 0;; lk13 := 0;; lk23 := 0;;
  for l in sigmaWord do
    k := AbsInt(l);;  s := SignInt(l);;
    sA := perm[k];;  sB := perm[k+1];;
    pr := Set([sA, sB]);;
    if pr = [1,2] then lk12 := lk12 + s;
    elif pr = [1,3] then lk13 := lk13 + s;
    elif pr = [2,3] then lk23 := lk23 + s;
    else Error("bad strand pair ", pr); fi;
    tmp := perm[k];;  perm[k] := perm[k+1];;  perm[k+1] := tmp;;
  od;
  return [lk12, lk13, lk23];;
end;;
ABGamma := function(sigmaWord)
  local lk;
  lk := ComputeLinking(sigmaWord);;
  return [lk[1]-lk[2], lk[3]-lk[2], lk[2]];;
end;;

## --- fill these in from the main sweep's WITNESS_WORD[C6-elt2]/[C6-elt3] output (both windows) ---
Read("scratchpad/w1w2_witness_data.g");   ## defines FSIGMA_154161, W_C6ELT2_154161, W_C6ELT3_154161, etc.

RunW1W2 := function(label, Fsigma, witnessWord)
  local fprime, ab, Htheta, tau1, tau2, Htau;
  fprime := FreeReduce(Concatenation(Fsigma, witnessWord));;
  ## W-1: (a,b) of f' as a sigma-word (PB3 abelianization, additive homomorphism -- computed
  ## directly on the actual product, not f,w separately)
  ab := ABGamma(fprime);;
  Print("[W-1][", label, "] (a,b,gamma)_f' = ", ab, "  [PREDICTION P-83-3: (0,0)]\n");

  ## W-2: free-group symbolic test (undouble to xy-word first, since Theta/Tau act on x,y)
  fxyprime := UndoubleSigmaToXY(fprime);;
  Htheta := FreeReduce(Concatenation(fxyprime, ThetaWordFree(fxyprime)));;
  tau1 := TauWordFree(fxyprime);;
  tau2 := TauWordFree(tau1);;
  Htau := FreeReduce(Concatenation(tau2, Concatenation(tau1, fxyprime)));;
  Print("[W-2][", label, "] f'*theta(f')=1 (free): ", Htheta = [],
        "   tau^2(f')*tau(f')*f'=1 (free): ", Htau = [],
        "  [PREDICTION: both FALSE]\n");
end;;

RunW1W2("C6-elt2_154161", FSIGMA_C6ELT2_154161, W_C6ELT2_154161);;
RunW1W2("C6-elt3_154161", FSIGMA_C6ELT3_154161, W_C6ELT3_154161);;
RunW1W2("C6-elt2_154163", FSIGMA_C6ELT2_154163, W_C6ELT2_154163);;
RunW1W2("C6-elt3_154163", FSIGMA_C6ELT3_154163, W_C6ELT3_154163);;

Print("\nW1W2_DONE\n");
