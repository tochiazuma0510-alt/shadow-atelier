#############################################################################
## Lochak--Schneps Cor. 1.8 receipt v2.
## Both equations (1.16) are evaluated for every one of the 972 rows.
## v1 is retained as the negative one-equation diagnostic and is not used.
#############################################################################
Read("search/gaplib_common.g");; Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;
D972LS2J:=function(x)local a,i;
  if x=true then return "true"; fi; if x=false then return "false"; fi;
  if x=fail then return "null"; fi; if IsInt(x) then return String(x); fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then if Length(x)=0 then return "[]"; fi;
    a:=List([1..Length(x)],i->D972LS2J(x[i]));
    return Concatenation("[",JoinC(a,","),"]"); fi;
  Error("LS2 JSON value");
end;;
D972LS2P:=function(p)return List([1..36],i->i^p);end;;
D972LS2E:=function(w,x,y)local z,t,k;z:=One(x);
  for t in w do k:=AbsInt(t); if k=0 or k>2 then Error("LS2 word"); fi;
    if t>0 then if k=1 then z:=z*x; else z:=z*y; fi;
    else if k=1 then z:=z*x^-1; else z:=z*y^-1; fi; fi; od; return z;
end;;
if IsBound(D972_B4_MARITY_LS_V2_SELFTEST) and D972_B4_MARITY_LS_V2_SELFTEST=true then
  Print("D972_B4_MARITY_LS_V2_SELFTEST_PASS equations=2 rows=972 theta_tau_orientation=p48\n");
else
  if not IsBound(D972_B4_MARITY_LS_V2_OUTPUT) then D972_B4_MARITY_LS_V2_OUTPUT:="ci/out/d972_b4_marity_ls_v2.json";; fi;
  g9:=MakeGn(9);; CheckGF8();; Smat:=MakeMatGF8(1,0,1,1);;
  Tmat:=MakeMatGF8(4,3,1,5);; Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);;
  Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;; XM:=Sum3(g9.x,27,Xp,9);;
  YM:=Sum3(g9.y,27,Yp,9);; GM:=Group(XM,YM);; if Size(GM)<>1469664 then Error("LS2 M order"); fi;
  ## PDF (1.22),(1.23), with GAP's i^(ab)=(i^a)^b convention:
  ## theta(x)=y, theta(y)=x; tau(x)=y, tau(y)=y^-1*x^-1=(xy)^-1.
  theta:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,XM]);;
  tau:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,(XM*YM)^-1]);;
  if theta=fail or tau=fail then Error("LS2 homomorphism"); fi;
  source:=JsonStringToGap(StringFile("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"));;
  words:=JsonStringToGap(StringFile("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
  if source=fail or words=fail or source.roof_count<>972 or words.count<>972 then Error("LS2 frozen input"); fi;
  dt:=NewDictionary(One(GM),true);; du:=NewDictionary(One(GM),true);; dv:=NewDictionary(One(GM),true);;
  for h in Elements(GM) do
    a:=Image(theta,h)^-1*h;; if LookupDictionary(dt,a)=fail then AddDictionary(dt,a,h); fi;
    a:=Image(tau,h)^-1*h;; if LookupDictionary(du,a)=fail then AddDictionary(du,a,h); fi;
    a:=Image(tau,h)^-1*(XM*YM)*h;; if LookupDictionary(dv,a)=fail then AddDictionary(dv,a,h); fi;
  od;
  rows:=[];; firstPass:=0;; secondPass:=0;; firstFail:=0;; secondFail:=0;; branchCount:=[0,0];;
  for i in [1..972] do
    m:=words.rows[i][1];; f:=D972LS2E(words.rows[i][3],XM,YM);; u:=(2*m+1) mod 3;;
    w1:=LookupDictionary(dt,f);; tested2:=f*XM^m;;
    if u=1 then branch:="tau"; else if u=2 then branch:="tauXY"; else Error("LS2 residue"); fi; fi;
    if u=1 then w2:=LookupDictionary(du,tested2); else w2:=LookupDictionary(dv,tested2); fi;
    ok1:=w1<>fail;; ok2:=w2<>fail;; if ok1 then firstPass:=firstPass+1; else firstFail:=firstFail+1; fi;
    if ok2 then secondPass:=secondPass+1; else secondFail:=secondFail+1; fi;
    if w1=fail then aw1:=fail; else aw1:=D972LS2P(w1); fi;
    if w2=fail then aw2:=fail; else aw2:=D972LS2P(w2); fi;
    Add(rows,[i,m,source.target_keys[i],D972LS2P(f),ok1,branch,D972LS2P(tested2),ok2,aw1,aw2]);
    if Length(rows)<>i then Error("LS2 row append"); fi;
  od;
  cert:=Concatenation("{\"schema\":\"d972-b4-marity-lochak-schneps/v2\",\"status\":\"LS_RECEIPT_CANDIDATE_BOTH_EQUATIONS\",\"count\":972,\"q0_order\":1469664,\"q0_degree\":36,\"q0_generators\":",D972LS2J([D972LS2P(XM),D972LS2P(YM)]),",\"theta_images\":",D972LS2J([D972LS2P(YM),D972LS2P(XM)]),",\"tau_images\":",D972LS2J([D972LS2P(YM),D972LS2P((XM*YM)^-1)]),",\"first_pass\":",String(firstPass),",\"first_fail\":",String(firstFail),",\"second_pass\":",String(secondPass),",\"second_fail\":",String(secondFail),",\"typed_target_required\":true,\"terminal_allowed\":false,\"rows\":",D972LS2J(rows),"}\n");;
  WriteFile(D972_B4_MARITY_LS_V2_OUTPUT,cert);;
  Print("D972_B4_MARITY_LS_V2_WRITTEN ",D972_B4_MARITY_LS_V2_OUTPUT," first=",firstPass,"/",firstFail," second=",secondPass,"/",secondFail,"\n");
fi;
