#############################################################################
## d972_b4_gquotient_simplify_v1.g
##
## Bounded structural probe for the exact universal presentation.  This is
## not a B proof and does not infer finiteness from a simplifier result; it
## records only whether Tietze simplification exposes a usable presentation
## before finite-target GQuotients is attempted.
#############################################################################

if not IsBound(GetEnv) then GetEnv := name -> fail; fi;
D972B4SInput:=fail;;
if IsBound(D972_B4_SIMPLIFY_INPUT) then D972B4SInput:=D972_B4_SIMPLIFY_INPUT; fi;
if D972B4SInput=fail then D972B4SInput:=GetEnv("D972_B4_SIMPLIFY_INPUT"); fi;
if D972B4SInput=fail or D972B4SInput="" then
  Error("B4 simplify input path is required");
fi;
D972B4STarget:=fail;;
if IsBound(D972_B4_SIMPLIFY_TARGET) then D972B4STarget:=D972_B4_SIMPLIFY_TARGET; fi;
if D972B4STarget=fail then D972B4STarget:=GetEnv("D972_B4_SIMPLIFY_TARGET"); fi;
if LoadPackage("json")<>true then Error("B4 simplify json package missing"); fi;
D972B4SSource:=StringFile(D972B4SInput);;
if D972B4SSource=fail then Error("B4 simplify input missing"); fi;
if HexSHA256(D972B4SSource)<>
   "caef3c6735678e1b87bc427791d4c96474d6a4c566d4078a8fafd89742c7d2c8" then
  Error("B4 simplify source SHA drift: ",HexSHA256(D972B4SSource));
fi;
D972B4SObj:=JsonStringToGap(D972B4SSource);;
D972B4SGens:=fail;;
if not IsRecord(D972B4SObj) or Length(D972B4SObj.all_relators)<>158 then
  Error("B4 simplify exact input drift");
fi;
D972B4SSigned:=function(a)
  local w,v;
  w:=One(D972B4SGens[1]);;
  for v in a do
    if v>0 then w:=w*D972B4SGens[v];
    else w:=w*D972B4SGens[-v]^-1; fi;
  od;
  return w;
end;;
D972B4SF:=FreeGroup(6);; D972B4SGens:=GeneratorsOfGroup(D972B4SF);;
D972B4SRels:=List(D972B4SObj.all_relators,D972B4SSigned);;
if Length(D972B4SRels)<>158 then Error("B4 simplify relator count drift"); fi;
D972B4SU:=D972B4SF/D972B4SRels;;
Print("B4_SIMPLIFY_BEGIN relators=158 source_sha256=",
  HexSHA256(D972B4SSource),"\n");
D972B4SIso:=IsomorphismSimplifiedFpGroup(D972B4SU);;
D972B4SS:=Range(D972B4SIso);;
Print("B4_SIMPLIFY_RESULT generators=",Length(GeneratorsOfGroup(D972B4SS)),
  " relators=",Length(RelatorsOfFpGroup(D972B4SS)),"\n");
if D972B4STarget<>fail and D972B4STarget<>"" then
  D972B4SG:=fail;;
  if D972B4STarget="SL2_3" then D972B4SG:=SL(2,3);
  elif D972B4STarget="GL2_3" then D972B4SG:=GL(2,3);
  elif D972B4STarget="SL2_4" then D972B4SG:=SL(2,4);
  elif D972B4STarget="GL2_4" then D972B4SG:=GL(2,4);
  elif D972B4STarget="SL2_5" then D972B4SG:=SL(2,5);
  elif D972B4STarget="GL2_5" then D972B4SG:=GL(2,5);
  else Error("B4 simplify unknown target: ",D972B4STarget);
  fi;
  D972B4SIsop:=IsomorphismPermGroup(D972B4SG);;
  D972B4SGp:=Image(D972B4SIsop);;
  Print("B4_SIMPLIFY_TARGET_BEGIN target=",D972B4STarget,
    " order=",Size(D972B4SG)," degree=",LargestMovedPoint(D972B4SGp),"\n");
  D972B4SQ:=GQuotients(D972B4SS,D972B4SGp:findall:=false);;
  Print("B4_SIMPLIFY_TARGET_RESULT target=",D972B4STarget,
    " epi_count_observed=",Length(D972B4SQ),"\n");
  Print("B4_SIMPLIFY_FINAL_MARKER status=STRUCTURAL_TARGET_PROBE_ONLY target=",
    D972B4STarget,"\n");
else
  Print("B4_SIMPLIFY_FINAL_MARKER status=STRUCTURAL_PROBE_ONLY\n");
fi;
