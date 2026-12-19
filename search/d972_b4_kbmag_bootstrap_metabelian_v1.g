#############################################################################
## Dedicated no-workflow-change bootstrap for the raw K metabelian lane.
##
## The generic bootstrap already owns the package build/probe contract, but
## its target allow-list predates the metabelian producer.  This shim pins
## that bootstrap byte-for-byte, adds exactly one allow-listed target in a
## temporary copy, and then lets the original fail-closed build/probe logic
## run.  No repository source is edited at runtime.
#############################################################################

D972MBBasePath:="search/d972_b4_kbmag_bootstrap_v1.g";;
D972MBBaseSha:="ea679047579065c03ac47680aaf97fe3b1ee7726fbc6f2eee273277307d6fb25";;
D972MBTarget:="search/d972_b4_u_metabelian_kbmag_v1.g";;
if not IsBound(D972_B4_KBMAG_BOOTSTRAP_TARGET) or
   D972_B4_KBMAG_BOOTSTRAP_TARGET<>D972MBTarget then
  Error("metabelian bootstrap: target must be the pinned metabelian producer");
fi;
D972MBRaw:=StringFile(D972MBBasePath);;
if D972MBRaw=fail or HexSHA256(D972MBRaw)<>D972MBBaseSha then
  Error("metabelian bootstrap: frozen base SHA drift");
fi;
D972MBNeedle:="  \"search/d972_b4_simplified_orderings_v1.g\" ]";;
D972MBReplacement:=Concatenation(
  "  \"search/d972_b4_simplified_orderings_v1.g\",\n",
  "  \"search/d972_b4_u_metabelian_kbmag_v1.g\" ]");;
D972MBAt:=PositionSublist(D972MBRaw,D972MBNeedle);;
if D972MBAt=fail or
   PositionSublist(D972MBRaw{[D972MBAt+Length(D972MBNeedle)..Length(D972MBRaw)]},D972MBNeedle)<>fail then
  Error("metabelian bootstrap: allow-list splice drift");
fi;
D972MBPatched:=Concatenation(D972MBRaw{[1..D972MBAt-1]},D972MBReplacement,
  D972MBRaw{[D972MBAt+Length(D972MBNeedle)..Length(D972MBRaw)]});;
D972MBTemp:=Filename(DirectoryTemporary(),"d972_b4_kbmag_bootstrap_metabelian_base.g");;
FileString(D972MBTemp,D972MBPatched);;
Read(D972MBTemp);;
Print("B4_KBMAG_METABELIAN_BOOTSTRAP_SHIM_PASS target=",D972MBTarget,
  " base_sha256=",D972MBBaseSha,"\n");
