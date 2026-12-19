#############################################################################
## D972 k=9 relative C3 cohomology lane, v1
##
## GHA-only companion to d972_b4_k9_relative_c3_v3.g.  It reuses the
## authenticated D972BuildBase(false) construction (Q=B3/M), computes the
## complete Hom(Q,Aut(C3)) action list from AbelianInvariants(Q), and sends
## the two resulting one-dimensional F3 modules through a factor/LHS lane.
##
## This file deliberately does NOT enumerate raw C3^158 kernels and does not
## feed the 8.8M group to pc-group APIs.  H^1/H^2 of G9 and PSL2(8), followed
## by the small S3 quotient, are measured; the full-Q conclusion is admitted
## only when the low-degree LHS hypotheses pass.  It also does not call
## TwoCocycles/marked-lift orbit enumeration: dimensions are an inventory,
## not representatives or a B3 realization theorem.  Those fields remain
## STOP/UNKNOWN in the receipt.  No local GAP run.
##
## Environment:
##   D972_K9_COHOMOLOGY_OUTPUT  output JSON path
##   D972_K9_COHOMOLOGY_HAP     set to 1 to request optional HAP cross-check
#############################################################################

if not IsBound(GetEnv) then GetEnv:=name->fail; fi;;
Read("search/probe/wac_v1/gap_output_prelude.g");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

K9CohOut:=GetEnv("D972_K9_COHOMOLOGY_OUTPUT");;
if K9CohOut=fail or K9CohOut="" then
  K9CohOut:="ci/out/d972_b4_k9_relative_c3_cohomology_v1.json";
fi;;
K9CohHap:=GetEnv("D972_K9_COHOMOLOGY_HAP");;

## Load only the worker definitions; do not enter its mode dispatcher.
K9WorkerSource:=StringFile("search/d972_dovetail_worker_v1.g");;
K9WorkerCut:=PositionSublist(K9WorkerSource,
  "\nif D972Mode = \"selftest\" then");;
if K9WorkerSource=fail or K9WorkerCut=fail then
  Error("k9 cohomology: worker definition boundary drift");
fi;;
K9WorkerTmp:=Filename(DirectoryTemporary(),"d972_k9_cohom_worker_defs.g");;
FileString(K9WorkerTmp,K9WorkerSource{[1..K9WorkerCut-1]});;
Read(K9WorkerTmp);;

K9CohJson:=function(x)
  local a,i;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    a:=List([1..Length(x)],i->K9CohJson(x[i]));;
    return Concatenation("[",D972Join(a,","),"]");
  fi;
  Error("k9 cohomology JSON drift");
end;;

## Build exact Q and certify the action universe.  For an abelian invariant
## factor C_n, Hom(C_n,C2) contributes gcd(n,2) choices.
B:=D972BuildBase(false);;
Q:=B.q;; s1:=B.s1;; s2:=B.s2;;
if B.q_size<>8817984 or B.pure_size<>1469664 or
   B.epsilon_kernel_size<>1469664 then
  Error("k9 cohomology: D972 base order drift");
fi;;
S3quot:=Group((1,2),(2,3));;
eps:=GroupHomomorphismByImages(Q,S3quot,[s1,s2],[(1,2),(2,3)]);;
if eps=fail then Error("k9 cohomology: Q->S3 map drift"); fi;;
Q0:=Kernel(eps);;
if Size(Q0)<>1469664 or Size(Group(s1^2,s2^2))<>1469664 then
  Error("k9 cohomology: Q0/S3 split model drift");
fi;;
ab:=AbelianInvariants(Q);;
homCount:=Product(List(ab,n->Gcd(n,2)));;
if homCount<>2 then
  Error("k9 cohomology: Hom(Q,C2) is not the preregistered two-action universe");
fi;;

if LoadPackage("cohomolo")<>true then
  out:=Concatenation(
    "{\"schema\":\"d972-b4-k9-relative-c3-cohomology/v1\",",
    "\"status\":\"BLOCKED_COHOMOLO_UNAVAILABLE\",",
    "\"Q_order\":8817984,\"Q0_order\":1469664,",
    "\"Q0_model\":\"G9_x_PSL2_8\",\"LHS_quotient\":\"S3\",",
    "\"Q_abelian_invariants\":",K9CohJson(ab),",
    "\"Hom_Q_AutC3_count\":2,",
    "\"module_actions\":[\"trivial\",\"parity\"],",
    "\"h1_h2\":null,",
    "\"extension_class_representatives\":\"STOP\",",
    "\"marked_lift_orbits\":\"STOP\",",
    "\"terminal\":false}");;
  WriteFile(K9CohOut,Concatenation(out,"\n"));;
else
  F3:=GF(3);;
  triv:=IdentityMat(1,F3);;
  sign:=[[-One(F3)]];;
  g9gens:=GeneratorsOfGroup(B.k9.G);;
  p8gens:=GeneratorsOfGroup(B.psl4);;
  if Length(g9gens)<>2 or Length(p8gens)<>2 then
    Error("k9 cohomology: factor marking generator drift");
  fi;;
  ## Both Q0 factors act trivially on either Aut(C3)-module because every
  ## action Q->C2 factors through epsilon:Q->S3.
  chrG9t:=CHR(B.k9.G,3,F3,[triv,triv]);;
  chrG9s:=CHR(B.k9.G,3,F3,[triv,triv]);;
  chrP8t:=CHR(B.psl4,3,F3,[triv,triv]);;
  chrP8s:=CHR(B.psl4,3,F3,[triv,triv]);;
  g9h1:=FirstCohomologyDimension(chrG9t);;
  g9h2:=SecondCohomologyDimension(chrG9t);;
  p8h1:=FirstCohomologyDimension(chrP8t);;
  p8h2:=SecondCohomologyDimension(chrP8t);;
  s3gens:=[(1,2),(2,3)];; S3:=S3quot;;;
  chrS3t:=CHR(S3,3,F3,[triv,triv]);;
  chrS3s:=CHR(S3,3,F3,[sign,sign]);;
  s3h1t:=FirstCohomologyDimension(chrS3t);;
  s3h2t:=SecondCohomologyDimension(chrS3t);;
  s3h1s:=FirstCohomologyDimension(chrS3s);;
  s3h2s:=SecondCohomologyDimension(chrS3s);;
  lhsPass:=g9h1=0 and g9h2=0 and p8h1=0 and p8h2=0;;
  hapStatus:="NOT_REQUESTED";; hapValue:=fail;;
  if K9CohHap="1" then
    if LoadPackage("hap")=true then
      s3pc:=Image(IsomorphismPcGroup(S3));;
      hapValue:=String(GroupCohomology(s3pc,2,3));;
      hapStatus:="REQUESTED";
    else hapStatus:="UNAVAILABLE"; fi;
  fi;;
  if lhsPass then
    fullStatus:="LHS_REDUCTION_PASS_DIMENSIONS_ONLY";
    fullH1H2:=Concatenation("{\"trivial\":[",String(s3h1t),",",String(s3h2t),"],\"parity\":[",String(s3h1s),",",String(s3h2s),"]}");
  else
    fullStatus:="STOP_LHS_FACTOR_H1_H2_NOT_ZERO";; fullH1H2:="null";
  fi;;
  out:=Concatenation(
    "{\"schema\":\"d972-b4-k9-relative-c3-cohomology/v1\",",
    "\"status\":\"",fullStatus,"\",",
    "\"Q_order\":8817984,\"Q0_order\":1469664,",
    "\"Q0_model\":\"G9_x_PSL2_8\",\"LHS_quotient\":\"S3\",",
    "\"Q_abelian_invariants\":",K9CohJson(ab),",
    "\"Hom_Q_AutC3_count\":2,",
    "\"module_actions\":[\"trivial\",\"parity\"],",
    "\"factor_h1_h2\":{\"G9\":[",String(g9h1),",",String(g9h2),"],\"PSL2_8\":[",String(p8h1),",",String(p8h2),"]},",
    "\"S3_h1_h2\":{\"trivial\":[",String(s3h1t),",",String(s3h2t),"],\"parity\":[",String(s3h1s),",",String(s3h2s),"]},",
    "\"lhs_factor_vanishing\":",K9CohJson(lhsPass),",\"h1_h2\":",fullH1H2,",
    "\"hap_crosscheck_status\":",K9CohJson(hapStatus),",
    "\"hap_value\":",K9CohJson(hapValue),",
    "\"extension_class_representatives\":\"STOP_NOT_ENUMERATED\",",
    "\"marked_lift_orbits\":\"STOP_NOT_ENUMERATED\",",
    "\"raw_C3_power_enumeration\":false,\"terminal\":false,",
    "\"reason\":\"H1/H2 dimensions do not provide cocycle representatives or marked B3 lift orbits\"}");;
  WriteFile(K9CohOut,Concatenation(out,"\n"));;
fi;;
Print("D972_B4_K9_RELATIVE_C3_COHOMOLOGY_WRITTEN ",K9CohOut,"\n");
