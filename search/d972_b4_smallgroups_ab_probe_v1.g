if LoadPackage("smallgrp")<>true then Error("SG AB probe: smallgrp unavailable"); fi;
for n in [24,48,72,96,120] do
  Print("SG_AB_ORDER ",n,"\n");
od;
Print("SG_AB_48_48 ",AbelianInvariants(SmallGroup(48,48)),"\n");
Print("SG_AB_48_49 ",AbelianInvariants(SmallGroup(48,49)),"\n");
Print("SG_AB_48_50 ",AbelianInvariants(SmallGroup(48,50)),"\n");
Print("SG_AB_96_185 ",AbelianInvariants(SmallGroup(96,185)),"\n");
