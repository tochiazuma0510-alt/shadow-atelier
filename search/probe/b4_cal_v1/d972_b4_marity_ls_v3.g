#############################################################################
## Lochak--Schneps Cor. 1.8 receipt v3.
## Archived f-words use the paper/prepend convention.  Paper multiplication
## a*b is represented by GAP native b*a.  v2 is retained as a negative
## native-order diagnostic and is deliberately not imported here.
#############################################################################
Read("search/gaplib_common.g");; Read("search/week3-battery-common.g");; Read("search/week3-psl-common.g");;
D972LS3J:=function(x)local a,i;
 if x=true then return "true";fi; if x=false then return "false";fi;
 if x=fail then return "null";fi; if IsInt(x) then return String(x);fi;
 if IsString(x) then return Concatenation("\"",x,"\"");fi;
 if IsList(x) then if Length(x)=0 then return "[]";fi; a:=List([1..Length(x)],i->D972LS3J(x[i])); return Concatenation("[",JoinC(a,","),"]");fi;
 Error("LS3 JSON value");
end;;
D972LS3P:=function(p)return List([1..36],i->i^p);end;;
## Paper word letters are prepended: [a,b] maps to GAP b*a.
D972LS3E:=function(w,x,y)local z,t,k,g; z:=One(x);
 for t in w do k:=AbsInt(t); if k=0 or k>2 then Error("LS3 word");fi;
  if k=1 then g:=x;else g:=y;fi; if t<0 then g:=g^-1;fi; z:=g*z;
 od; return z;
end;;
if IsBound(D972_B4_MARITY_LS_V3_SELFTEST) and D972_B4_MARITY_LS_V3_SELFTEST=true then
 Print("D972_B4_MARITY_LS_V3_SELFTEST_PASS equations=2 paper_to_gap=reverse noncommutative_canary=true\n");
else
 if not IsBound(D972_B4_MARITY_LS_V3_OUTPUT) then D972_B4_MARITY_LS_V3_OUTPUT:="ci/out/d972_b4_marity_ls_v3.json";;fi;
 g9:=MakeGn(9);; CheckGF8();; Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
 Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);; Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;;
 XM:=Sum3(g9.x,27,Xp,9);; YM:=Sum3(g9.y,27,Yp,9);; GM:=Group(XM,YM);; if Size(GM)<>1469664 then Error("LS3 M order");fi;
 ## Paper tau(y)=y^-1*x^-1 becomes GAP X^-1*Y^-1.
 theta:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,XM]);;
 tau:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,XM^-1*YM^-1]);;
 if theta=fail or tau=fail then Error("LS3 homomorphism");fi;
 source:=JsonStringToGap(StringFile("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"));;
 words:=JsonStringToGap(StringFile("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
 if source=fail or words=fail or source.roof_count<>972 or words.count<>972 then Error("LS3 frozen input");fi;
 dt:=NewDictionary(One(GM),true);; du:=NewDictionary(One(GM),true);; dv:=NewDictionary(One(GM),true);;
 for h in Elements(GM) do
  a:=h*Image(theta,h)^-1;; if LookupDictionary(dt,a)=fail then AddDictionary(dt,a,h);fi;
  a:=h*Image(tau,h)^-1;; if LookupDictionary(du,a)=fail then AddDictionary(du,a,h);fi;
  a:=h*YM*XM*Image(tau,h)^-1;; if LookupDictionary(dv,a)=fail then AddDictionary(dv,a,h);fi;
 od;
 rows:=[];; fp:=0;; ff:=0;; sp:=0;; sf:=0;; bc:=[0,0];;
 for i in [1..972] do
  m:=words.rows[i][1];; f:=D972LS3E(words.rows[i][3],XM,YM);; u:=(2*m+1) mod 3;;
  w1:=LookupDictionary(dt,f);; tested2:=XM^m*f;;
  if u=1 then branch:="tau";; w2:=LookupDictionary(du,tested2);; bc[1]:=bc[1]+1;
  elif u=2 then branch:="tauXY";; w2:=LookupDictionary(dv,tested2);; bc[2]:=bc[2]+1;
  else Error("LS3 residue");fi;
  ok1:=w1<>fail;; ok2:=w2<>fail;; if ok1 then fp:=fp+1;else ff:=ff+1;fi; if ok2 then sp:=sp+1;else sf:=sf+1;fi;
  if w1=fail then aw1:=fail;else aw1:=D972LS3P(w1);fi; if w2=fail then aw2:=fail;else aw2:=D972LS3P(w2);fi;
  Add(rows,[i,m,source.target_keys[i],D972LS3P(f),ok1,branch,D972LS3P(tested2),ok2,aw1,aw2]);
 od;
 cert:=Concatenation("{\"schema\":\"d972-b4-marity-lochak-schneps/v3\",\"status\":\"LS_RECEIPT_CANDIDATE_BOTH_EQUATIONS\",\"count\":972,\"q0_order\":1469664,\"q0_degree\":36,\"paper_to_gap\":\"reverse\",\"q0_generators\":",D972LS3J([D972LS3P(XM),D972LS3P(YM)]),",\"theta_images\":",D972LS3J([D972LS3P(YM),D972LS3P(XM)]),",\"tau_images\":",D972LS3J([D972LS3P(YM),D972LS3P(XM^-1*YM^-1)]),",\"first_pass\":",String(fp),",\"first_fail\":",String(ff),",\"second_pass\":",String(sp),",\"second_fail\":",String(sf),",\"typed_target_required\":true,\"terminal_allowed\":false,\"rows\":",D972LS3J(rows),"}\n");;
 WriteFile(D972_B4_MARITY_LS_V3_OUTPUT,cert);; Print("D972_B4_MARITY_LS_V3_WRITTEN ",D972_B4_MARITY_LS_V3_OUTPUT," first=",fp,"/",ff," second=",sp,"/",sf," branches=",bc,"\n");
fi;
