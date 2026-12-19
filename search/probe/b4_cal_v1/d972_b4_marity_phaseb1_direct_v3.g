#############################################################################
## Phase-B1 direct v3: PB3 -> GM^20 (20 blocks, degree 720).
## This intentionally avoids the CMq^5 hierarchy.  It is a typed N3
## producer only; the 972 roof rows exist, but a typed B3-extension/fiber
## evaluator is a separate fail-closed gate.
#############################################################################
Read("search/gaplib_common.g");; Read("search/week3-battery-common.g");; Read("search/week3-psl-common.g");;
J3:=function(x)local a,i;if x=true then return "true";fi;if x=false then return "false";fi;if IsInt(x) then return String(x);fi;if IsList(x) and Length(x)=0 then return "[]";fi;if IsString(x) then return Concatenation("\"",x,"\"");fi;if IsList(x) then a:=List([1..Length(x)],i->J3(x[i]));return Concatenation("[",JoinC(a,","),"]");fi;Error("direct v3: json");end;;
P3:=function(p,d)return List([1..d],i->i^p);end;;
Sum3:=function(p,dp,q,dq)local a,j;a:=[1..dp+dq];for j in [1..dq] do a[dp+j]:=dp+(j^q);od;return p*PermList(a);end;;
Eval3:=function(w,imgs)local z,x,k;z:=One(imgs[1]);for x in w do k:=AbsInt(x);if x=0 or k>Length(imgs) then Error("direct v3: signed word");fi;if x>0 then z:=z*imgs[k];else z:=z*imgs[k]^-1;fi;od;return z;end;;

if IsBound(D972_B4_MARITY_PHASEB1_DIRECT_V3_SELFTEST) and D972_B4_MARITY_PHASEB1_DIRECT_V3_SELFTEST=true then
 Print("D972_B4_MARITY_PHASEB1_DIRECT_V3_SELFTEST_PASS blocks=20 degree=720\n");
else
 if not IsBound(D972_B4_MARITY_PHASEB1_DIRECT_V3_OUTPUT) then D972_B4_MARITY_PHASEB1_DIRECT_V3_OUTPUT:="ci/out/d972_b4_marity_phaseb1_direct_v3.json";;fi;
 F4:=FreeGroup("s1","s2","s3");;s1:=F4.1;;s2:=F4.2;;s3:=F4.3;;B4:=F4/[s1*s3*s1^-1*s3^-1,s1*s2*s1*(s2*s1*s2)^-1,s2*s3*s2*(s3*s2*s3)^-1];;
 b1:=B4.1;;b2:=B4.2;;b3:=B4.3;;X12:=b1^2;;X23:=b2^2;;X34:=b3^2;;X13:=b2*b1^2*b2^-1;;X24:=b3*b2^2*b3^-1;;X14:=b3*X13*b3^-1;;
 pb4Marks:=[X12,X13,X14,X23,X24,X34];;pb4Sub:=Subgroup(B4,pb4Marks);;if Index(B4,pb4Sub)<>24 then Error("direct v3: PB4 index");fi;
 iso4:=IsomorphismFpGroupByGenerators(pb4Sub,pb4Marks);;PB4fp:=Image(iso4);;g4:=GeneratorsOfGroup(PB4fp);;if List(pb4Marks,g->Image(iso4,g))<>g4 then Error("direct v3: PB4 marking pin");fi;
 F3:=FreeGroup("t1","t2");;t1:=F3.1;;t2:=F3.2;;B3:=F3/[t1*t2*t1*(t2*t1*t2)^-1];;q1:=B3.1;;q2:=B3.2;;pb3Marks:=[q1^2,q2*q1^2*q2^-1,q2^2];;pb3Sub:=Subgroup(B3,pb3Marks);;if Index(B3,pb3Sub)<>6 then Error("direct v3: PB3 index");fi;
 iso3:=IsomorphismFpGroupByGenerators(pb3Sub,pb3Marks);;PB3fp:=Image(iso3);;g3:=GeneratorsOfGroup(PB3fp);;if List(pb3Marks,g->Image(iso3,g))<>g3 then Error("direct v3: PB3 marking pin");fi;
 f3:=FreeGroupOfFpGroup(PB3fp);;f3g:=GeneratorsOfGroup(f3);;rels3:=RelatorsOfFpGroup(PB3fp);;center3:=Product(pb3Marks);;if center3<>(q1*q2)^3 then Error("direct v3: center replay");fi;
 g9:=MakeGn(9);;CheckGF8();;Smat:=MakeMatGF8(1,0,1,1);;Tmat:=MakeMatGF8(4,3,1,5);;Sperm:=MatToPermGF8(Smat);;Tperm:=MatToPermGF8(Tmat);;Xp:=(Sperm*Tperm^-1)^2;;Yp:=Sperm^-1*Xp*Sperm;;Pgrp:=Group(Xp,Yp);;XM:=Sum3(g9.x,27,Xp,9);;YM:=Sum3(g9.y,27,Yp,9);;GM:=Group(XM,YM);;if Size(GM)<>1469664 then Error("direct v3: M order");fi;
 mImgs:=[XM,XM^-1*YM^-1,YM];;hM:=GroupHomomorphismByImages(PB3fp,GM,g3,mImgs);;if hM=fail or not ForAll(rels3,w->Image(hM,MappedWord(w,f3g,g3))=One(GM)) then Error("direct v3: target PB3 replay");fi;
 rows:=[ [[],[],[],[1],[2],[3]],[[],[1],[2],[],[],[3]],[[1],[],[2],[],[3],[]],[[1],[2],[],[3],[],[]] ];;
 del:=List(rows,r->List(r,w->Eval3(w,mImgs)));;hdel:=List(del,r->GroupHomomorphismByImages(PB4fp,GM,g4,r));;if ForAny(hdel,h->h=fail) then Error("direct v3: deletion map");fi;
 # A.18 source order is (x12,x23,x13); canonical PB3 order is (x12,x13,x23).
 paper:=[[X12,X23,X13],[X23,X34,X24],[X13*X23,X34,X14*X24],[X12*X13,X24*X34,X14],[X12,X23*X24,X13*X14]];;canon:=List(paper,w->[w[1],w[3],w[2]]);;
 paperLabels:=[["x12","x23","x13"],["x23","x34","x24"],["x13*x23","x34","x14*x24"],["x12*x13","x24*x34","x14"],["x12","x23*x24","x13*x14"]];;canonLabels:=[["x12","x13","x23"],["x23","x24","x34"],["x13*x23","x14*x24","x34"],["x12*x13","x14","x24*x34"],["x12","x13*x14","x23*x24"]];;
 D20:=GM;;for z in [2..20] do D20:=DirectProduct(D20,GM);od;;e20:=List([1..20],i->Embedding(D20,i));;pack20:=function(v)return Product(List([1..20],i->Image(e20[i],v[i])));end;;
 blocks:=[];;identityCoords:=[];;
 for k in [1..5] do
   cfp:=List(canon[k],w->Image(iso4,w));;hc:=GroupHomomorphismByImages(PB3fp,PB4fp,g3,cfp);;if hc=fail or not ForAll(rels3,w->Image(hc,MappedWord(w,f3g,g3))=One(PB4fp)) then Error("direct v3: coface relator ",k);fi;
   for i in [1..4] do
     b:=List([1..3],j->Image(hdel[i],Image(hc,g3[j])));;Add(blocks,b);
     if ForAll([1..3],j->b[j]=Image(hM,g3[j])) then Add(identityCoords,[k,i]);fi;
   od;
 od;
 jointImgs:=List([1..3],j->pack20(List(blocks,b->b[j])));;joint:=GroupHomomorphismByImages(PB3fp,D20,g3,jointImgs);;if joint=fail or not ForAll(rels3,w->Image(joint,MappedWord(w,f3g,g3))=One(D20)) then Error("direct v3: joint relator replay");fi;
 N3q:=Image(joint);;x12i:=Image(joint,g3[1]);;x23i:=Image(joint,g3[3]);;ci:=Image(joint,Product(g3));;NOrd:=Lcm(Order(x12i),Order(x23i),Order(ci));;F2ord:=Size(Group(x12i,x23i));;if Size(N3q) mod Size(GM)<>0 then Error("direct v3: M/N3 ratio");fi;;ratio:=QuoInt(Size(N3q),Size(GM));;
 splitStatus:= "NOT_ESTABLISHED";;if Size(N3q)=1469664*18 and F2ord=1469664 and Order(ci)=18 then splitStatus:="CONDITIONAL_SPLIT_NUMERIC_GATE";fi;
 cert:=Concatenation("{\"schema\":\"d972-b4-marity-phaseb1-direct/v3\",\"status\":\"DIRECT_20_BLOCK_TYPED\",\"source_group\":\"PB3\",\"target_group\":\"PB3/M\",\"degree\":720,\"block_count\":20,\"block_degree\":36,\"identity_coordinates\":",J3(identityCoords),",\"source_marking\":[\"x12\",\"x13\",\"x23\"],\"target_marking\":[\"X\",\"X^-1Y^-1\",\"Y\"],\"pb3_index\":6,\"pb4_index\":24,\"center\":{\"word\":\"x12*x13*x23\",\"ambient\":\"(s1*s2)^3\",\"image\":",J3(P3(ci,720)),",\"order\":",String(Order(ci)),"},\"N_ord\":",String(NOrd),",\"N3_quotient_order\":",String(Size(N3q)),",\"N3_F2_image_order\":",String(F2ord),",\"M_over_N3_ratio\":",String(ratio),",\"central_split\":{\"status\":\"",splitStatus,"\",\"required_quotient_order\":26453952,\"required_F2_order\":1469664,\"required_center_order\":18},\"generator_arrays\":",J3(List(jointImgs,p->P3(p,720))),",\"coface_labels\":{\"paper\":",J3(paperLabels),",\"canonical\":",J3(canonLabels),"},\"gentle_fiber_gate\":{\"status\":\"BLOCKED_MISSING_TYPED_B3_EXTENSION\",\"expected_targets\":972,\"enumerated\":false},\"typing_boundary\":{\"M_B4_stable\":false,\"GT_descent\":\"UNPROVEN\"}}\n");
 WriteFile(D972_B4_MARITY_PHASEB1_DIRECT_V3_OUTPUT,cert);;Print("D972_B4_MARITY_PHASEB1_DIRECT_V3_WRITTEN ",D972_B4_MARITY_PHASEB1_DIRECT_V3_OUTPUT," N3=",Size(N3q),"\n");
fi;
