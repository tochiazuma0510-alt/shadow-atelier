## cheap sanity pass over all 13 windows: generation, orders, N_ord, charming
## count, canonical-id hash (for the 4 canonical ones, compare to spec table).
## NO CorrectedShadows scan here -- just group-theoretic self-consistency,
## meant to catch transcription bugs before spending CI budget.
Read("search/gaplib_common.g");
JUDGE_LIBRARY_ONLY := true;;
Read("search/kerchi-judge.g");

PrintStr := function(x)
  local s, ss;
  ss := "";;
  s := OutputTextString(ss, true);;
  SetPrintFormattingStatus(s, false);;
  PrintTo(s, x);;
  CloseStream(s);;
  return ss;
end;;

Sha256OfString := function(str)
  local tmp, f, line;
  tmp := "scratchpad/.tmp_sha13.txt";
  f := OutputTextFile(tmp, false);
  SetPrintFormattingStatus(f, false);
  PrintTo(f, str);
  CloseStream(f);
  Exec(Concatenation("sha256sum \"", tmp, "\" > \"", tmp, ".out\""));
  f := InputTextFile(Concatenation(tmp, ".out"));
  line := ReadLine(f);
  CloseStream(f);
  return line{[1..64]};
end;;

CanonHash := function(id, n, t, a1, b1, s1, s2)
  local canon;
  canon := Concatenation(id, "|n=", String(n), "|t=", String(t),
    "|a1=", PrintStr(a1), "|b1=", PrintStr(b1),
    "|S1=", PrintStr(s1), "|S2=", PrintStr(s2));
  return Sha256OfString(canon);
end;;

BuildS1S2 := function(a1, b1, n)
  local Sn, S3, Dgrp, embA, embS, agen, bgen, s1, s2;
  Sn := SymmetricGroup(n);;  S3 := SymmetricGroup(3);;
  Dgrp := DirectProduct(Sn, S3);;
  embA := Embedding(Dgrp, 1);;  embS := Embedding(Dgrp, 2);;
  agen := Image(embA, a1) * Image(embS, (1,3));;
  bgen := Image(embA, b1) * Image(embS, (1,3,2));;
  s1 := bgen^-1 * agen;;
  s2 := agen^-1 * bgen^2;;
  return [s1, s2];
end;;

CheckWindow := function(id, n, t, a1, b1)
  local An, ok1, ok2, s1s2, s1, s2, W, ch, h;
  Print("--- ", id, " (n=", n, ", t=", t, ") ---\n");
  An := AlternatingGroup(n);;
  ok1 := (Group(a1,b1) = An);;
  ok2 := (a1^2 = () and b1^3 = ());;
  Print("  <a1,b1>=A", n, "? ", ok1, "   a1^2=1,b1^3=1? ", ok2, "\n");
  s1s2 := BuildS1S2(a1, b1, n);;
  s1 := s1s2[1];;  s2 := s1s2[2];;
  Print("  braid? ", s1*s2*s1 = s2*s1*s2, "\n");
  W := MakeWindow(s1, s2);;
  Print("  c=id? ", W.c = Identity(W.Bq), "   ord(x)=", Order(W.x), " ord(y)=", Order(W.y),
        " N_ord=", W.Nord, "\n");
  ch := Filtered([0 .. W.Nord-1], m -> Gcd(2*m+1, W.Nord)=1);;
  Print("  charming count=", Length(ch), "\n");
  h := CanonHash(id, n, t, a1, b1, s1, s2);;
  Print("  canonical sha256 = ", h, "\n");
  return rec(id:=id, ok:=ok1 and ok2 and (s1*s2*s1=s2*s1*s2) and (W.c=Identity(W.Bq))
             and Order(W.x)=9 and Order(W.y)=9 and W.Nord=9 and Length(ch)=6, sha:=h);
end;;

results := [];;

## canonical 4
a1 := ( 1, 2)( 3, 5)( 4,10)( 6, 9);; b1 := ( 2, 9, 5)( 3, 4,10)( 6, 8, 7);;
w0_t1 := b1^-1*a1;;
Add(results, CheckWindow("W-E-A10-9t1", 10, 1, a1, b1));

a1 := ( 2,11)( 3, 8)( 4, 5)( 6, 7)( 9,10);; b1 := ( 1, 9,11)( 2,10, 8)( 3, 7, 5);;
w0_t2 := b1^-1*a1;;
Add(results, CheckWindow("W-E-A11-9t2", 11, 2, a1, b1));

a1 := ( 3, 9)( 4,11)( 5, 7)( 6,12)( 8,10);; b1 := ( 1, 9, 2)( 3, 8,11)( 4,10, 7)( 5, 6,12);;
w0_t3 := b1^-1*a1;;
Add(results, CheckWindow("W-E-A12-9t3", 12, 3, a1, b1));

a1 := ( 2,10)( 3, 8)( 4,12)( 5, 6)( 7,13)( 9,11);; b1 := ( 1, 9,10)( 2,11, 8)( 3, 7,12)( 4,13, 6);;
w0_t4 := b1^-1*a1;;
Add(results, CheckWindow("W-E-A13-9t4", 13, 4, a1, b1));

Print("\nw0_t1=", w0_t1, "\nw0_t2=", w0_t2, "\nw0_t3=", w0_t3, "\nw0_t4=", w0_t4, "\n");

## siblings t1 (n=10), w0 = (1,2,...,9)
t1sibs := [
  ["W-E-A10-9t1-o2", ( 3, 9)( 4, 6)( 5,10)( 7, 8)],
  ["W-E-A10-9t1-o3", ( 2, 3)( 4, 9)( 6, 8)( 7,10)],
  ["W-E-A10-9t1-o4", ( 2, 3)( 4, 9)( 5, 7)( 6,10)],
  ["W-E-A10-9t1-o5", ( 2, 4)( 3,10)( 5, 9)( 6, 7)],
  ["W-E-A10-9t1-o6", ( 2, 6)( 3, 4)( 7, 9)( 8,10)],
];;
for pr in t1sibs do
  a1 := pr[2];;  b1 := a1 * w0_t1^-1;;
  Add(results, CheckWindow(pr[1], 10, 1, a1, b1));
od;

## siblings t2 (n=11)
t2sibs := [
  ["W-E-A11-9t2-o2", ( 2, 3)( 4, 9)( 5,10)( 6, 7)( 8,11)],
  ["W-E-A11-9t2-o3", ( 2, 7)( 3,10)( 4, 5)( 6,11)( 8, 9)],
];;
for pr in t2sibs do
  a1 := pr[2];;  b1 := a1 * w0_t2^-1;;
  Add(results, CheckWindow(pr[1], 11, 2, a1, b1));
od;

## siblings t3 (n=12)
t3sibs := [
  ["W-E-A12-9t3-o2", ( 2, 4)( 3,12)( 5, 9)( 6,10)( 8,11)],
  ["W-E-A12-9t3-o3", ( 2, 6)( 3,10)( 5,11)( 7, 9)( 8,12)],
];;
for pr in t3sibs do
  a1 := pr[2];;  b1 := a1 * w0_t3^-1;;
  Add(results, CheckWindow(pr[1], 12, 3, a1, b1));
od;

Print("\n=== SUMMARY (", Length(results), " windows) ===\n");
allOk := true;;
for r in results do
  Print("  [", PF(r.ok), "] ", r.id, "  sha256=", r.sha, "\n");
  allOk := allOk and r.ok;;
od;
Print("ALL_OK = ", allOk, "\n");
QUIT;
