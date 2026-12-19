Read("search/gaplib_common.g");
a1 := ( 1, 2)( 3, 5)( 4,10)( 6, 9);;
b1 := ( 2, 9, 5)( 3, 4,10)( 6, 8, 7);;
JUDGE_S1_IMG := ( 1, 2, 3, 4, 5, 6, 7, 8, 9)(11,12);;
JUDGE_S2_IMG := ( 1, 5,10, 3, 9, 7, 8, 6, 2)(12,13);;
id := "W-E-A10-9t1";;
n := 10;;
t := 1;;

PrintStr := function(x)
  local s, ss;
  ss := "";;
  s := OutputTextString(ss, true);;
  SetPrintFormattingStatus(s, false);;
  PrintTo(s, x);;
  CloseStream(s);;
  return ss;
end;;

canon := Concatenation(id, "|n=", String(n), "|t=", String(t),
  "|a1=", PrintStr(a1), "|b1=", PrintStr(b1),
  "|S1=", PrintStr(JUDGE_S1_IMG), "|S2=", PrintStr(JUDGE_S2_IMG));;
Print("CANON_STRING>>>", canon, "<<<\n");
WriteFile("scratchpad/canon_test.txt", canon);;
QUIT;
