## scratchpad/koubou83_taskZ_v1.g -- Task Z (commander instruction 2026-08-22, HIGHEST
## PRIORITY): build f' = f_a*w (order2 rep * its witness, both from koubou83_survival_v3_1
## cert / crosscheck witness export), convert to an XY-word (PBcoords, recording the c-exponent
## separately), then test in the FREE GROUP F2=<x,y> (NO group relations at all, pure symbolic
## free reduction): f'*theta(f')=1  and  tau^2(f')*tau(f')*f'=1
##   theta: x<->y (swap)
##   tau:   x->y, y->z=(xy)^-1=y^-1*x^-1  (so tau: 1->[2], -1->[-2], 2->[-2,-1], -2->[1,2])

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");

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

## reverse of SubstXYtoSigma: sigma-word (doubled letters) -> xy-word (undoubled), by pairing
## consecutive identical letters. Errors loudly if the word isn't a valid doubling (sanity).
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

## --------- window data (f_sigma_word from producer cert, witness from crosscheck export) ---------
Read("scratchpad/witness_gap_data.g");   ## GAP_F_1152_154161, GAP_W_1152_154161, etc (from earlier task)

WINFO := [
  rec(id:="1152_154161", fSigma:=GAP_F_1152_154161, wSigma:=GAP_W_1152_154161),
  rec(id:="1152_154163", fSigma:=GAP_F_1152_154163, wSigma:=GAP_W_1152_154163)
];;

for winfo in WINFO do
  Print("\n\n================ WINDOW ", winfo.id, " ================\n");
  fxy := UndoubleSigmaToXY(winfo.fSigma);;
  Print("f_a (xy-word) length=", Length(fxy), "\n");

  wCoords := PBcoords(winfo.wSigma);;
  wxy := wCoords[1];;  wk := wCoords[2];;
  Print("witness w -> PBcoords: xy-word length=", Length(wxy), "  c-exponent k=", wk, "\n");

  fprime := FreeReduce(Concatenation(fxy, wxy));;
  Print("f' = f_a . w (xy-word, free-reduced) length=", Length(fprime), "\n");

  ## H_theta(f') = f' * theta(f'), free-group test (pure symbolic, NO group relations)
  Htheta := FreeReduce(Concatenation(fprime, ThetaWordFree(fprime)));;
  Print("H_theta(f') = f'*theta(f') reduces to empty (free group): ", Htheta = [], "  (length=", Length(Htheta), ")\n");

  ## H_tau(f') = tau^2(f') * tau(f') * f'
  tau1 := TauWordFree(fprime);;
  tau2 := TauWordFree(tau1);;
  Htau := FreeReduce(Concatenation(tau2, Concatenation(tau1, fprime)));;
  Print("H_tau(f') = tau^2(f')*tau(f')*f' reduces to empty (free group): ", Htau = [], "  (length=", Length(Htau), ")\n");

  Print("TASK_Z_VERDICT[", winfo.id, "]: BOTH_TRUE = ", (Htheta = []) and (Htau = []), "\n");
od;;

Print("\nTASKZ_DONE\n");
