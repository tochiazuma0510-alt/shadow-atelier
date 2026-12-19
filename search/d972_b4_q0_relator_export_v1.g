#############################################################################
## Export the finite pure two-generator presentation used by the 140 U relators.
## This is a data bridge only; all later word claims require independent replay.
#############################################################################

D972Q0Src := StringFile("search/d972_b4_lowindex_v1.g");;
if D972Q0Src=fail then Error("q0 source missing"); fi;
D972Q0Cut := PositionSublist(D972Q0Src,"\nli:=LowIndexSubgroupsFpGroup");;
if D972Q0Cut=fail then Error("q0 source marker drift"); fi;
D972Q0Tmp := Filename(DirectoryTemporary(),"d972_b4_q0_prefix.g");;
FileString(D972Q0Tmp,D972Q0Src{[1..D972Q0Cut-1]});;
Read(D972Q0Tmp);;
if not IsBound(pureFp) or not IsBound(relsP) then Error("q0 presentation missing"); fi;
D972Q0RelWords := List(relsP,function(w)
  local e,o,i,g,n,j;
  e:=ExtRepOfObj(w);; o:=[];; i:=1;;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if n>0 then for j in [1..n] do Add(o,g); od;
    else for j in [1..-n] do Add(o,-g); od; fi;
    i:=i+2;
  od;
  return o;
end);;
D972Q0Json := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if not IsList(x) then Error("q0 json drift"); fi;
  p:=List([1..Length(x)],i->D972Q0Json(x[i]));;
  return Concatenation("[",JoinStringsWithSeparator(p,","),"]");
end;;
D972Q0Out := Filename(DirectoryTemporary(),"d972_b4_q0_relators_v1.json");;
if IsBound(D972_B4_Q0_RELATOR_OUTPUT) then D972Q0Out:=D972_B4_Q0_RELATOR_OUTPUT; fi;
D972Q0JsonText := Concatenation(
  "{\"schema\":\"d972-b4-q0-relators/v1\",\"generator_count\":2,\"relator_count\":",
  String(Length(D972Q0RelWords)),",\"relators\":",D972Q0Json(D972Q0RelWords),"}");;
D972Q0F:=OutputTextFile(D972Q0Out,false);; SetPrintFormattingStatus(D972Q0F,false);;
PrintTo(D972Q0F,Concatenation(D972Q0JsonText,"\n"));; CloseStream(D972Q0F);;
Print("B4_Q0_RELATOR_JSON ",D972Q0JsonText,"\n");
Print("B4_Q0_RELATOR_EXPORT relators=",Length(D972Q0RelWords)," output=",D972Q0Out,"\n");
QUIT;
