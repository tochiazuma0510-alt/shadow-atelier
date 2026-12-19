Read("search/probe/wac_v1/gap_output_prelude.g");
s := StringFile("scratchpad/r1gap1_blind/tiny.bin");;
Print("len=", Length(s), "\n");
for i in [1..Length(s)] do
  Print(IntChar(s[i]), " ");
od;
Print("\n");
