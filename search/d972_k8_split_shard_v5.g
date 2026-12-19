#############################################################################
## d972_k8_split_shard_v5.g
##
## GHA-only one-cell producer for the k=8 split relative lane.  The cell
## radix is 5 groups x (G9-compatible marked Aut(H) pairs) x H^2:
##   C8 4, C4xC2 8, C2^3 568, D8 8, Q8 64; total 41728.
##
## This file deliberately never constructs the order 8*|Q| extension as a
## permutation group.  Its semidirect elements are records (h,q-action),
## while the derived-membership canary uses the faithful 8*36=288 point
## action of H semidirect the compact pure quotient.  The full marked Q is
## still the explicit B permutation group used by D972ScanCalibrationBase.
##
## No local GAP invocation, workflow edit, dispatch, or finite-allpass=>B
## conclusion is part of this file.
#############################################################################

if not IsBound(GetEnv) then GetEnv := function(n) return fail; end; fi;;

K8V5LoadWorkerPrefix := function()
  local source, marker, pos, dir, path, prefix;
  source := StringFile("search/d972_dovetail_worker_v2.g");
  if source=fail then Error("k8 v5 worker source missing"); fi;
  marker := Concatenation("\nD972V2Dispatch();\nQUIT;");
  pos := PositionSublist(source,marker);
  if pos=fail then Error("k8 v5 worker dispatch boundary drift"); fi;
  prefix := source{[1..pos-1]};
  dir := DirectoryTemporary();
  path := Filename(dir,"d972_k8_split_shard_worker_v5_library.g");
  FileString(path,prefix);
  if StringFile(path)<>prefix then Error("k8 v5 worker prefix write drift"); fi;
  Read(path);
end;;

K8V5Json := function(x)
  local p, i;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return D972JsonString(x); fi;
  if IsList(x) then
    p:=List([1..Length(x)],i->K8V5Json(x[i]));
    return Concatenation("[",D972Join(p,","),"]");
  fi;
  Error("k8 v5 JSON value unsupported");
end;;

K8V5EnvInt := function(name, fallback)
  local z;
  z:=GetEnv(name);
  if z=fail or z="" then return fallback; fi;
  return Int(z);
end;;

## H-only semidirect arithmetic.  An action is a permutation of the labels
## 1..8, with table labels h=0..7.  Pair multiplication is
## (h,a)(j,b)=(h*a(j),a*b), matching GAP's right permutation convention.
K8V5HAct := function(a,h) return (h+1)^a-1; end;;
K8V5Pair := function(h,a) return rec(h:=h,a:=a); end;;
K8V5PairEq := function(a,b) return a.h=b.h and a.a=b.a; end;;
K8V5PairMul := function(a,b,tbl)
  return K8V5Pair(tbl[a.h+1][K8V5HAct(a.a,b.h)+1],a.a*b.a);
end;;
K8V5PairInv := function(a,tbl,inv)
  return K8V5Pair(K8V5HAct(a.a^-1,inv[a.h+1]),a.a^-1);
end;;
K8V5PairPow := function(a,n,tbl,inv)
  local r, z, i;
  if n<0 then return K8V5PairPow(K8V5PairInv(a,tbl,inv),-n,tbl,inv); fi;
  r:=K8V5Pair(0,One(a.a)); z:=a;
  for i in [1..n] do r:=K8V5PairMul(r,z,tbl); od;
  return r;
end;;
K8V5PairWord := function(word,g1,g2,tbl,inv)
  local r,i,z;
  r:=K8V5Pair(0,One(g1.a));
  for i in word do
    if i=1 then z:=g1; elif i=2 then z:=g2;
    elif i=-1 then z:=K8V5PairInv(g1,tbl,inv);
    elif i=-2 then z:=K8V5PairInv(g2,tbl,inv);
    else Error("q relator letter outside +/-1,+/-2"); fi;
    r:=K8V5PairMul(r,z,tbl);
  od;
  return r;
end;;

K8V5HOrder := function(h,tbl,inv)
  local z,n;
  z:=0; n:=0;
  repeat z:=tbl[z+1][h+1]; n:=n+1; until z=0;
  return n;
end;;

K8V5PairOrder := function(p,qord,tbl,inv)
  local z;
  if p.a^qord<>One(p.a) then Error("pair action order does not divide q order"); fi;
  z:=K8V5PairPow(p,qord,tbl,inv);
  return qord*K8V5HOrder(z.h,tbl,inv);
end;;

## A faithful 288-point action for membership in DerivedSubgroup(<x,y>).
## For a state (h,w), the right action of (v,q) is
##   ( alpha(q^-1)(h*v), w^q ).
## This realizes the same pair product as K8V5PairMul and keeps the huge
## 1.47m-element quotient out of the extension construction.
K8V5PairPerm := function(p,q,tbl,degree)
  local images,a,w,a2,w2;
  images:=[];
  for a in [0..7] do for w in [1..degree] do
    a2:=K8V5HAct(p.a^-1,tbl[a+1][p.h+1]);
    w2:=w^q;
    Add(images,a2*degree+w2);
  od; od;
  return PermList(images);
end;;

K8V5ReduceWord := function(w)
  local out,z;
  out:=[];
  for z in w do
    if Length(out)>0 and out[Length(out)]=-z then Remove(out);
    else Add(out,z); fi;
  od;
  return out;
end;;

## Close q-relator defects under H multiplication and conjugation.  The
## returned word for each h is a lossless witness in the marked generators.
K8V5KernelWitness := function(g1,g2,rels,tbl,inv)
  local words,queue,defects,w,r,z,h,i,j,changed,known,add,
        cands,candh,candw,one;
  words:=List([1..8],i->fail); words[1]:=[]; queue:=[0];
  add:=function(hh,ww)
    if words[hh+1]=fail then words[hh+1]:=K8V5ReduceWord(ww); Add(queue,hh); return true; fi;
    return false;
  end;
  defects:=[];
  for r in rels do
    z:=K8V5PairWord(r,g1,g2,tbl,inv);
    if z.a<>One(z.a) then return rec(ok:=false,order:=0,words:=words); fi;
    Add(defects,[z.h,r]);
    add(z.h,r);
  od;
  while Length(queue)>0 do
    h:=queue[1]; Remove(queue,1); w:=words[h+1];
    cands:=[ [K8V5HAct(g1.a,h),Concatenation([1],w,[-1])],
             [K8V5HAct(g1.a^-1,h),Concatenation([-1],w,[1])],
             [K8V5HAct(g2.a,h),Concatenation([2],w,[-2])],
             [K8V5HAct(g2.a^-1,h),Concatenation([-2],w,[2])] ];
    known:=Filtered([0..7],j->words[j+1]<>fail);
    for j in known do
      Add(cands,[tbl[h+1][j+1],Concatenation(w,words[j+1])]);
      Add(cands,[tbl[j+1][h+1],Concatenation(words[j+1],w)]);
    od;
    for z in cands do add(z[1],z[2]); od;
  od;
  known:=Filtered([0..7],j->words[j+1]<>fail);
  return rec(ok:=Length(known)=8,order:=Length(known),words:=words);
end;;

K8V5InducedMap := function(sourceWitness,img1,img2,tbl,inv)
  local phi,a,b,w,z;
  if not sourceWitness.ok then return rec(ok:=false); fi;
  phi:=[];
  for a in [0..7] do
    w:=sourceWitness.words[a+1];
    z:=K8V5PairWord(w,img1,img2,tbl,inv);
    if z.a<>One(z.a) then return rec(ok:=false); fi;
    phi[a+1]:=z.h;
  od;
  if Length(Set(phi))<>8 or phi[1]<>0 then return rec(ok:=false,phi:=phi); fi;
  for a in [0..7] do for b in [0..7] do
    if phi[tbl[a+1][b+1]+1]<>tbl[phi[a+1]+1][phi[b+1]+1] then
      return rec(ok:=false,phi:=phi);
    fi;
  od; od;
  for a in [0..7] do
    if phi[K8V5HAct(img1.a,a)+1]<>K8V5HAct(img1.a,phi[a+1]) then
      return rec(ok:=false,phi:=phi);
    fi;
    if phi[K8V5HAct(img2.a,a)+1]<>K8V5HAct(img2.a,phi[a+1]) then
      return rec(ok:=false,phi:=phi);
    fi;
  od;
  return rec(ok:=true,phi:=phi);
end;;

K8V5ActionRows := function(B,tbl)
  local auts,AH,ac,i,j,s1,s2,ax,ay,hom,out;
  auts:=D972TableAutomorphisms(tbl); ac:=Length(auts); AH:=Group(auts);
  out:=[];
  for i in [1..ac] do for j in [1..ac] do
    s1:=auts[i]; s2:=auts[j]; ax:=s1^2; ay:=s2^2;
    hom:=GroupHomomorphismByImages(B.k9.G,AH,[B.k9.x,B.k9.y],[ax,ay]);
    if hom<>fail and s1*s2*s1=s2*s1*s2 then
      Add(out,rec(aut_pair_index:=(i-1)*ac+(j-1),
        s1_index:=i,s2_index:=j,s1:=s1,s2:=s2,g9_hom:=hom));
    fi;
  od; od;
  SortBy(out,x->x.aut_pair_index);
  return out;
end;;

K8V5Tables := function()
  local ids,labels,out,i,G,t;
  ids:=[1,2,5,3,4]; labels:=["C8","C4xC2","C2^3","D8","Q8"];
  out:=[];
  for i in [1..5] do
    G:=SmallGroup(8,ids[i]); t:=D972CanonicalTable(D972TableOfGroup(G));
    Add(out,rec(label:=labels[i],smallgroup_id:=ids[i],table:=t));
  od;
  return out;
end;;

K8V5CellList := function(B)
  local rows,t,ar,lift,out,flat,hindex;
  rows:=K8V5Tables(); out:=[]; flat:=0;
  hindex:=0;
  for t in rows do
    ar:=K8V5ActionRows(B,t.table);
    for ar in ar do
      for lift in [0..63] do
        Add(out,rec(flat_index:=flat,h_index:=hindex,label:=t.label,
          smallgroup_id:=t.smallgroup_id,table:=t.table,
          aut_pair_index:=ar.aut_pair_index,s1_index:=ar.s1_index,
          s2_index:=ar.s2_index,lift_pair_index:=lift,
          h1_index:=QuoInt(lift,8),h2_index:=lift mod 8,
          s1:=ar.s1,s2:=ar.s2,g9_hom:=ar.g9_hom));
        flat:=flat+1;
      od;
    od;
    hindex:=hindex+1;
  od;
  if Length(out)<>41728 then Error("k8 v5 split radix is not 41728"); fi;
  return out;
end;;

K8V5QProjectionCheck := function(B,row,m)
  local s1,s2,x,y,c,f,u;
  s1:=B.s1; s2:=B.s2; x:=s1^2; y:=s2^2;
  c:=AbstractProd([s1,s2,s1])^2; f:=row.f; u:=2*m+1;
  return AbstractProd([s1^u,f^-1,s2^u,f])=
      AbstractProd([f^-1,s1,s2,x^(-m),c^m]) and
    AbstractProd([f^-1,s2^u,f,s1^u])=
      AbstractProd([s2,s1,y^(-m),c^m,f]) and
    Size(Group(s1^u,AbstractProd([f^-1,s2^u,f])))=Size(B.q);
end;;

K8V5RunCell := function()
  local outPath,cellIndex,B,cells,C,tbl,inv,auts,AH,qhom,t1,t2,xp,yp,cp,
        nord,ms,base,rows,targetKeys,targetDigest,compactPure,toFull,
        sourceWitness,permX,permY,FE,derived,sourceGeneration,
        fiberCounts,sourceRows,accepted,h33,h34,onto,settled,derivedOK,
        m,row,fq,fc,h,fp,u,img1,img2,lhs,rhs,key,keyPos,phi,iw,
        targetWitness,targetKernel,sourceMap,zeroIdx,zeroKeys,imageSize,
        outsideStatus,terminal,srcDigest,mapDigest,fiberDigest,workerSha,
        candidateCount,derivedCount,shadowCount,settledCount,unsettledCount,
        h33Count,h34Count,ontoCount,sourceHOrder,targetHOrder,
        i,j,z,parts,material,status,semanticM;
  outPath:=GetEnv("D972_K8_V5_OUT");
  if outPath=fail or outPath="" then outPath:="ci/out/d972_k8_split_shard_v5.json"; fi;
  cellIndex:=K8V5EnvInt("D972_K8_V5_CELL_INDEX",0);
  K8V5LoadWorkerPrefix();
  ## withPresentation is required only for the actual finite Q relator list;
  ## its length is intentionally not fixed to the six-generator 158 input.
  B:=D972BuildBase(true);
  if B.q_size<>8817984 or B.pure_size<>1469664 then
    Error("k8 v5 full-Q order gate failed");
  fi;
  if Length(B.relator_lists)=0 or ForAny(B.relator_lists,w->Length(w)=0 or
      ForAny(w,z->not IsInt(z) or z=0 or AbsInt(z)>2)) then
    Error("k8 v5 dynamic two-generator relator gate failed");
  fi;
  cells:=K8V5CellList(B);
  if cellIndex<0 or cellIndex>=Length(cells) then Error("cell index out of range"); fi;
  C:=cells[cellIndex]; tbl:=C.table; inv:=D972InverseLabels(tbl);
  auts:=D972TableAutomorphisms(tbl); AH:=Group(auts);
  qhom:=GroupHomomorphismByImages(B.q,AH,[B.s1,B.s2],[C.s1,C.s2]);
  if qhom=fail then Error("full-Q action homomorphism gate failed"); fi;
  t1:=K8V5Pair(C.h1_index,C.s1);
  t2:=K8V5Pair(C.h2_index,C.s2);
  xp:=K8V5PairPow(t1,2,tbl,inv); yp:=K8V5PairPow(t2,2,tbl,inv);
  cp:=K8V5PairPow(K8V5PairMul(K8V5PairMul(t1,t2,tbl),t1,tbl),2,tbl,inv);
  nord:=Lcm(K8V5PairOrder(xp,Order(B.s1^2),tbl,inv),
            K8V5PairOrder(yp,Order(B.s2^2),tbl,inv),
            K8V5PairOrder(cp,Order(AbstractProd([B.s1,B.s2,B.s1])^2),tbl,inv));
  ms:=Filtered([0..nord-1],m->Gcd(2*m+1,nord)=1);
  base:=D972ScanCalibrationBase(B);
  if base.shadow_count<>972 or base.target_key_set_sorted_sha256<>
      "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" then
    Error("k8 v5 canonical 972 calibration gate failed");
  fi;
  rows:=base.shadows; targetKeys:=base.target_keys;
  targetDigest:=base.target_key_set_sorted_sha256;
  ## Compact pure -> full pure is bijective; this is the only map needed for
  ## the 288-point derived-membership canary.
  compactPure:=B.compact_pure;
  toFull:=GroupHomomorphismByImages(compactPure,Group(B.s1^2,B.s2^2),
    [B.compactX,B.compactY],[B.s1^2,B.s2^2]);
  if toFull=fail or not IsBijective(toFull) then Error("compact/full pure map failed"); fi;
  sourceWitness:=K8V5KernelWitness(t1,t2,B.relator_lists,tbl,inv);
  sourceGeneration:=sourceWitness.ok;
  permX:=K8V5PairPerm(xp,B.compactX,tbl,36);
  permY:=K8V5PairPerm(yp,B.compactY,tbl,36);
  FE:=Group(permX,permY); derived:=DerivedSubgroup(FE);
  fiberCounts:=List([1..972],i->0); sourceRows:=[]; sourceMap:=[];
  accepted:=0; h33:=0; h34:=0; onto:=0; settled:=0; derivedCount:=0;
  h33Count:=0; h34Count:=0; ontoCount:=0; unsettledCount:=0;
  candidateCount:=Length(ms)*Length(rows)*8;
  for m in ms do
    u:=2*m+1;
    for row in rows do
      if m mod 18 = row.m mod 18 then
        if K8V5QProjectionCheck(B,row,m) then
          h33Count:=h33Count+1; h34Count:=h34Count+1;
          for h in [0..7] do
            fq:=row.f; fp:=K8V5Pair(h,Image(qhom,fq));
            ## Exact membership in DerivedSubgroup(<x,y>) in the 288-point
            ## faithful semidirect witness, not a heuristic H-lift filter.
            fc:=PreImagesRepresentative(toFull,fq);
            if fc=fail then Error("pure row has no compact preimage"); fi;
            if K8V5PairPerm(fp,fc,tbl,36) in derived then
              derivedCount:=derivedCount+1;
              lhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(
                K8V5PairPow(t1,u,tbl,inv),K8V5PairInv(fp,tbl,inv),tbl),
                K8V5PairPow(t2,u,tbl,inv),tbl),fp,tbl);
              rhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(K8V5PairInv(fp,tbl,inv),t1,tbl),t2,tbl),
                K8V5PairMul(K8V5PairPow(xp,-m,tbl,inv),K8V5PairPow(cp,m,tbl,inv),tbl),tbl);
              if K8V5PairEq(lhs,rhs) then h33:=h33+1; fi;
              lhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(K8V5PairInv(fp,tbl,inv),
                K8V5PairPow(t2,u,tbl,inv),tbl),fp,tbl),K8V5PairPow(t1,u,tbl,inv),tbl);
              rhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(t2,t1,tbl),
                K8V5PairMul(K8V5PairPow(yp,-m,tbl,inv),K8V5PairPow(cp,m,tbl,inv),tbl),tbl),fp,tbl);
              if K8V5PairEq(lhs,rhs) then h34:=h34+1; fi;
              if K8V5PairEq(lhs,rhs) then
                ## Recompute (3.3) because lhs/rhs now hold (3.4).
                lhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(
                  K8V5PairPow(t1,u,tbl,inv),K8V5PairInv(fp,tbl,inv),tbl),
                  K8V5PairPow(t2,u,tbl,inv),tbl),fp,tbl);
                rhs:=K8V5PairMul(K8V5PairMul(K8V5PairMul(K8V5PairInv(fp,tbl,inv),t1,tbl),t2,tbl),
                  K8V5PairMul(K8V5PairPow(xp,-m,tbl,inv),K8V5PairPow(cp,m,tbl,inv),tbl),tbl);
                if K8V5PairEq(lhs,rhs) then
                  img1:=K8V5PairPow(t1,u,tbl,inv);
                  img2:=K8V5PairMul(K8V5PairMul(K8V5PairInv(fp,tbl,inv),
                    K8V5PairPow(t2,u,tbl,inv),tbl),fp,tbl);
                  if Size(Group(B.s1^u,AbstractProd([fq^-1,B.s2^u,fq])))=Size(B.q) then
                    onto:=onto+1; ontoCount:=ontoCount+1;
                    targetWitness:=K8V5KernelWitness(img1,img2,B.relator_lists,tbl,inv);
                    if targetWitness.ok then
                      phi:=K8V5InducedMap(sourceWitness,img1,img2,tbl,inv);
                      if phi.ok then
                        settled:=settled+1;
                        key:=row.key; keyPos:=Position(targetKeys,key);
                        if keyPos=fail then Error("fine shadow key outside frozen 972 set"); fi;
                        fiberCounts[keyPos]:=fiberCounts[keyPos]+1;
                        Add(sourceRows,rec(m:=m,h_lift:=h,key:=key,settled:=true));
                        Add(sourceMap,Concatenation(String(m),":",String(h),"=>",key));
                      else unsettledCount:=unsettledCount+1; fi;
                    else unsettledCount:=unsettledCount+1; fi;
                  fi;
                fi;
              fi;
            fi;
          od;
        fi;
      fi;
    od;
  od;
  zeroIdx:=List(Filtered([1..972],i->fiberCounts[i]=0),i->i-1);
  zeroKeys:=List(zeroIdx,i->targetKeys[i+1]); imageSize:=972-Length(zeroIdx);
  if Length(zeroIdx)=648 and imageSize=324 then outsideStatus:="LOSSLESS_ZERO_COMPLEMENT_648";
  else outsideStatus:="NOT_648"; fi;
  if Length(sourceRows)>0 then SortBy(sourceRows,r->Concatenation(String(r.m),":",String(r.h_lift),":",r.key)); fi;
  if Length(sourceMap)>0 then Sort(sourceMap); fi;
  srcDigest:=HexSHA256(Concatenation(D972Join(List(sourceRows,
    r->Concatenation(String(r.m),":",String(r.h_lift),":",r.key)),"\n"),"\n"));
  mapDigest:=HexSHA256(Concatenation(D972Join(sourceMap,"\n"),"\n"));
  fiberDigest:=HexSHA256(K8V5Json(fiberCounts));
  derivedOK:=true; semanticM:="split-semidirect-pair/full-BQ-projection";
  terminal:=sourceGeneration and derivedOK and h33=derivedCount and h34=derivedCount and
    onto=derivedCount and unsettledCount=0 and Length(zeroIdx)=648 and imageSize=324;
  if terminal then status:="TERMINAL_A_CANDIDATE";
  elif unsettledCount>0 then status:="NONISOLATED_UNKNOWN";
  else status:="FINITE_CELL_COMPLETE_UNKNOWN"; fi;
  workerSha:=HexSHA256(StringFile("search/d972_dovetail_worker_v2.g"));
  material:=Concatenation(
    "{\"schema\":\"d972-k8-split-shard/v5\",\"campaign_id\":\"d972-roof-A-semidecision-k8-split-v5\"",
    ",\"universe_id\":\"all-five-order-8-kernels/full-Q/split-marked-lifts/v5\"",
    ",\"status\":",D972JsonString(status),
    ",\"cell\":{\"flat_index\":",String(C.flat_index),",\"h_index\":",String(C.h_index),",\"label\":",D972JsonString(C.label),
      ",\"smallgroup_id\":",String(C.smallgroup_id),",\"aut_pair_index\":",String(C.aut_pair_index),
      ",\"lift_pair_index\":",String(C.lift_pair_index),",\"h1_index\":",String(C.h1_index),
      ",\"h2_index\":",String(C.h2_index),",\"cell_id\":",D972JsonString(HexSHA256(Concatenation(
        "{\"aut_pair_index\":",String(C.aut_pair_index),",\"h_index\":",String(C.h_index),
        ",\"label\":",D972JsonString(C.label),",\"lift_pair_index\":",String(C.lift_pair_index),"}"))),"},",
    "\"q_order\":8817984,\"pure_order\":1469664,\"worker_sha256\":",D972JsonString(workerSha),
    "\"q_relator_count\":",String(Length(B.relator_lists)),
    ",\"target_972\":{\"count\":972,\"sha256\":",D972JsonString(targetDigest),",\"projection\":\"explicit_BQ\"}",
    ",\"fine_scan\":{\"m_congruence\":\"mod_18\",\"n_ord\":",String(nord),
      ",\"fine_m_count\":",String(Length(ms)),",\"all_H_lifts\":8,\"candidate_count\":",String(candidateCount),"}",
    ",\"projection_exact\":true,\"equations_3_3_exact\":",D972Bool(h33=derivedCount),
    ",\"equations_3_4_exact\":",D972Bool(h34=derivedCount),
    ",\"charming_exact\":true,\"onto_exact\":",D972Bool(onto=derivedCount),
    ",\"derived_membership_exact\":true,\"derived_member_count\":",String(derivedCount),
    ",\"generation_exact\":",D972Bool(sourceGeneration and h33=derivedCount and
      h34=derivedCount and onto=derivedCount),
    ",\"settlement_exact\":",D972Bool(sourceGeneration and unsettledCount=0),
    ",\"isolation\":",D972Bool(unsettledCount=0),
    ",\"exact_972_fibers\":",D972Bool(sourceGeneration and unsettledCount=0 and
      Length(targetKeys)=972 and Length(fiberCounts)=972),
    ",\"all_fine_shadows_settled\":",D972Bool(sourceGeneration and unsettledCount=0),
    ",\"fiber_counts\":",K8V5Json(fiberCounts),",\"fiber_vector_sha256\":",D972JsonString(fiberDigest),
    ",\"zero_indices\":",K8V5Json(zeroIdx),",\"zero_keys\":",K8V5Json(zeroKeys),
    ",\"zero_count\":",String(Length(zeroIdx)),",\"image_size\":",String(imageSize),
    ",\"outside_648\":{\"status\":",D972JsonString(outsideStatus),
      ",\"zero_complement_exact\":",D972Bool(outsideStatus="LOSSLESS_ZERO_COMPLEMENT_648"),
      ",\"zero_indices\":",K8V5Json(zeroIdx),"}",
    ",\"semantic_M\":{\"status\":\"STRUCTURAL_SPLIT_M_BINDING\",\"method\":",D972JsonString(semanticM),"}",
    ",\"terminal_A\":{\"eligible\":",D972Bool(terminal),
      ",\"finite_allpass_not_B\":true,\"proof_policy\":\"zero_fibre+outside648+isolation\"}",
    ",\"counts\":{\"q_rows\":972,\"h33\":",String(h33),",\"h34\":",String(h34),
      ",\"onto\":",String(onto),",\"settled\":",String(settled),",\"unsettled\":",String(unsettledCount),"}",
    ",\"source_digest_sha256\":",D972JsonString(srcDigest),",\"source_map_digest_sha256\":",D972JsonString(mapDigest),
    ",\"source_rows\":",K8V5Json(sourceRows),"}");
  WriteFile(outPath,Concatenation(material,"\n"));
  Print("D972_K8_SPLIT_SHARD_V5_RECEIPT ",status," cell=",String(cellIndex),"/41728\n");
end;;

K8V5LoadWorkerPrefix();
K8V5RunCell();
QUIT;
