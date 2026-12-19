#############################################################################
## d972_r07_p2_p3_joint_literal_producer_v1.g
##
## Producer-only relation-complete CRT materialization for the fixed r07 row.
## It reads the frozen p=2 and p=3 public pc records, forms
##   d = w2^-1 w3,  w23 = w2 d^a,
## where a is the balanced CRT solution a=0 (mod ord(Phi2(d))) and
## a=1 (mod ord(Phi3(d))), and directly replays the same signed word in
## A, Q2, Q3, and all five literal A.18 coface contexts at both primes.
##
## This is a producer candidate only.  It performs no independent checking and
## makes no arithmetic, cofinal, or global promotion.
#############################################################################

if LoadPackage("json") <> true then
  Error("D972_R07_P23_V1: JSON package unavailable");
fi;;

P23OutPath :=
  "search/certs/d972_r07_p2_p3_joint_literal_receipt_v1_20260825.json";;
if IsBound(D972_R07_P23_OUTPUT) then P23OutPath:=D972_R07_P23_OUTPUT; fi;;

P23Pin := function(path, bytes, sha)
  local raw;
  raw:=StringFile(path);
  if raw=fail then Error("D972_R07_P23_V1: missing pin ",path); fi;
  if Length(raw)<>bytes or HexSHA256(raw)<>sha then
    Error("D972_R07_P23_V1: pin drift ",path," got_bytes=",Length(raw),
      " got_sha256=",HexSHA256(raw));
  fi;
  return rec(path:=path,bytes:=bytes,sha256:=sha,raw:=raw);
end;;

P23Join := function(xs, sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;

P23Json := function(x)
  local names,parts,key,t;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then
    t:=ReplacedString(x,"\\","\\\\");
    t:=ReplacedString(t,"\"","\\\"");
    t:=ReplacedString(t,"\n","\\n");
    t:=ReplacedString(t,"\r","\\r");
    return Concatenation("\"",t,"\"");
  fi;
  if IsList(x) then
    parts:=List(x,P23Json);
    return Concatenation("[",P23Join(parts,","),"]");
  fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x)); parts:=[];
    for key in names do
      Add(parts,Concatenation(P23Json(key),":",P23Json(x.(key))));
    od;
    return Concatenation("{",P23Join(parts,","),"}");
  fi;
  Error("D972_R07_P23_V1: unsupported JSON type");
end;;

P23InverseWord := w -> List(Reversed(w),x->-x);;
P23ReduceWord := function(w)
  local out,x;
  out:=[];
  for x in w do
    if not IsInt(x) or not x in [-2,-1,1,2] then
      Error("D972_R07_P23_V1: signed F2 alphabet drift");
    fi;
    if Length(out)>0 and out[Length(out)]=-x then
      Remove(out,Length(out));
    else
      Add(out,x);
    fi;
  od;
  return out;
end;;

P23PowerWord := function(w,n)
  local base,out,i;
  if n<0 then base:=P23InverseWord(w); n:=-n; else base:=w; fi;
  out:=[];
  for i in [1..n] do Append(out,base); od;
  return P23ReduceWord(out);
end;;

P23Substitute := function(w,images)
  local out,x,image;
  out:=[];
  for x in w do
    image:=images[AbsInt(x)];
    if x<0 then Append(out,P23InverseWord(image)); else Append(out,image); fi;
  od;
  return P23ReduceWord(out);
end;;
P23Theta := w -> P23Substitute(w,[[2],[1]]);;
P23Tau := w -> P23Substitute(w,[[2],[-1,-2]]);;

P23ExponentSums := function(w)
  return [Number(w,x->x=1)-Number(w,x->x=-1),
          Number(w,x->x=2)-Number(w,x->x=-2)];
end;;

P23Eval := function(w,images)
  local z,x;
  z:=One(images[1]);
  for x in w do
    if x>0 then z:=z*images[x]; else z:=z*images[-x]^-1; fi;
  od;
  return z;
end;;

P23Syllables := function(coords)
  local out,i;
  out:=[];
  for i in [1..Length(coords)] do
    if coords[i]<>0 then Add(out,i); Add(out,coords[i]); fi;
  od;
  return out;
end;;

P23CoordElt := function(gens,coords)
  local z,i;
  z:=One(gens[1]);
  for i in [1..Length(coords)] do
    if coords[i]<>0 then z:=z*gens[i]^coords[i]; fi;
  od;
  return z;
end;;

P23BuildPC := function(record,expectedPrime,expectedRank,expectedOrder,label)
  local n,orders,c,i,row,g,gens,marks,inverseMarks,unit;
  n:=record.pc_generator_count;
  orders:=record.relative_orders;
  if record.prime<>expectedPrime or n<>expectedRank or
     orders<>List([1..n],x->expectedPrime) or
     Int(record.order_decimal)<>expectedOrder or
     record.nilpotency_class<>3 then
    Error("D972_R07_P23_V1: public pc shape drift ",label);
  fi;
  if not IsBound(record.exponent) or
     (expectedPrime=2 and record.exponent<>4) or
     (expectedPrime=3 and record.exponent<>9) then
    Error("D972_R07_P23_V1: public exponent drift ",label);
  fi;
  if Length(record.pc_power_relations)<>n or
     Length(record.pc_conjugate_relations)<>n*(n-1)/2 or
     Length(record.pc_inverse_conjugate_relations)<>n*(n-1)/2 then
    Error("D972_R07_P23_V1: public relation coverage drift ",label);
  fi;
  c:=FromTheLeftCollector(n);
  for i in [1..n] do
    SetRelativeOrder(c,i,orders[i]);
    SetPower(c,i,P23Syllables(record.pc_power_relations[i]));
  od;
  for row in record.pc_conjugate_relations do
    SetConjugate(c,row.i,row.j,P23Syllables(row.coords));
  od;
  for row in record.pc_inverse_conjugate_relations do
    SetConjugate(c,row.i,-row.j,P23Syllables(row.coords));
  od;
  UpdatePolycyclicCollector(c);
  if IsConfluent(c)<>true then
    Error("D972_R07_P23_V1: nonconfluent public collector ",label);
  fi;
  g:=PcpGroupByCollectorNC(c); gens:=GeneratorsOfGroup(g);
  if Size(g)<>expectedOrder or NilpotencyClassOfGroup(g)<>3 then
    Error("D972_R07_P23_V1: reconstructed group drift ",label);
  fi;
  for i in [1..n] do
    unit:=List([1..n],x->0); unit[i]:=1;
    if Exponents(gens[i])<>unit then
      Error("D972_R07_P23_V1: defining basis drift ",label," index=",i);
    fi;
  od;
  marks:=List(record.marked_generators,
    r->P23CoordElt(gens,r.coords));
  inverseMarks:=List(record.marked_generators,
    r->P23CoordElt(gens,r.inverse_coords));
  for i in [1..Length(marks)] do
    if marks[i]^-1<>inverseMarks[i] then
      Error("D972_R07_P23_V1: marked inverse drift ",label," index=",i);
    fi;
  od;
  return rec(label:=label,group:=g,gens:=gens,marks:=marks,
    inverse_marks:=inverseMarks,rank:=n,order:=expectedOrder,
    exponent:=record.exponent,one:=One(g));
end;;

P23CofaceWords := [ [[4],[5],[6]], [[2,4],[3,5],[6]],
  [[1,2],[3],[5,6]], [[1],[2,3],[4,5]], [[1],[2],[4]] ];;

P23Contexts := function(q4)
  return List(P23CofaceWords,row->[
    P23Eval(row[1],q4.marks),P23Eval(row[3],q4.marks)]);
end;;

P23Phi := function(w,source,q4,contexts)
  return rec(source:=P23Eval(w,source.marks),
    cofaces:=List(contexts,c->P23Eval(w,c)));
end;;

P23PhiOrder := function(phi)
  return Lcm(Concatenation([Order(phi.source)],List(phi.cofaces,Order)));
end;;

P23PhiIdentity := function(phi,source,q4)
  return phi.source=source.one and
    ForAll(phi.cofaces,z->z=q4.one);
end;;

P23Coords := function(z,rank,label)
  local e;
  e:=Exponents(z);
  if e=fail or Length(e)<>rank then
    Error("D972_R07_P23_V1: coordinate failure ",label);
  fi;
  return List(e,Int);
end;;

P23EncodePhi := function(phi,source,q4)
  return rec(source_coords:=P23Coords(phi.source,source.rank,source.label),
    source_order:=Order(phi.source),
    coface_coords:=List(phi.cofaces,z->P23Coords(z,q4.rank,q4.label)),
    coface_orders:=List(phi.cofaces,Order),
    tuple_order:=P23PhiOrder(phi),
    identity:=P23PhiIdentity(phi,source,q4));
end;;

P23Dpap := function(phi,q4)
  local c,a,e,b,f,d;
  c:=phi.cofaces[1]; a:=phi.cofaces[2]; e:=phi.cofaces[3];
  b:=phi.cofaces[4]; f:=phi.cofaces[5];
  d:=f*e*c*b^-1*a^-1;
  return rec(native_factor_order:="F*E*C*B^-1*A^-1",
    coords:=P23Coords(d,q4.rank,q4.label),identity:=d=q4.one);
end;;

P23Dmul := function(left,right)
  local a,e,b,f;
  a:=left[1]; e:=left[2]; b:=right[1]; f:=right[2];
  if e=0 then return [(a+b) mod 36,(e+f) mod 2];
  else return [(a-b) mod 36,(e+f) mod 2]; fi;
end;;
P23Dinv := function(x)
  if x[2]=0 then return [(-x[1]) mod 36,0];
  else return [x[1] mod 36,1]; fi;
end;;
P23GOne := [[0,0],[0,0],[0,0]];;
P23GX := [[1,0],[0,1],[0,1]];;
P23GY := [[1,1],[1,0],[1,1]];;
P23Gmul := function(left,right)
  return List([1..3],i->P23Dmul(left[i],right[i]));
end;;
P23Ginv := x -> List(x,P23Dinv);;
P23GEval := function(w)
  local z,x,image;
  z:=P23GOne;
  for x in w do
    if AbsInt(x)=1 then image:=P23GX; else image:=P23GY; fi;
    if x<0 then image:=P23Ginv(image); fi;
    z:=P23Gmul(z,image);
  od;
  return z;
end;;
P23GKey := function(x)
  return (((x[1][1]*2+x[1][2])*72+(x[2][1]*2+x[2][2]))*72+
    (x[3][1]*2+x[3][2]))+1;
end;;
P23GClosureSize := function(generators)
  local steps,seen,queue,head,count,current,step,nxt,key;
  steps:=Concatenation(generators,List(generators,P23Ginv));
  seen:=List([1..72^3],x->false); queue:=[P23GOne];
  seen[P23GKey(P23GOne)]:=true; head:=1; count:=1;
  while head<=Length(queue) do
    current:=queue[head]; head:=head+1;
    for step in steps do
      nxt:=P23Gmul(current,step); key:=P23GKey(nxt);
      if not seen[key] then
        seen[key]:=true; Add(queue,nxt); count:=count+1;
      fi;
    od;
  od;
  return count;
end;;

P23PX := PermList([8,5,2,1,9,7,4,3,6]);;
P23PY := PermList([2,6,7,5,8,4,1,9,3]);;
P23POne := ();;
P23PEval := w -> P23Eval(w,[P23PX,P23PY]);;

P23Alpha := function(w)
  return rec(g36:=P23GEval(w),psl_one_line:=ListPerm(P23PEval(w),9));
end;;
P23AlphaIdentity := function(w)
  return P23GEval(w)=P23GOne and P23PEval(w)=P23POne;
end;;

P23P2CanaryPin:=P23Pin(
  "ci/pent159n_p2_v14_artifacts_32660080668/d972_pent_interleave_canary_p2_receipt_v14_20260824.json",
  234702,"2722e4acfd7087a613bdc63b15a8741c34c84480658682565e3b5af833f75ed5");;
P23P3CanaryPin:=P23Pin(
  "ci/pent159n_p3_v5_artifacts_32661138818/d972_pent_interleave_canary_p3_receipt_v5_20260824.json",
  5223102,"8838dbfecbb8f487265801de860c91207de56e4acf5e98088e6d9cd161390530");;
P23P2RowPin:=P23Pin(
  "ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_receipt_v5_20260824.json",
  218337,"a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1");;
P23P3RowPin:=P23Pin(
  "ci/row36_p3_outcome_artifacts_32675485659/d972_row36_pent_bridge_p3_receipt_v11_20260824.json",
  101121155,"138f6cc8915fd82acb9348b0149133f676ebd403c446f3387ec3de4f9fb52310");;
P23P2VerdictPin:=P23Pin(
  "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_derivation_v4_20260824.json",
  47365,"5d79230c88dded6532fecb1b37e544b1e1c5b654303630ed5398c063a416db69");;
P23P3VerdictPin:=P23Pin(
  "crosscheck/verdicts/d972_row36_bridge_crosscheck_p3_outcome_v3_20260824.json",
  18684,"1edd6e6c35dc75d390ec8b9395efe837c07cf80c2aecfc98ab460da881e35797");;
P23ProofPin:=P23Pin(
  "sol/proof_r07_p2_p3_relation_complete_crt_gluing_v55.md",
  6638,"750791b78a5f0c498afaae9164f45fb7cb7beaea99645a3ba5c93650320dc860");;

P23P2Canary:=JsonStringToGap(P23P2CanaryPin.raw);;
P23P3Canary:=JsonStringToGap(P23P3CanaryPin.raw);;
if P23P2Canary.status<>
   "MEASURED_P2_LITERAL_A18_IDENTITY_SERIALIZATION_REPAIR_V14" or
   P23P3Canary.status<>
   "MEASURED_P3_LITERAL_A18_IDENTITY_SERIALIZATION_REPAIR_V5" then
  Error("D972_R07_P23_V1: canary status drift");
fi;

P23W2 := [1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-2,1,1,2,1,1,-2,
  1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1];;
P23W3 := [1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-2,
  1,1,2,1,2,2,1,2,2,-1,2,2,1,2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,
  -2,-2,-2,-1,-2,-2,1,2,1,1,-2,1];;
if Length(P23W2)<>40 or
   HexSHA256(P23Json(P23W2))<>
     "eec36b318e094eedadd575e231246043de8542657b80e6ec24f9e8eb8717f91a" or
   Length(P23W3)<>58 or
   HexSHA256(P23Json(P23W3))<>
     "1af161dbc0bd96156d858867e959f305677a6ba145f7d4eb235a40fa9f12b3e4" then
  Error("D972_R07_P23_V1: frozen row word drift");
fi;

P23D:=P23ReduceWord(Concatenation(P23InverseWord(P23W2),P23W3));;
if not P23AlphaIdentity(P23D) then
  Error("D972_R07_P23_V1: d not in alpha kernel");
fi;

P23Q2:=P23BuildPC(P23P2Canary.quotients.Q2,2,7,128,"Q2_source");;
P23Q4_2:=P23BuildPC(P23P2Canary.quotients.Q4,2,26,67108864,"Q4_p2");;
P23Q3:=P23BuildPC(P23P3Canary.quotients.Q2,3,7,2187,"Q3_source");;
P23Q4_3:=P23BuildPC(P23P3Canary.quotients.Q4,3,26,2541865828329,
  "Q4_p3");;
P23Contexts2:=P23Contexts(P23Q4_2);;
P23Contexts3:=P23Contexts(P23Q4_3);;

P23Phi2W2:=P23Phi(P23W2,P23Q2,P23Q4_2,P23Contexts2);;
P23Phi3W3:=P23Phi(P23W3,P23Q3,P23Q4_3,P23Contexts3);;
if not P23PhiIdentity(P23Phi2W2,P23Q2,P23Q4_2) or
   not P23PhiIdentity(P23Phi3W3,P23Q3,P23Q4_3) then
  Error("D972_R07_P23_V1: local survivor Phi identity drift");
fi;

P23Phi2D:=P23Phi(P23D,P23Q2,P23Q4_2,P23Contexts2);;
P23Phi3D:=P23Phi(P23D,P23Q3,P23Q4_3,P23Contexts3);;
P23O2:=P23PhiOrder(P23Phi2D);;
P23O3:=P23PhiOrder(P23Phi3D);;
if Gcd(P23O2,P23O3)<>1 then
  Error("D972_R07_P23_V1: non-coprime tuple orders");
fi;
P23CRTModulus:=Lcm(P23O2,P23O3);;
P23CRTChoices:=Filtered([-QuoInt(P23CRTModulus,2)..QuoInt(P23CRTModulus,2)],
  a->a mod P23O2=0 and a mod P23O3=1);;
if Length(P23CRTChoices)<>1 then
  Error("D972_R07_P23_V1: balanced CRT solution not unique");
fi;
P23A:=P23CRTChoices[1];;
P23W23:=P23ReduceWord(Concatenation(P23W2,P23PowerWord(P23D,P23A)));;

P23ExpectedAlpha:=rec(g36:=[[4,0],[32,0],[0,0]],
  psl_one_line:=[1,2,3,4,5,6,7,8,9]);;
if P23Alpha(P23W2)<>P23ExpectedAlpha or P23Alpha(P23W3)<>P23ExpectedAlpha or
   P23Alpha(P23W23)<>P23ExpectedAlpha then
  Error("D972_R07_P23_V1: alpha target drift");
fi;

P23Phi2W23:=P23Phi(P23W23,P23Q2,P23Q4_2,P23Contexts2);;
P23Phi3W23:=P23Phi(P23W23,P23Q3,P23Q4_3,P23Contexts3);;
if not P23PhiIdentity(P23Phi2W23,P23Q2,P23Q4_2) or
   not P23PhiIdentity(P23Phi3W23,P23Q3,P23Q4_3) then
  Error("D972_R07_P23_V1: joint relation-complete target failure");
fi;

P23ThetaW:=P23Theta(P23W23);;
P23H310:=P23ReduceWord(Concatenation(P23ThetaW,P23W23));;
P23TauW:=P23Tau(P23W23);;
P23Tau2W:=P23Tau(P23TauW);;
P23H311:=P23ReduceWord(Concatenation(P23W23,P23TauW,P23Tau2W));;
P23HexA310:=P23AlphaIdentity(P23H310);;
P23HexA311:=P23AlphaIdentity(P23H311);;
P23HexQ2_310:=P23Eval(P23H310,P23Q2.marks)=P23Q2.one;;
P23HexQ2_311:=P23Eval(P23H311,P23Q2.marks)=P23Q2.one;;
P23HexQ3_310:=P23Eval(P23H310,P23Q3.marks)=P23Q3.one;;
P23HexQ3_311:=P23Eval(P23H311,P23Q3.marks)=P23Q3.one;;
if not ForAll([P23HexA310,P23HexA311,P23HexQ2_310,P23HexQ2_311,
               P23HexQ3_310,P23HexQ3_311],x->x=true) then
  Error("D972_R07_P23_V1: direct literal hexagon failure");
fi;

P23Sums:=P23ExponentSums(P23W23);;
if P23Sums[1] mod 36<>0 or P23Sums[2] mod 36<>0 then
  Error("D972_R07_P23_V1: charming congruence failure");
fi;

P23GenA:=[1];;
P23GenB:=P23ReduceWord(Concatenation(P23W23,[2],P23InverseWord(P23W23)));;
P23OntoG36:=P23GClosureSize([P23GEval(P23GenA),P23GEval(P23GenB)]);;
P23OntoPSL:=Size(Group([P23PEval(P23GenA),P23PEval(P23GenB)]));;
P23OntoQ2:=Size(Group([P23Eval(P23GenA,P23Q2.marks),
                       P23Eval(P23GenB,P23Q2.marks)]));;
P23OntoQ3:=Size(Group([P23Eval(P23GenA,P23Q3.marks),
                       P23Eval(P23GenB,P23Q3.marks)]));;
if [P23OntoG36,P23OntoPSL,P23OntoQ2,P23OntoQ3]<>
   [23328,504,128,2187] then
  Error("D972_R07_P23_V1: onto factor closure failure");
fi;

P23Dpap2:=P23Dpap(P23Phi2W23,P23Q4_2);;
P23Dpap3:=P23Dpap(P23Phi3W23,P23Q4_3);;
if not P23Dpap2.identity or not P23Dpap3.identity then
  Error("D972_R07_P23_V1: printed A.18 failure");
fi;

P23SourceRaw:=StringFile("search/d972_r07_p2_p3_joint_literal_producer_v1.g");;
if P23SourceRaw=fail then Error("D972_R07_P23_V1: source readback failure"); fi;
P23SourcePin:=rec(path:="search/d972_r07_p2_p3_joint_literal_producer_v1.g",
  bytes:=Length(P23SourceRaw),sha256:=HexSHA256(P23SourceRaw));;

P23Pins:=[
  rec(path:=P23P2CanaryPin.path,bytes:=P23P2CanaryPin.bytes,
      sha256:=P23P2CanaryPin.sha256),
  rec(path:=P23P3CanaryPin.path,bytes:=P23P3CanaryPin.bytes,
      sha256:=P23P3CanaryPin.sha256),
  rec(path:=P23P2RowPin.path,bytes:=P23P2RowPin.bytes,
      sha256:=P23P2RowPin.sha256),
  rec(path:=P23P3RowPin.path,bytes:=P23P3RowPin.bytes,
      sha256:=P23P3RowPin.sha256),
  rec(path:=P23P2VerdictPin.path,bytes:=P23P2VerdictPin.bytes,
      sha256:=P23P2VerdictPin.sha256),
  rec(path:=P23P3VerdictPin.path,bytes:=P23P3VerdictPin.bytes,
      sha256:=P23P3VerdictPin.sha256),
  rec(path:=P23ProofPin.path,bytes:=P23ProofPin.bytes,
      sha256:=P23ProofPin.sha256)];;

P23Receipt:=rec(
  schema:="d972-r07-p2-p3-joint-literal-producer-receipt/v1",
  date:="20260825",
  role:="mechanical producer candidate; independent checker required",
  status:="CANDIDATE_JOINT_P2_P3_RELATION_COMPLETE_LITERAL_PASS",
  scope:="fixed r07 row, m=0, frozen p2/p3 canary quotients only",
  source_pin:=P23SourcePin,
  frozen_input_pins:=P23Pins,
  row_contracts:=rec(
    p2:=rec(row_id:="P2R00004",word_sha256:=HexSHA256(P23Json(P23W2)),
      word_length:=Length(P23W2)),
    p3:=rec(row_id:="P3R00023",word_sha256:=HexSHA256(P23Json(P23W3)),
      word_length:=Length(P23W3))),
  relation_complete_crt:=rec(
    definition:="d=w2^-1*w3; w23=w2*d^a",
    d_signed_xy:=P23D,
    d_word_length:=Length(P23D),
    d_word_sha256:=HexSHA256(P23Json(P23D)),
    alpha_d_identity:=true,
    phi2_d:=P23EncodePhi(P23Phi2D,P23Q2,P23Q4_2),
    phi3_d:=P23EncodePhi(P23Phi3D,P23Q3,P23Q4_3),
    o2:=P23O2,o3:=P23O3,
    congruences:=[Concatenation("a=0 mod ",String(P23O2)),
                  Concatenation("a=1 mod ",String(P23O3))],
    balanced_a:=P23A,crt_modulus:=P23CRTModulus),
  explicit_word:=rec(
    m:=0,
    signed_xy:=P23W23,
    word_length:=Length(P23W23),
    word_sha256:=HexSHA256(P23Json(P23W23)),
    exponent_sums_xy:=P23Sums,
    target:=rec(g36:=[[4,0],[32,0],[0,0]],
      psl_one_line:=[1,2,3,4,5,6,7,8,9],Q2_coords:=[0,0,0,0,0,0,0],
      Q3_coords:=[0,0,0,0,0,0,0])),
  direct_same_word_replay:=rec(
    alpha:=P23Alpha(P23W23),
    p2_phi:=P23EncodePhi(P23Phi2W23,P23Q2,P23Q4_2),
    p3_phi:=P23EncodePhi(P23Phi3W23,P23Q3,P23Q4_3),
    literal_hexagons:=rec(
      theta_then_f:=rec(word_sha256:=HexSHA256(P23Json(P23H310)),
        A_identity:=P23HexA310,Q2_identity:=P23HexQ2_310,
        Q3_identity:=P23HexQ3_310),
      f_tau_tau2:=rec(word_sha256:=HexSHA256(P23Json(P23H311)),
        A_identity:=P23HexA311,Q2_identity:=P23HexQ2_311,
        Q3_identity:=P23HexQ3_311)),
    printed_A18:=rec(p2:=P23Dpap2,p3:=P23Dpap3),
    charming:=rec(exponent_sums_xy:=P23Sums,
      modulus_36_zero:=true,local_p2_modulus_4_zero:=true,
      local_p3_modulus_36_zero:=true),
    onto:=rec(m:=0,u:=1,generator_words:=[P23GenA,P23GenB],
      component_generated_orders:=rec(G36:=P23OntoG36,PSL2_8:=P23OntoPSL,
        Q2:=P23OntoQ2,Q3:=P23OntoQ3),
      gamma2_order:=47029248,joint_source_order:=102852965376,
      joint_order_step:="frozen no-common-quotient Goursat input",
      passed:=true),
    all_requested_gates_passed:=true),
  resource_receipt:=rec(
    NQ_invoked:=false,network_invoked:=false,
    public_pc_collectors_reconstructed:=4,
    source_pc_orders:=[128,2187],q4_pc_orders:=[67108864,2541865828329]),
  evidence_grade:="candidate",
  independent_checker_required:=true,
  verified_by_Lean:=false,
  forbidden_promotions:=rec(arithmetic_realization:=false,
    cofinal_lift:=false,all_972:=false),
  terminal_token:="D972_R07_P23_JOINT_LITERAL_V1_PRODUCER_CANDIDATE_PASS");;

P23ReceiptText:=Concatenation(P23Json(P23Receipt),"\n");;
P23Old:=StringFile(P23OutPath);;
if P23Old<>fail and P23Old<>P23ReceiptText then
  Error("D972_R07_P23_V1: immutable receipt mismatch ",P23OutPath);
fi;
if P23Old=fail then
  P23Out:=OutputTextFile(P23OutPath,false);;
  if P23Out=fail then
    Error("D972_R07_P23_V1: cannot open receipt output ",P23OutPath);
  fi;
  SetPrintFormattingStatus(P23Out,false);
  PrintTo(P23Out,P23ReceiptText);
  CloseStream(P23Out);
fi;
P23Readback:=StringFile(P23OutPath);;
if P23Readback=fail or P23Readback<>P23ReceiptText then
  Error("D972_R07_P23_V1: receipt readback mismatch");
fi;
Print("D972_R07_P23_V1_CRT_PASS o2=",P23O2," o3=",P23O3,
  " balanced_a=",P23A," word_length=",Length(P23W23),
  " word_sha256=",HexSHA256(P23Json(P23W23)),"\n");
Print("D972_R07_P23_V1_LITERAL_PASS hexagons=2 A18_primes=2 charming=true onto=true\n");
Print("D972_R07_P23_V1_RECEIPT path=",P23OutPath," bytes=",Length(P23Readback),
  " sha256=",HexSHA256(P23Readback),"\n");
Print("D972_R07_P23_V1_FINAL PRODUCER_CANDIDATE_CHECKER_REQUIRED\n");
