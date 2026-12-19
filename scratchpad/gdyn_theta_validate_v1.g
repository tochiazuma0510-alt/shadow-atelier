## Validate the theta-composition symmetrization trick against the KNOWN N1^sym=576 result,
## using the degree-12 pi-action (H_T's own action) instead of the degree-1728 K-action.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

A4 := AlternatingGroup(4);;
aa := (2,3,4);;  bb := (1,2,3);;
reghom := RegularActionHomomorphism(A4);;
PX := Image(reghom, aa);;  PY := Image(reghom, bb);;
Print("|Group(PX,PY)| = ", Size(Group(PX,PY)), " (expect 12, this is just A4's regular rep)\n");

## theta-composition trick: copy2 x-image = PY^-1*PX^-1, y-image=PX ; copy3 x=PY, y=PY^-1*PX^-1
PX2 := PY^-1*PX^-1;;  PY2 := PX;;
PX3 := PY;;            PY3 := PY^-1*PX^-1;;

Xcomb := PermList(Concatenation(List([1..12], j-> j^PX), List([1..12], j-> 12+j^PX2), List([1..12], j-> 24+j^PX3)));;
Ycomb := PermList(Concatenation(List([1..12], j-> j^PY), List([1..12], j-> 12+j^PY2), List([1..12], j-> 24+j^PY3)));;
G := Group(Xcomb, Ycomb);;
Print("|G| via theta-composition method = ", Size(G), "  (expect 576, matches known N1sym)\n");
Print("IdGroup = ", IdGroup(G), "  (expect [576,8664])\n");

QUIT;
