#############################################################################
## d972_k8_extension_v2.g
##
## GHA-only compressed k=8 preflight and bridge.  The five order-eight
## kernels are never expanded over H^158 here.  The preflight computes the
## marked Hom(G9,Out(H)) census/orbits, checks the PSL(2,8) multiplier and
## Schur-cover gate, and enumerates H^2(G9,C2) classes when cohomolo is
## available.  A concrete extension-class producer may then hand one raw
## D972 task to bridge mode; bridge mode runs only the frozen 972-fibre worker.
##
## This file is deliberately not a workflow and is never a B all-pass tool.
## It does not use NormalSubgroups or IsomorphismGroups.  Every missing H^2
## lane is reported UNAVAILABLE rather than being treated as empty.
#############################################################################

Read("search/gaplib_common.g");;
Read("search/week3-psl-common.g");;

K8ESchema := "d972-k8-extension/v2";;
K8EPreSchema := "d972-k8-extension-preflight/v2";;
K8EFibreSchema := "d972-k8-extension-fibre/v2";;
K8ELabels := ["C8","C4xC2","C2^3","D8","Q8"];;
K8EGroupIds := [1,2,5,3,4];;
K8EAutExpected := [4,8,168,8,24];;
K8EOutExpected := [4,8,168,2,6];;
K8ETargetSHA := "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62";;
K8EInputSHA := "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
K8ETableSHA := [
  "004b96203a652f6f1c232af0a48e43cdcb63f8f1e3333bdbda5b3feeb86635f1",
  "2a8646b71db7184e8d7fd51f253b575d1f3277e2ff71906f7ae65b3fbf9230e2",
  "5f06920a637e6ce9d2724848f499b72dc80d4b862d0dcd03841382aa487e8031",
  "1f105821c2196f71db6a6a5061d21f0569e9fd3eac4613ea57833efb90e97b95",
  "6d99ad3b47ef7c2198fa93496c5243f5d3f9ae32a7c3556c161041eb7bb0cbc1"];;

K8EOutput := "";;
if IsBound(K8E_OUTPUT) then K8EOutput := K8E_OUTPUT; fi;
K8EMode := "preflight";;
if IsBound(K8E_MODE) then K8EMode := K8E_MODE; fi;

K8EBool := function(x)
  if x then return "true"; else return "false"; fi;
end;;
K8EString := function(s)
  return Concatenation("\"",ReplacedString(ReplacedString(String(s),"\\","\\\\"),"\"","\\\""),"\"");
end;;
K8EJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
K8EIntList := function(xs)
  return Concatenation("[",K8EJoin(List(xs,String),","),"]");
end;;
K8EPairList := function(xs)
  return Concatenation("[",K8EJoin(List(xs,p->Concatenation("[",String(p[1]),",",String(p[2]),"]")),","),"]");
end;;
K8EEmit := function(s)
  if K8EOutput="" then Print(s,"\n"); else WriteFile(K8EOutput,Concatenation(s,"\n")); fi;
end;;

K8EMakeDn := function(n)
  local r,s;
  r:=PermList(Concatenation([2..n],[1]));
  s:=PermList(List([1..n],j->((n-(j-1)) mod n)+1));
  if not (Order(r)=n and Order(s)=2 and s*r*s^-1=r^-1) then
    Error("K8E Dn relation failure");
  fi;
  return [r,s];
end;;

K8EMakeGn := function(n)
  local rs,r,s,x,y,tr;
  rs:=K8EMakeDn(n); r:=rs[1]; s:=rs[2];
  tr:=function(p,i)
    local l,j;
    l:=List([1..3*n],k->k);
    for j in [1..n] do l[j+(i-1)*n]:=(j^p)+(i-1)*n; od;
    return PermList(l);
  end;
  x:=tr(r,1)*tr(s,2)*tr(s,3);
  y:=tr(s*r,1)*tr(r,2)*tr(s*r,3);
  return rec(x:=x,y:=y,G:=Subgroup(SymmetricGroup(3*n),[x,y]),r:=r,s:=s,tr:=tr);
end;;

K8ETableFromGroup := function(G)
  local e,rest,labels,tbl,a,b;
  e:=One(G); rest:=Filtered(Elements(G),x->x<>e); SortBy(rest,String);
  labels:=Concatenation([e],rest); tbl:=[];
  for a in labels do Add(tbl,List(labels,b->Position(labels,a*b)-1)); od;
  return tbl;
end;;

K8ERelabel := function(tbl,p)
  local out,a,b;
  out:=List([1..Length(tbl)],i->List([1..Length(tbl)],j->0));
  for a in [0..Length(tbl)-1] do for b in [0..Length(tbl)-1] do
    out[p[a+1]+1][p[b+1]+1]:=p[tbl[a+1][b+1]+1];
  od; od;
  return out;
end;;

K8ECanonical := function(tbl)
  local best,p,moved;
  best:=fail;
  for p in PermutationsList([1..7]) do
    p:=Concatenation([0],p); moved:=K8ERelabel(tbl,p);
    if best=fail or Concatenation(moved)<Concatenation(best) then best:=moved; fi;
  od;
  return best;
end;;

K8EAutMaps := function(tbl)
  local out,p,a,b;
  out:=[];
  for p in PermutationsList([1..7]) do
    p:=Concatenation([0],p);
    if ForAll([0..7],a->ForAll([0..7],b->
      p[tbl[a+1][b+1]+1]=tbl[p[a+1]+1][p[b+1]+1])) then Add(out,p); fi;
  od;
  return out;
end;;

K8EPermOfMap := function(p)
  return PermList(List(p,x->x+1));
end;;

K8EInnerPerms := function(tbl)
  local out,h,hinv,x,hx;
  out:=[];
  for h in [0..7] do
    hinv:=Position(List([0..7],x->tbl[h+1][x+1]),0)-1;
    Add(out,PermList(List([0..7],x->
      tbl[tbl[h+1][x+1]+1][hinv+1]+1)));
  od;
  return out;
end;;

K8EGroupByLabel := function(label)
  local all,i,G,tbl,canon,auts,A,I,qmap,O;
  all:=AllSmallGroups(8); G:=fail;
  for i in [1..Length(all)] do
    if IdGroup(all[i])=[8,K8EGroupIds[Position(K8ELabels,label)]] then G:=all[i]; break; fi;
  od;
  if G=fail then Error("K8E missing SmallGroup label ",label); fi;
  tbl:=K8ECanonical(K8ETableFromGroup(G));
  auts:=K8EAutMaps(tbl);
  A:=Subgroup(SymmetricGroup(8),List(auts,K8EPermOfMap));
  I:=Subgroup(SymmetricGroup(8),K8EInnerPerms(tbl));
  if not IsNormal(A,I) then Error("K8E inner automorphisms are not normal"); fi;
  qmap:=NaturalHomomorphismByNormalSubgroup(A,I); O:=Image(qmap);
  return rec(label:=label,G:=G,table:=tbl,auts:=auts,Aut:=A,Inn:=I,
    quotient_map:=qmap,Out:=O,outer_elements:=Elements(O));
end;;

K8EHomPairs := function(G,generators,O)
  local out,a,b,hom,elts;
  out:=[]; elts:=Elements(O);
  for a in elts do for b in elts do
    hom:=GroupHomomorphismByImages(G,O,generators,[a,b]);
    if hom<>fail then Add(out,[Position(elts,a),Position(elts,b)]); fi;
  od; od;
  return out;
end;;

K8EPairRank := function(p,n) return (p[1]-1)*n+p[2]; end;;

K8EOrbitReps := function(O,pairs)
  local n,elts,remaining,reps,p,t,ranks,mn,q;
  n:=Size(O); elts:=Elements(O); remaining:=Set(List(pairs,p->K8EPairRank(p,n))); reps:=[];
  while Length(remaining)>0 do
    mn:=Minimum(remaining); q:=QuoInt(mn-1,n)+1;
    p:=[q,((mn-1) mod n)+1]; Add(reps,p);
    ranks:=Set(List(elts,t->K8EPairRank([
      Position(elts,elts[p[1]]^t),Position(elts,elts[p[2]]^t)],n)));
    remaining:=Difference(remaining,ranks);
  od;
  return reps;
end;;

K8EInvariantLineStats := function(info,pairs)
  local O,elts,counts,p,a,b,j,c;
  O:=info.Out; elts:=info.outer_elements; counts:=[];
  for p in pairs do
    a:=PreImagesRepresentative(info.quotient_map,elts[p[1]]);
    b:=PreImagesRepresentative(info.quotient_map,elts[p[2]]); c:=0;
    for j in [2..8] do if j^a=j and j^b=j then c:=c+1; fi; od;
    Add(counts,c);
  od;
  return rec(all:=ForAll(counts,c->c>0),minimum:=Minimum(counts),
    distribution:=Collected(counts));
end;;

K8EBuildPSL28 := function()
  local Smat,Tmat,Sperm,Tperm,w,x4,y4,P;
  CheckGF8(); Smat:=MakeMatGF8(1,0,1,1); Tmat:=MakeMatGF8(4,3,1,5);
  Sperm:=MatToPermGF8(Smat); Tperm:=MatToPermGF8(Tmat); w:=Sperm*Tperm^-1;
  x4:=w^2; y4:=Sperm^-1*x4*Sperm;
  P:=Subgroup(SymmetricGroup(Maximum(LargestMovedPoint(x4),LargestMovedPoint(y4))),[x4,y4]);
  if Size(P)<>504 then Error("K8E PSL order drift"); fi;
  return rec(P:=P,x:=x4,y:=y4);
end;;

K8EBFSPresentation := function(G,pair)
  local F,u,w,elems,words,gens,i,pr,x,xF,g2,j,rels,rel;
  F:=FreeGroup(2); u:=F.1; w:=F.2; elems:=[One(G)]; words:=[One(F)];
  gens:=[[pair[1],u],[pair[2],w]]; i:=1;
  while i<=Length(elems) do
    for pr in gens do x:=pr[1]; xF:=pr[2]; g2:=elems[i]*x;
      j:=Position(elems,g2); if j=fail then Add(elems,g2); Add(words,words[i]*xF); fi;
    od; i:=i+1;
  od;
  rels:=[];
  for i in [1..Length(elems)] do for pr in gens do x:=pr[1]; xF:=pr[2];
    g2:=elems[i]*x; j:=Position(elems,g2); rel:=words[i]*xF*words[j]^-1;
    if rel<>One(F) then Add(rels,rel); fi;
  od; od;
  return rec(F:=F,rels:=rels);
end;;

K8EH2C2 := function(G9,pair)
  local loaded,pres,Fq,one,chr,dim,vecs,classes,v,E,status,Rperm;
  loaded:=LoadPackage("cohomolo");
  if loaded<>true then return rec(status:="UNAVAILABLE",reason:="cohomolo not loaded"); fi;
  Rperm:=Subgroup(SymmetricGroup(Maximum(LargestMovedPoint(pair[1]),LargestMovedPoint(pair[2]))),pair);
  pres:=K8EBFSPresentation(Rperm,pair); Fq:=pres.F/pres.rels; one:=One(GF(2));
  chr:=CHR(Rperm,2,Fq,[[[one]],[[one]]]); dim:=SecondCohomologyDimension(chr);
  if dim>12 then return rec(status:="UNAVAILABLE",reason:="class cap",dimension:=dim); fi;
  if dim=0 then vecs:=[[]]; else vecs:=Cartesian(List([1..dim],i->[0,1])); fi;
  classes:=[];
  for v in vecs do
    if ForAll(v,z->z=0) then E:=SplitExtensionCHR(chr); else E:=NonsplitExtension(chr,v); fi;
    Add(classes,Concatenation("{\"vector\":",K8EIntList(v),
      ",\"extension_order\":",String(Size(E)),"}"));
  od;
  status:="ENUMERATED";
  return rec(status:=status,dimension:=dim,classes:=classes,class_count:=Length(classes));
end;;

K8EPreflight := function()
  local g9,P,pdata,pmult,cover,pkernel,rows,i,info,pairs,reps,stat,
        phom,phomCount,h2,red,groupRows,rowsJson,h2json,redJson,source;
  if LoadPackage("smallgrp")<>true then Error("K8E smallgrp package unavailable"); fi;
  if StringFile("search/certs/d972_b4_p2_magnus_input_v2_20260816.json")=fail or
     HexSHA256(StringFile("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"))<>K8EInputSHA then
    Error("K8E source input SHA drift");
  fi;
  g9:=K8EMakeGn(9); if Size(g9.G)<>2916 then Error("K8E G9 order drift"); fi;
  pdata:=K8EBuildPSL28(); P:=pdata.P;
  if DerivedSubgroup(P)<>P then Error("K8E P is not perfect"); fi;
  pmult:=AbelianInvariantsMultiplier(P); cover:=EpimorphismSchurCover(P);
  if cover=fail then Error("K8E Schur cover API failed"); fi;
  pkernel:=Kernel(cover);
  rows:=[]; groupRows:=[];
  phom:=[];
  for i in [1..Length(K8ELabels)] do
    info:=K8EGroupByLabel(K8ELabels[i]);
    if Length(info.auts)<>K8EAutExpected[i] or Size(info.Out)<>K8EOutExpected[i] then
      Error("K8E Aut/Out count drift for ",K8ELabels[i]); fi;
    pairs:=K8EHomPairs(g9.G,[g9.x,g9.y],info.Out);
    reps:=K8EOrbitReps(info.Out,pairs);
    stat:=rec(all:=true,minimum:=0,distribution:=[]);
    if K8ELabels[i]="C2^3" then stat:=K8EInvariantLineStats(info,pairs); fi;
    Add(groupRows,Concatenation("{\"h_index\":",String(i-1),
      ",\"label\":",K8EString(K8ELabels[i]),
      ",\"smallgroup_id\":",String(K8EGroupIds[i]),
      ",\"table_sha256\":",K8EString(K8ETableSHA[i]),
      ",\"automorphism_count\":",String(Length(info.auts)),
      ",\"outer_order\":",String(Size(info.Out)),
      ",\"hom_count\":",String(Length(pairs)),
      ",\"hom_pairs\":",K8EPairList(pairs),
      ",\"orbit_representatives\":",K8EPairList(reps),
      ",\"all_hom_actions_have_invariant_line\":",K8EBool(stat.all),
      ",\"invariant_line_minimum\":",String(stat.minimum),"}"));
    if K8ELabels[i]="C8" then Add(phom,["C4",4,"C2"]);
    elif K8ELabels[i] in ["C4xC2","C2^3","D8","Q8"] then Add(phom,["C2",2,"C2^2"]); fi;
  od;
  ## The simple-order proof is the authoritative P -> Out(H) statement:
  ## a nontrivial map from simple P would inject into Out(H), impossible
  ## because every recorded outer group has order below 504.
  phomCount:=1;
  h2:=K8EH2C2(g9.G,[g9.x,g9.y]);
  redJson:=K8EJoin([
    "{\"label\":\"C8\",\"J\":\"C4\",\"J_order\":4,\"quotient\":\"C2\",\"J_status\":\"characteristic\"}",
    "{\"label\":\"C4xC2\",\"J\":\"2H\",\"J_order\":2,\"quotient\":\"C2^2\",\"J_status\":\"characteristic\"}",
    "{\"label\":\"C2^3\",\"J\":\"invariant_line\",\"J_order\":2,\"quotient\":\"C2^2\",\"J_status\":\"G9_invariant_to_be_checked\"}",
    "{\"label\":\"D8\",\"J\":\"Z(H)\",\"J_order\":2,\"quotient\":\"C2^2\",\"J_status\":\"characteristic\"}",
    "{\"label\":\"Q8\",\"J\":\"Z(H)\",\"J_order\":2,\"quotient\":\"C2^2\",\"J_status\":\"characteristic\"}"
  ],",");
  if h2.status="ENUMERATED" then
    h2json:=Concatenation("{\"status\":\"ENUMERATED\",\"dimension\":",String(h2.dimension),
      ",\"class_count\":",String(h2.class_count),",\"classes\":[",K8EJoin(h2.classes,","),"]}");
  else h2json:=Concatenation("{\"status\":\"UNAVAILABLE\",\"reason\":",K8EString(h2.reason),"}"); fi;
  source:=rec(path:="search/certs/d972_b4_p2_magnus_input_v2_20260816.json",sha256:=K8EInputSHA,
    relator_count:=158,target_count:=972,target_key_order_sha256:=K8ETargetSHA);
  rowsJson:=K8EJoin(groupRows,",");
  K8EEmit(Concatenation("{\"schema\":",K8EString(K8EPreSchema),
    ",\"k\":8,\"avoids_k_le_7\":true,\"source\":{\"path\":",K8EString(source.path),
    ",\"sha256\":",K8EString(source.sha256),",\"relator_count\":158,\"target_count\":972,
     ",\"target_key_order_sha256\":",K8EString(source.target_key_order_sha256),"}",
    ",\"g9_order\":2916,\"p_order\":504,\"p_simple\":true,\"p_perfect\":true",
    ",\"p_multiplier\":",K8EIntList(pmult),",\"p_2_primary_multiplier\":",K8EIntList(Filtered(pmult,m->m mod 2=0)),
    ",\"p_schur_cover_order\":",String(Size(Source(cover))),
    ",\"p_schur_cover_kernel_order\":",String(Size(pkernel)),
    ",\"p_outer_hom_count\":1,\"p_outer_action_proof\":\"simple P and |Out(H)|<504 for all five H\"",
    ",\"groups\":[",rowsJson,"]",
    ",\"reduction_table\":[",redJson,"]",
    ",\"h2_c2\":",h2json,
    ",\"full_H8_extension_classes\":\"DEFERRED_TO_TYPED_TOWER\"",
    ",\"terminal_policy\":{\"zero_fibre_only_A\":true,\"finite_allpass_not_B\":true,\"outside_binding_required\":true}}"));
end;;

K8ELoadWorkerAndBridge := function()
  local cellPath,cellRaw,workerRaw,marker,pos,tmp,out,workerOut,raw,obj,payload;
  if not IsBound(K8E_CELL_G) or not IsString(K8E_CELL_G) then Error("K8E_CELL_G required"); fi;
  cellPath:=K8E_CELL_G; cellRaw:=StringFile(cellPath);
  if cellRaw=fail or PositionSublist(cellRaw,"D972_TASK")=fail then Error("cell lacks D972_TASK"); fi;
  if not IsBound(K8E_OUTPUT) then Error("K8E_OUTPUT required"); fi;
  Read(cellPath);
  if not IsBound(K8E_OUTSIDE_LABEL) or not IsString(K8E_OUTSIDE_LABEL) or
     not IsBound(K8E_OUTSIDE_NON_ARITHMETIC) or K8E_OUTSIDE_NON_ARITHMETIC<>true then
    Error("cell lacks independently supplied outside binding");
  fi;
  out:=K8E_OUTPUT;
  workerOut:=Concatenation(out,".worker.json");
  K8ERealGetEnv:=GetEnv;;
  GetEnv:=function(name)
    if name="D972_MODE" or name="D972_WORKER_MODE" then return "shadow-fiber"; fi;
    if name="D972_TASK_G" or name="D972_TASK" then return cellPath; fi;
    if name="D972_OUT" or name="D972_WORKER_OUTPUT" then return workerOut; fi;
    return K8ERealGetEnv(name);
  end;;
  workerRaw:=StringFile("search/d972_dovetail_worker_v2.g");
  marker:="D972V2Dispatch();\nQUIT;"; pos:=PositionSublist(workerRaw,marker);
  if pos=fail then Error("worker v2 dispatch boundary drift"); fi;
  tmp:=Filename(DirectoryTemporary(),"d972_k8_extension_worker_library.g");
  FileString(tmp,workerRaw{[1..pos-1]}); Read(tmp);
  D972ShadowFiberMode();
  raw:=StringFile(workerOut); if raw=fail then Error("worker fibre output missing"); fi;
  if LoadPackage("json")<>true then Error("json package required for bridge envelope"); fi;
  obj:=JsonStringToGap(raw); if IsBound(obj.payload) then payload:=obj.payload; else payload:=obj; fi;
  if not IsBound(payload.target_count) or not IsBound(payload.exact_972_fibers) then
    Error("worker output lacks exact fibre fields");
  fi;
  K8EEmit(Concatenation(
    "{\"schema\":",K8EString(K8EFibreSchema),
    ",\"worker_artifact\":",K8EString(workerOut),
    ",\"target_count\":",String(payload.target_count),
    ",\"target_key_count\":",String(payload.target_key_count),
    ",\"target_key_order_sha256\":",K8EString(payload.target_key_order_sha256),
    ",\"exact_972_fibers\":",K8EBool(payload.exact_972_fibers),
    ",\"isolated\":",K8EBool(payload.isolated),
    ",\"all_shadows_settled\":",K8EBool(payload.all_shadows_settled),
    ",\"zero_count\":",String(payload.zero_count),
    ",\"outside_binding\":{\"outside_label\":",K8EString(K8E_OUTSIDE_LABEL),
      ",\"non_arithmetic\":true,\"source\":\"external-ledger\"}",
    ",\"producer_checker_agree\":false,\"final_postcheck_sealed\":false}"));
end;;

if K8EMode="preflight" then
  K8EPreflight();
elif K8EMode="bridge" then
  K8ELoadWorkerAndBridge();
else
  Error("K8E_MODE must be preflight or bridge");
fi;
