#############################################################################
## Bounded KBMAG probe on the finite pure two-generator presentation.
## Candidate only: no theorem is inferred from this output.
#############################################################################

D972QKSrc := StringFile("search/d972_b4_lowindex_v1.g");;
D972QKCut := PositionSublist(D972QKSrc,"\nli:=LowIndexSubgroupsFpGroup");;
if D972QKCut=fail then Error("q0 source marker drift"); fi;
D972QKTmp := Filename(DirectoryTemporary(),"d972_b4_q0_kb_prefix.g");;
FileString(D972QKTmp,D972QKSrc{[1..D972QKCut-1]});;
Read(D972QKTmp);;
if LoadPackage("kbmag")<>true then Error("kbmag unavailable"); fi;
D972QKRws := KBMAGRewritingSystem(pureFp);;
SetOrderingOfKBMAGRewritingSystem(D972QKRws,"shortlex");;
D972QKOpts := OptionsRecordOfKBMAGRewritingSystem(D972QKRws);;
D972QKOpts.maxeqns:=50000;; D972QKOpts.maxstates:=50000;;
D972QKOpts.maxwdiffs:=50000;; D972QKOpts.maxstoredlen:=[1000,1000];;
KnuthBendix(D972QKRws);;
Print("B4_Q0_KBMAG_RESULT confluent=",IsConfluent(D972QKRws),
  " reduced=",IsBound(D972QKRws!.reduced) and D972QKRws!.reduced=true,"\n");
QUIT;
