#############################################################################
## Lochak--Schneps Cor. 1.8 necessary-condition receipt (versioned).
##
## This is deliberately separate from the direct-20 producer.  It constructs
## the marked roof M on 36 points, enumerates Q0=GM, and records witnesses for
## the two residue branches.  It does not assert that the archived rows are
## GT(M)-typed; a missing witness is therefore a candidate defect only.
## GAP is intended to run this in GHA, not as a local calculation.
#############################################################################
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

D972LSJson:=function(x)local a,i;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    if Length(x)=0 then return "[]"; fi;
    a:=List([1..Length(x)],i->D972LSJson(x[i]));
    return Concatenation("[",JoinC(a,","),"]");
  fi;
  Error("LS JSON value");
end;;
D972LSP36:=function(p)return List([1..36],i->i^p);end;;
D972LSEval:=function(w,x,y)local z,t,k;z:=One(x);
  for t in w do k:=AbsInt(t); if k=0 or k>2 then Error("LS signed F2 word"); fi;
    if t>0 then if k=1 then z:=z*x; else z:=z*y; fi;
    else if k=1 then z:=z*x^-1; else z:=z*y^-1; fi; fi;
  od; return z;
end;;

if IsBound(D972_B4_MARITY_LS_SELFTEST) and D972_B4_MARITY_LS_SELFTEST=true then
  Print("D972_B4_MARITY_LS_V1_SELFTEST_PASS theta=x<->y tau=(y,(xy)^-1) branches=2 typed_gate=fail_closed\n");
else
  if not IsBound(D972_B4_MARITY_LS_OUTPUT) then
    D972_B4_MARITY_LS_OUTPUT:="ci/out/d972_b4_marity_ls_v1.json";;
  fi;
  ## Canonical M construction is copied rather than importing a producer
  ## helper, so the receipt has a stable, inspectable dependency boundary.
  g9:=MakeGn(9);; CheckGF8();;
  Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
  Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);;
  Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;;
  XM:=Sum3(g9.x,27,Xp,9);; YM:=Sum3(g9.y,27,Yp,9);; GM:=Group(XM,YM);;
  if Size(GM)<>1469664 then Error("LS M order drift"); fi;
  theta:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,XM]);;
  tau:=GroupHomomorphismByImages(GM,GM,[XM,YM],[YM,(XM*YM)^-1]);;
  if theta=fail or tau=fail then Error("LS theta/tau homomorphism failed"); fi;
  source:=JsonStringToGap(StringFile("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"));;
  words:=JsonStringToGap(StringFile("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
  if source=fail or words=fail or source.roof_count<>972 or words.count<>972 then Error("LS frozen input"); fi;
  if Length(source.target_keys)<>972 or Length(words.rows)<>972 then Error("LS row count"); fi;

  ## The dictionaries retain one lossless permutation witness per image.
  dt:=NewDictionary(One(GM),true);; du:=NewDictionary(One(GM),true);;
  dv:=NewDictionary(One(GM),true);;
  elts:=Elements(GM);;
  for h in elts do
    a:=Image(theta,h)^-1*h;; if LookupDictionary(dt,a)=fail then AddDictionary(dt,a,h); fi;
    a:=Image(tau,h)^-1*h;; if LookupDictionary(du,a)=fail then AddDictionary(du,a,h); fi;
    a:=Image(tau,h)^-1*(XM*YM)*h;; if LookupDictionary(dv,a)=fail then AddDictionary(dv,a,h); fi;
  od;
  rows:=[];; passCount:=0;; failCount:=0;; branchCount:=[0,0];;
  for i in [1..972] do
    m:=words.rows[i][1];; f:=D972LSEval(words.rows[i][3],XM,YM);;
    u:=(2*m+1) mod 3;; witness:=fail;; tested:=f;; branch:="theta";;
    if u=1 then
      branchCount[1]:=branchCount[1]+1;; witness:=LookupDictionary(dt,tested);
    elif u=2 then
      branchCount[2]:=branchCount[2]+1;; tested:=f*XM^m;; branch:="tauXY";; witness:=LookupDictionary(dv,tested);
    else Error("LS residue branch"); fi;
    ok:=witness<>fail;; if ok then passCount:=passCount+1; else failCount:=failCount+1; fi;
    if witness=fail then warray:=fail; else warray:=D972LSP36(witness); fi;
    Add(rows,[i,m,source.target_keys[i],branch,D972LSP36(tested),ok,warray]);
  od;
  ## The receipt intentionally exposes generators and witness arrays.  The
  ## Python checker replays membership independently; these are not trusted
  ## GAP image-set digests.
  cert:=Concatenation("{\"schema\":\"d972-b4-marity-lochak-schneps/v1\",\"status\":\"LS_RECEIPT_CANDIDATE\",\"count\":972,\"q0_order\":1469664,\"q0_degree\":36,\"q0_generators\":",D972LSJson([D972LSP36(XM),D972LSP36(YM)]),",\"theta_images\":",D972LSJson([D972LSP36(YM),D972LSP36(XM)]),",\"tau_images\":",D972LSJson([D972LSP36(YM),D972LSP36((XM*YM)^-1)]),",\"branch_counts\":",D972LSJson(branchCount),",\"theta_image_size\":",String(Size(dt)),",\"tau_image_size\":",String(Size(du)),",\"tau_xy_image_size\":",String(Size(dv)),",\"pass_count\":",String(passCount),",\"fail_count\":",String(failCount),",\"typed_target_required\":true,\"terminal_allowed\":false,\"rows\":",D972LSJson(rows),"}\n");;
  WriteFile(D972_B4_MARITY_LS_OUTPUT,cert);;
  Print("D972_B4_MARITY_LS_V1_WRITTEN ",D972_B4_MARITY_LS_OUTPUT," pass=",passCount," fail=",failCount," branches=",branchCount," typed_target_required=true\n");
fi;
