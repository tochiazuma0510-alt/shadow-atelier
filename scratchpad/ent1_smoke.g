## scratchpad/ent1_smoke.g -- ENT-1 事前検算(実装前の健全性チェック)
## B3 = <s1,s2|s1s2s1=s2s1s2> を fp-group として構成し、
## MakeGn(3) (=G_3, |G_3|=108) と整合するか sanity check する。
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;

F := FreeGroup("s1","s2");;
s1 := F.1;; s2 := F.2;;
B3 := F / [ s1*s2*s1*(s2*s1*s2)^-1 ];;
Print("B3 defined. relators = ", RelatorsOfFpGroup(B3), "\n");

# S3 target for rho
S3 := SymmetricGroup(3);;
rhoHom := GroupHomomorphismByImages(B3, S3, GeneratorsOfGroup(B3), [(1,2),(2,3)]);;
Print("rho: B3->S3 well-defined? ", rhoHom <> fail, "\n");

g3 := MakeGn(3);;
Print("|G3| = ", Size(g3.G), "  ord(x)=", Order(g3.x), "  ord(y)=", Order(g3.y), "\n");

b1 := B3.1;; b2 := B3.2;;
xw := b1^2;; yw := b2^2;;
DeltaW := b1*b2*b1;;
cw := DeltaW^2;;

# Try: is there a hom B3 -> G3 sending s1^2->g3.x, s2^2->g3.y directly?
# (Not expected to be well-defined on all of B3 since B3/PB3=S3 must act;
#  this is just a probe, not the real construction -- G3 is a PB3-quotient
#  only, defined via kernel K^(3) that is B3-normal but the map itself is
#  only defined on PB3, not extendable to a hom out of B3 with s1,s2 as
#  free images.)
Print("DONE_SMOKE\n");
QUIT;
