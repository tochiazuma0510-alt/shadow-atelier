#############################################################################
## d972_b34_q3_positive_first_v1.g
##
## One-process positive-first construction of the matched exponent-three
## PB4/PB3 system.  Production makes one PB4 ANUPQ call; PB3 is recovered by
## endpoint insertion and its certified strand-four deletion retraction.
## No Q5, Pi5, PB5 collector/map bundle, typed d2, or Cayley table is built.
#############################################################################

Read("search/gaplib_common.g");;

D972B34Q3Producer := "search/d972_b34_q3_positive_first_v1.g";;
D972B34Q3Schema := "d972-b34-q3-positive-first/v1";;
D972B34Q3PcCap := 175;; # fail-closed cap; production exports only Pi4/Pi3
D972B34Q3ExpectedFormulaSHA := "b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef";;
D972B34Q3Frozen157daProducer := "search/d972_b345_q3_chief_v1.g";;
D972B34Q3Frozen157daProducerSHA := "459c9b1728316a064644ce2e658c0e09dd06b0722fab3e767aaf6f51ebb91d45";;
D972B34Q3Frozen157daChecker := "search/check_d972_b345_q3_chief_v1.py";;
D972B34Q3Frozen157daCheckerSHA := "9864e55f6e0ee1ae8100788e5ba127ef95bffd62535c3aa23a192cde6109cfcb";;
D972B34Q3Row18Source := "search/d972_b4_literal_row18_stage_v2.g";;
D972B34Q3Row18SourceSHA := "8f8b429b5725b244a214cc6a4cf59daa186e4ee2d4d6eee6df18e580d88ef2a1";;
D972B34Q3Row18Checker := "search/check_d972_b4_literal_row18_stage_v2.py";;
D972B34Q3Row18CheckerSHA := "bf85cfd142f6c640e96af77aa5f580caa206439329d17ed18ac342ac6acdcd19";;
D972B34Q3Phase2b := "search/certs/d972_phase2b_nonsplit_v1_20260813.json";;
D972B34Q3Phase2bSHA := "648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9";;
D972B34Q3Words := "search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
D972B34Q3WordsSHA := "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
D972B34Q3Core := "search/d972_d972core_c2six_intersection_v2.g";;
D972B34Q3CoreSHA := "577de029a49e2db3a33cf3b4437c78548214f9635b1750185d48a5385c161f4c";;
D972B34Q3CheckedIoSelftestMarker :=
  "D972_B34_Q3_CHECKED_IO_SELFTEST_PASS backend=OutputTextFile replace=true readback=true";;
D972B34Q3CheckedIoSelftestMarkerCount := 0;;

D972B34Q3Phase := function(label, start)
  local now;
  now := Runtime();;
  Print("D972_B34_Q3_PHASE ", label, " runtime_ms=", now,
    " delta_ms=", now-start, "\n");;
  if IsBoundGlobal("FlushAllStreams") then FlushAllStreams(); fi;
  return now;
end;;

D972B34Q3RequireSHA := function(path, sha, label)
  local raw, got;
  raw := StringFile(path);;
  if raw=fail then Error("157de: missing pinned ", label, ": ", path); fi;
  got := HexSHA256(raw);;
  if got<>sha then Error("157de: pinned ", label, " SHA drift: ", got); fi;
  return rec(path:=path,sha256:=sha);
end;;

D972B34Q3Escape := function(s)
  local z;
  z := ReplacedString(s,"\\","\\\\");;
  z := ReplacedString(z,"\"","\\\"");;
  z := ReplacedString(z,"\n","\\n");;
  z := ReplacedString(z,"\r","\\r");;
  z := ReplacedString(z,"\t","\\t");;
  return z;
end;;

D972B34Q3Json := function(x)
  local names, parts, n;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  # GAP's empty list also satisfies IsString; empty values in this schema are arrays.
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",D972B34Q3Escape(x),"\""); fi;
  if IsRecord(x) then
    names := ShallowCopy(RecNames(x));; Sort(names);;
    parts := [];;
    for n in names do
      Add(parts,Concatenation(D972B34Q3Json(n),":",D972B34Q3Json(x.(n))));
    od;
    return Concatenation("{",JoinStringsWithSeparator(parts,","),"}");
  fi;
  if IsList(x) then
    return Concatenation("[",JoinStringsWithSeparator(List(x,D972B34Q3Json),","),"]");
  fi;
  Error("157de: unsupported JSON value");
end;;

D972B34Q3Digest := x -> HexSHA256(D972B34Q3Json(x));;

D972B34Q3CheckedWrite := function(path, obj)
  local expected, f, actual;
  expected := Concatenation(D972B34Q3Json(obj),"\n");;
  f := OutputTextFile(path,false);;
  if f=fail then Error("157dh: cannot open output ",path); fi;
  SetPrintFormattingStatus(f,false);;
  PrintTo(f,expected);;
  CloseStream(f);;
  actual := StringFile(path);;
  if actual=fail or actual<>expected then
    Error("157dh: checked write readback drift: ",path);
  fi;
end;;

#############################################################################
## Signed free words and the faithful Artin action.
#############################################################################

D972B34Q3Reduce := function(w)
  local out, x;
  out := [];;
  for x in w do
    if x=0 then Error("157de: zero signed letter"); fi;
    if Length(out)>0 and out[Length(out)]=-x then
      Remove(out,Length(out));
    else
      Add(out,x);
    fi;
  od;
  return out;
end;;

D972B34Q3Inv := w -> D972B34Q3Reduce(List(Reversed(w),x->-x));;

D972B34Q3WordEval := function(w, imgs)
  local out, x;
  out := [];;
  for x in w do
    if AbsInt(x)>Length(imgs) then Error("157de: word image index drift"); fi;
    if x>0 then Append(out,imgs[x]); else Append(out,D972B34Q3Inv(imgs[-x])); fi;
    out := D972B34Q3Reduce(out);;
  od;
  return out;
end;;

D972B34Q3ArtinStep := function(rank, letter)
  local imgs, i;
  imgs := List([1..rank],i->[i]);;
  i := AbsInt(letter);;
  if i<1 or i>=rank then Error("157de: Artin generator outside rank"); fi;
  if letter>0 then
    imgs[i] := [i,i+1,-i];;
    imgs[i+1] := [i];;
  else
    imgs[i] := [i+1];;
    imgs[i+1] := [-(i+1),i,i+1];;
  fi;
  return imgs;
end;;

D972B34Q3ArtinImages := function(rank, braidword)
  local imgs, x, step;
  imgs := List([1..rank],i->[i]);;
  for x in braidword do
    step := D972B34Q3ArtinStep(rank,x);;
    imgs := List(imgs,w->D972B34Q3WordEval(w,step));;
  od;
  return imgs;
end;;

D972B34Q3ArtinIdentity := function(rank, braidword)
  return D972B34Q3ArtinImages(rank,braidword)=List([1..rank],i->[i]);
end;;

D972B34Q3PairList := function(rank)
  local ans, i, j;
  ans := [];;
  for i in [1..rank-1] do
    for j in [i+1..rank] do Add(ans,[i,j]); od;
  od;
  return ans;
end;;

D972B34Q3PairIndex := function(rank, pair)
  local pos;
  pos := Position(D972B34Q3PairList(rank),pair);;
  if pos=fail then Error("157de: invalid pure pair"); fi;
  return pos;
end;;

D972B34Q3AijBraid := function(i,j)
  local w, k;
  w := [];;
  if j-i>1 then for k in Reversed([i+1..j-1]) do Add(w,k); od; fi;
  Add(w,i);; Add(w,i);;
  if j-i>1 then for k in [i+1..j-1] do Add(w,-k); od; fi;
  return w;
end;;

D972B34Q3ExpandPure := function(rank, w)
  return D972B34Q3WordEval(w,List(D972B34Q3PairList(rank),p->D972B34Q3AijBraid(p[1],p[2])));
end;;

D972B34Q3PureRelations := function(rank)
  local pairs, rels, oldrels, oldpairs, mapold, p, k, g, h, act, kmaps;
  if rank=2 then return [];; fi;
  pairs := D972B34Q3PairList(rank);;
  oldpairs := D972B34Q3PairList(rank-1);;
  oldrels := D972B34Q3PureRelations(rank-1);;
  mapold := List(oldpairs,p->D972B34Q3PairIndex(rank,p));;
  rels := List(oldrels,w->D972B34Q3WordEval(w,List(mapold,x->[x])));;
  kmaps := List([1..rank-1],k->[D972B34Q3PairIndex(rank,[k,rank])]);;
  for p in oldpairs do
    g := D972B34Q3PairIndex(rank,p);;
    act := D972B34Q3ArtinImages(rank-1,D972B34Q3AijBraid(p[1],p[2]));;
    for k in [1..rank-1] do
      h := D972B34Q3PairIndex(rank,[k,rank]);;
      Add(rels,D972B34Q3Reduce(Concatenation([-g,h,g],
        D972B34Q3Inv(D972B34Q3WordEval(act[k],kmaps)))));
    od;
  od;
  return rels;
end;;

D972B34Q3EvalGroupWord := function(w, gens)
  local z, x;
  z := One(gens[1]);;
  for x in w do
    if x>0 then z:=z*gens[x];; else z:=z*gens[-x]^-1;; fi;
  od;
  return z;
end;;

D972B34Q3BuildPureFp := function(rank)
  local pairs, labels, F, fg, rels, fp;
  pairs := D972B34Q3PairList(rank);;
  labels := List(pairs,p->Concatenation("a",String(p[1]),String(p[2])));;
  F := FreeGroup(labels);; fg := GeneratorsOfGroup(F);;
  rels := D972B34Q3PureRelations(rank);;
  if ForAny(rels,w->not D972B34Q3ArtinIdentity(rank,D972B34Q3ExpandPure(rank,w))) then
    Error("157de: direct FN presentation failed faithful Artin replay at PB",rank);
  fi;
  fp := F/List(rels,w->D972B34Q3EvalGroupWord(w,fg));;
  return rec(rank:=rank,pairs:=pairs,labels:=labels,relations:=rels,
    group:=fp,gens:=GeneratorsOfGroup(fp),
    artin_words:=List(pairs,p->D972B34Q3AijBraid(p[1],p[2])),
    fp_unit_words:=List([1..Length(pairs)],i->[i]),
    relation_count:=Length(rels),artin_replay:=true);
end;;

D972B34Q3AdjacentPerm := function(rank,i)
  local row,t;
  row:=[1..rank];; t:=row[i];; row[i]:=row[i+1];; row[i+1]:=t;;
  return PermList(row);
end;;

D972B34Q3BraidKernelCertificate := function(rank)
  local rels,i,j,pureWords,purePerms,permWord,adj,x,p;
  rels:=[];;
  if rank>2 then for i in [1..rank-2] do
    Add(rels,[i,i+1,i,-(i+1),-i,-(i+1)]);
  od; fi;
  if rank>3 then for i in [1..rank-1] do
    if i+2<=rank-1 then for j in [i+2..rank-1] do
      Add(rels,[i,j,-i,-j]);
    od; fi;
  od; fi;
  adj:=List([1..rank-1],i->D972B34Q3AdjacentPerm(rank,i));;
  permWord:=function(w)
    local z,y;
    z:=();;
    for y in w do z:=z*adj[AbsInt(y)];; od;
    return z;
  end;;
  if ForAny(rels,w->permWord(w)<>()) then Error("157de: braid-to-S relator drift"); fi;
  pureWords:=List(D972B34Q3PairList(rank),p->D972B34Q3AijBraid(p[1],p[2]));;
  purePerms:=List(pureWords,permWord);;
  if ForAny(purePerms,p->p<>()) then Error("157de: Aij is not pure"); fi;
  if Size(Group(adj))<>Factorial(rank) then Error("157de: braid-to-S not onto"); fi;
  return rec(rank:=rank,braid_generator_count:=rank-1,braid_relations:=rels,
    symmetric_generator_images:=List(adj,p->List([1..rank],i->i^p)),
    symmetric_image_order:=Factorial(rank),map_onto:=true,
    pure_Aij_braid_words:=pureWords,pure_Aij_permutations_identity:=true,
    kernel_identification:="Artin pure braid kernel, presented independently by the replayed Fadell-Neuwirth semidirect presentation",
    no_Reidemeister_Schreier_conversion:=true);
end;;

#############################################################################
## Derived cofaces, deletions, and their exact word identities.
#############################################################################

D972B34Q3CofaceGenerator := function(rank, slot, pair)
  local i,j,ii,jj;
  i:=pair[1];; j:=pair[2];;
  if slot=0 then return [D972B34Q3PairIndex(rank+1,[i+1,j+1])]; fi;
  if slot=rank+1 then return [D972B34Q3PairIndex(rank+1,[i,j])]; fi;
  if slot<1 or slot>rank then Error("157de: coface slot drift"); fi;
  if i=slot then
    return [D972B34Q3PairIndex(rank+1,[slot,j+1]),
      D972B34Q3PairIndex(rank+1,[slot+1,j+1])];
  elif j=slot then
    return [D972B34Q3PairIndex(rank+1,[i,slot]),
      D972B34Q3PairIndex(rank+1,[i,slot+1])];
  fi;
  ii:=i;; jj:=j;;
  if ii>slot then ii:=ii+1;; fi;
  if jj>slot then jj:=jj+1;; fi;
  return [D972B34Q3PairIndex(rank+1,[ii,jj])];
end;;

D972B34Q3Cofaces := function(rank)
  return List([0..rank+1],s->List(D972B34Q3PairList(rank),
    p->D972B34Q3CofaceGenerator(rank,s,p)));
end;;

D972B34Q3DeleteGenerator := function(rank, strand, pair)
  local i,j;
  i:=pair[1];; j:=pair[2];;
  if strand=i or strand=j then return [];; fi;
  if i>strand then i:=i-1;; fi;
  if j>strand then j:=j-1;; fi;
  return [D972B34Q3PairIndex(rank-1,[i,j])];
end;;

D972B34Q3Deletions := function(rank)
  return List([1..rank],s->List(D972B34Q3PairList(rank),
    p->D972B34Q3DeleteGenerator(rank,s,p)));
end;;

D972B34Q3ComposeMaps := function(first, second)
  return List(first,w->D972B34Q3WordEval(w,second));
end;;

D972B34Q3IdentityMap := rank -> List([1..Length(D972B34Q3PairList(rank))],i->[i]);;

D972B34Q3MapArtinOK := function(sourceRank,targetRank,map)
  return ForAll(D972B34Q3PureRelations(sourceRank),r->
    D972B34Q3ArtinIdentity(targetRank,D972B34Q3ExpandPure(targetRank,D972B34Q3WordEval(r,map))));
end;;

D972B34Q3FormulaManifest := function(arg)
  local p3,p4,p5,c34,c45,d4,d5,cosimp,ret, i,j,left,right,a18,
    k5,facecosimp,r,case;
  if Length(arg)=0 then
    p3:=D972B34Q3BuildPureFp(3);; p4:=D972B34Q3BuildPureFp(4);;
    p5:=D972B34Q3BuildPureFp(5);;
  elif Length(arg)=3 then
    p3:=arg[1];; p4:=arg[2];; p5:=arg[3];;
  else
    Error("157de: FormulaManifest expects zero or three presentation records");
  fi;
  c34:=D972B34Q3Cofaces(3);; c45:=D972B34Q3Cofaces(4);;
  d4:=D972B34Q3Deletions(4);; d5:=D972B34Q3Deletions(5);;
  if ForAny(c34,m->not D972B34Q3MapArtinOK(3,4,m)) or
     ForAny(c45,m->not D972B34Q3MapArtinOK(4,5,m)) then
    Error("157de: a derived coface is not a pure-braid homomorphism");
  fi;
  if ForAny(d4,m->not D972B34Q3MapArtinOK(4,3,m)) or
     ForAny(d5,m->not D972B34Q3MapArtinOK(5,4,m)) then
    Error("157de: a derived deletion is not a pure-braid homomorphism");
  fi;
  cosimp:=[];;
  for i in [0..4] do
    for j in [i+1..5] do
      left:=D972B34Q3ComposeMaps(c34[i+1],c45[j+1]);;
      right:=D972B34Q3ComposeMaps(c34[j],c45[i+1]);;
      if not ForAll([1..Length(left)],k->
          D972B34Q3ArtinIdentity(5,D972B34Q3ExpandPure(5,
            D972B34Q3Reduce(Concatenation(left[k],D972B34Q3Inv(right[k])))))) then
        Error("157de: cosimplicial identity drift i=",i," j=",j);
      fi;
      Add(cosimp,rec(i:=i,j:=j,holds:=true));
    od;
  od;
  ret:=[];;
  for i in [0..4] do
    if i=0 then j:=1;; elif i=4 then j:=4;; else j:=i;; fi;
    left:=D972B34Q3ComposeMaps(c34[i+1],d4[j]);;
    if left<>D972B34Q3IdentityMap(3) then Error("157de: primary retraction drift"); fi;
    Add(ret,rec(source_rank:=3,slot:=i,deleted_strand:=j,holds:=true));
    if i>0 and i<4 then
      left:=D972B34Q3ComposeMaps(c34[i+1],d4[i+1]);;
      if left<>D972B34Q3IdentityMap(3) then Error("157de: second retraction drift"); fi;
      Add(ret,rec(source_rank:=3,slot:=i,deleted_strand:=i+1,holds:=true));
    fi;
  od;
  facecosimp:=[];;
  for r in [3,4] do
    for i in [0..r+1] do
      for j in [0..r] do
        left:=D972B34Q3ComposeMaps(D972B34Q3Cofaces(r)[i+1],
          D972B34Q3Deletions(r+1)[j+1]);;
        if j=i-1 or j=i then
          right:=D972B34Q3IdentityMap(r);; case:="identity";;
        elif j<i-1 then
          right:=D972B34Q3ComposeMaps(D972B34Q3Deletions(r)[j+1],
            D972B34Q3Cofaces(r-1)[i]);; case:="d^(i-1)_after_s^j";;
        else
          right:=D972B34Q3ComposeMaps(D972B34Q3Deletions(r)[j],
            D972B34Q3Cofaces(r-1)[i+1]);; case:="d^i_after_s^(j-1)";;
        fi;
        if not ForAll([1..Length(left)],k->
            D972B34Q3ArtinIdentity(r,D972B34Q3ExpandPure(r,
              D972B34Q3Reduce(Concatenation(left[k],D972B34Q3Inv(right[k])))))) then
          Error("157de: face/coface identity drift r=",r," i=",i," j=",j);
        fi;
        Add(facecosimp,rec(source_rank:=r,slot:=i,deleted_strand:=j+1,
          case:=case,holds:=true));
      od;
    od;
  od;
  for i in [0..5] do
    if i=0 then j:=1;; elif i=5 then j:=5;; else j:=i;; fi;
    left:=D972B34Q3ComposeMaps(c45[i+1],d5[j]);;
    if left<>D972B34Q3IdentityMap(4) then Error("157de: PB5 primary retraction drift"); fi;
    Add(ret,rec(source_rank:=4,slot:=i,deleted_strand:=j,holds:=true));
    if i>0 and i<5 then
      left:=D972B34Q3ComposeMaps(c45[i+1],d5[i+1]);;
      if left<>D972B34Q3IdentityMap(4) then Error("157de: PB5 second retraction drift"); fi;
      Add(ret,rec(source_rank:=4,slot:=i,deleted_strand:=i+1,holds:=true));
    fi;
  od;
  # Literal A.18 order: phi_123, phi_234, phi_12,3,4,
  # phi_1,23,4, phi_1,2,34 = slots 4,0,1,2,3.
  a18:=List([4,0,1,2,3],s->c34[s+1]);;
  if List(a18,m->m[1])<>[[1],[4],[2,4],[1,2],[1]] or
     List(a18,m->m[3])<>[[4],[6],[6],[5,6],[4,5]] then
    Error("157de: literal A.18 row18 orientation mismatch");
  fi;
  k5:=D972B34Q3BuildK5();;
  return rec(
    convention:=rec(pair_order:="lexicographic_i_then_j",
      artin_action:="left_to_right; sigma_i: t_i->t_i*t_(i+1)*t_i^-1, t_(i+1)->t_i",
      coface_slots:="0=left endpoint, 1..r=strand doubling, r+1=right endpoint",
      deletion_strands:="one-based"),
    braid_kernel_certificates:=rec(PB3:=D972B34Q3BraidKernelCertificate(3),
      PB4:=D972B34Q3BraidKernelCertificate(4),PB5:=D972B34Q3BraidKernelCertificate(5)),
    presentations:=rec(
      PB3:=rec(pairs:=p3.pairs,labels:=p3.labels,relations:=p3.relations,
        artin_words:=p3.artin_words,fp_unit_words:=p3.fp_unit_words),
      PB4:=rec(pairs:=p4.pairs,labels:=p4.labels,relations:=p4.relations,
        artin_words:=p4.artin_words,fp_unit_words:=p4.fp_unit_words),
      PB5:=rec(pairs:=p5.pairs,labels:=p5.labels,relations:=p5.relations,
        artin_words:=p5.artin_words,fp_unit_words:=p5.fp_unit_words)),
    cofaces_3_4:=c34,cofaces_4_5:=c45,deletions_4_3:=d4,
    deletions_5_4:=d5,coface_coface_identities:=cosimp,
    face_coface_identities:=facecosimp,
    insertion_deletion_retractions:=ret,
    a18_order:=rec(names:=["phi_123","phi_234","phi_12_3_4",
      "phi_1_23_4","phi_1_2_34"],slots:=[4,0,1,2,3],maps:=a18),
    k5:=k5);
end;;

#############################################################################
## The K5 boundary: generated from noncrossing diagonals, then oriented so
## each edge occurs twice with opposite signs.
#############################################################################

D972B34Q3IsBoundaryEdge := function(d)
  return d[2]=d[1]+1 or (d[1]=1 and d[2]=6);
end;;

D972B34Q3Cross := function(a,b)
  if Length(Intersection(a,b))>0 then return false; fi;
  return (a[1]<b[1] and b[1]<a[2] and a[2]<b[2]) or
    (b[1]<a[1] and a[1]<b[2] and b[2]<a[2]);
end;;

D972B34Q3EdgeDir := function(cycle,a,b)
  local i,n;
  n:=Length(cycle);;
  for i in [1..n] do
    if cycle[i]=a and cycle[(i mod n)+1]=b then return 1; fi;
    if cycle[i]=b and cycle[(i mod n)+1]=a then return -1; fi;
  od;
  return 0;
end;;

D972B34Q3BuildK5 := function()
  local diagonals,i,j,a,b,c,vertices,edges,facets,vs,cycle,start,prev,cur,
    nexts,nxt,rawcycles,signs,queue,f,g,common,dirf,dirg,oriented,balance,
    e,idx,facetRecords;
  diagonals:=[];;
  for i in [1..5] do for j in [i+1..6] do
    if not D972B34Q3IsBoundaryEdge([i,j]) then Add(diagonals,[i,j]); fi;
  od; od;
  vertices:=[];;
  for a in [1..7] do for b in [a+1..8] do for c in [b+1..9] do
    if not D972B34Q3Cross(diagonals[a],diagonals[b]) and
       not D972B34Q3Cross(diagonals[a],diagonals[c]) and
       not D972B34Q3Cross(diagonals[b],diagonals[c]) then
      Add(vertices,[a,b,c]);
    fi;
  od; od; od;
  if Length(vertices)<>14 then Error("157de: K5 vertex count drift"); fi;
  edges:=[];;
  for a in [1..13] do for b in [a+1..14] do
    if Length(Intersection(vertices[a],vertices[b]))=2 then Add(edges,[a,b]); fi;
  od; od;
  if Length(edges)<>21 then Error("157de: K5 edge count drift"); fi;
  facets:=List([1..9],i->Filtered([1..14],a->i in vertices[a]));;
  if Number(facets,x->Length(x)=5)<>6 or Number(facets,x->Length(x)=4)<>3 then
    Error("157de: K5 facet cardinalities drift");
  fi;
  rawcycles:=[];;
  for vs in facets do
    start:=Minimum(vs);; cycle:=[start];; prev:=fail;; cur:=start;;
    while true do
      nexts:=Filtered(vs,x->x<>cur and [Minimum([cur,x]),Maximum([cur,x])] in edges
        and x<>prev);;
      if Length(cycle)=1 then nxt:=Minimum(nexts);;
      else
        nexts:=Filtered(nexts,x->x=start or not x in cycle);;
        if Length(nexts)=0 then Error("157de: K5 cycle walk stuck"); fi;
        nxt:=Minimum(nexts);;
      fi;
      if nxt=start then break; fi;
      Add(cycle,nxt);; prev:=cur;; cur:=nxt;;
      if Length(cycle)>Length(vs) then Error("157de: K5 cycle overflow"); fi;
    od;
    if Length(cycle)<>Length(vs) then Error("157de: K5 facet not a cycle"); fi;
    Add(rawcycles,cycle);
  od;
  signs:=List([1..9],x->0);; signs[1]:=1;; queue:=[1];;
  while Length(queue)>0 do
    f:=Remove(queue,1);;
    for g in [1..9] do
      if g<>f then
        common:=Intersection(facets[f],facets[g]);;
        if Length(common)=2 and [Minimum(common),Maximum(common)] in edges then
          dirf:=D972B34Q3EdgeDir(rawcycles[f],common[1],common[2]);;
          dirg:=D972B34Q3EdgeDir(rawcycles[g],common[1],common[2]);;
          if dirf=0 or dirg=0 then Error("157de: K5 edge absent from cycle"); fi;
          if signs[g]=0 then
            signs[g]:=-signs[f]*dirf*dirg;; Add(queue,g);
          elif signs[f]*dirf+signs[g]*dirg<>0 then
            Error("157de: K5 orientation inconsistency");
          fi;
        fi;
      fi;
    od;
  od;
  if 0 in signs then Error("157de: disconnected K5 facet graph"); fi;
  oriented:=[];;
  for f in [1..9] do
    if signs[f]=1 then Add(oriented,ShallowCopy(rawcycles[f]));
    else Add(oriented,Reversed(rawcycles[f])); fi;
  od;
  balance:=[];;
  for e in edges do
    Add(balance,Sum([1..9],f->D972B34Q3EdgeDir(oriented[f],e[1],e[2])));
  od;
  if ForAny(balance,x->x<>0) then Error("157de: K5 oriented boundary is nonzero"); fi;
  facetRecords:=[];;
  for f in [1..9] do
    if Length(facets[f])=5 then
      Add(facetRecords,rec(diagonal_index:=f,vertex_indices:=facets[f],
        kind:="pentagon",oriented_cycle:=oriented[f]));
    else
      Add(facetRecords,rec(diagonal_index:=f,vertex_indices:=facets[f],
        kind:="square",oriented_cycle:=oriented[f]));
    fi;
  od;
  return rec(diagonals:=diagonals,vertices:=vertices,edges:=edges,
    facets:=facetRecords,edge_boundary_coefficients:=balance,
    vertex_count:=14,edge_count:=21,pentagon_count:=6,square_count:=3,
    boundary_zero:=true);
end;;

#############################################################################
## Lossless pc receipts and map certificates.
#############################################################################

D972B34Q3Coords := function(pc,x)
  local v;
  v:=ExponentsOfPcElement(pc,x);;
  if v=fail then Error("157de: element outside declared pc group"); fi;
  return List(v,Int);
end;;

D972B34Q3PcReceipt := function(name,rank,G,marks,presentation)
  local pc,orders,powers,conj,conjinv,invs,marked,i,j,ord,cls,exp;
  pc:=Pcgs(G);; orders:=List(RelativeOrders(pc),Int);;
  if Length(pc)>D972B34Q3PcCap then Error("157de: pc generator cap exceeded"); fi;
  if ForAny(orders,x->x<>3) then Error("157de: non-3 relative order"); fi;
  powers:=List([1..Length(pc)],i->D972B34Q3Coords(pc,pc[i]^orders[i]));;
  invs:=List([1..Length(pc)],i->D972B34Q3Coords(pc,pc[i]^-1));;
  conj:=[];; conjinv:=[];;
  if Length(pc)>1 then for i in [2..Length(pc)] do for j in [1..i-1] do
    Add(conj,rec(i:=i,j:=j,coords:=D972B34Q3Coords(pc,pc[i]^pc[j])));;
    Add(conjinv,rec(i:=i,j:=j,coords:=D972B34Q3Coords(pc,pc[i]^(pc[j]^-1))));;
  od; od; fi;
  marked:=List([1..Length(marks)],i->rec(label:=presentation.labels[i],
    pair:=presentation.pairs[i],coords:=D972B34Q3Coords(pc,marks[i]),
    inverse_coords:=D972B34Q3Coords(pc,marks[i]^-1)));
  ord:=Size(G);; exp:=Exponent(G);; cls:=NilpotencyClassOfGroup(G);;
  if exp<>3 or cls>3 then Error("157de: exponent/class terminal theorem mismatch"); fi;
  return rec(name:=name,rank:=rank,order_decimal:=String(ord),
    exponent:=Int(exp),nilpotency_class:=Int(cls),generator_count:=Length(pc),
    relative_orders:=orders,power_relations:=powers,inverses:=invs,
    conjugate_relations:=conj,inverse_conjugate_relations:=conjinv,
    marked_generators:=marked,original_relations:=presentation.relations,
    original_relator_images:=List(presentation.relations,w->
      D972B34Q3Coords(pc,D972B34Q3EvalGroupWord(w,marks))),
    pcgs_internal:=pc);
end;;

D972B34Q3PublicPcReceipt := function(r)
  local z;
  z:=ShallowCopy(r);; Unbind(z.pcgs_internal);; return z;
end;;

D972B34Q3MapCertificate := function(name,kind,sourceName,targetName,
    source,sourcePc,target,targetPc,sourceMarks,targetMarks,words,extra)
  local images,h,pcimgs,i,cert;
  images:=List(words,w->D972B34Q3EvalGroupWord(w,targetMarks));;
  h:=GroupHomomorphismByImages(source,target,sourceMarks,images);;
  if h=fail then Error("157de: quotient map failed: ",name); fi;
  if ForAny([1..Length(sourceMarks)],i->Image(h,sourceMarks[i])<>images[i]) then
    Error("157de: marked map image drift: ",name);
  fi;
  pcimgs:=List(sourcePc,x->D972B34Q3Coords(targetPc,Image(h,x)));;
  cert:=rec(name:=name,kind:=kind,source:=sourceName,target:=targetName,
    generator_words:=words,target_marked_coords:=List(images,x->D972B34Q3Coords(targetPc,x)),
    source_pc_images:=pcimgs,well_defined:=true,extra:=extra,
    hom_internal:=h);
  return cert;
end;;

D972B34Q3PublicMap := function(r)
  local z;
  z:=ShallowCopy(r);; Unbind(z.hom_internal);; return z;
end;;

D972B34Q3Checkpoint := function(label,obj)
  D972B34Q3CheckedWrite(Concatenation(D972_B34_Q3_OUTPUT,".",label,".json"),obj);
end;;

#############################################################################
## Coarse-q3 no-common-quotient shortcut and the exact 27-word F2 fibre.
#############################################################################

D972B34Q3JointBlocks := function(left,leftDegree,right,rightDegree)
  local images,offset,v,j;
  images:=[];; offset:=0;;
  for v in left do
    for j in [1..leftDegree] do Add(images,offset+j^v); od;
    offset:=offset+leftDegree;;
  od;
  for v in right do
    for j in [1..rightDegree] do Add(images,offset+j^v); od;
    offset:=offset+rightDegree;;
  od;
  return PermList(images);
end;;

D972B34Q3BlockRestrict := function(p,offset,size)
  local row,j;
  row:=[];;
  for j in [1..size] do row[j]:=(offset+j)^p-offset; od;
  if Set(row)<>[1..size] then Error("157de: joint block does not close"); fi;
  return PermList(row);
end;;

D972B34Q3PermRow := function(p,n)
  return List([1..n],i->i^p);
end;;

D972B34Q3SignedFpWord := function(w)
  local e,out,i,g,n,j;
  e:=ExtRepOfObj(w);; out:=[];; i:=1;;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if n>0 then for j in [1..n] do Add(out,g); od;
    else for j in [1..-n] do Add(out,-g); od; fi;
    i:=i+2;;
  od;
  return D972B34Q3Reduce(out);
end;;

D972B34Q3CorrectionFibre := function(Q0,q0x,q0y,B2,b2x,b2y)
  local iso,isoInv,B2perm,bx,by,qdeg,jx,jy,J,proj,K,F,fg,epi,pc,records,k,pre,
    word,qperm,qorig,coords,coarseDegree,pcK,pcKWords,z,e,j,coordWord;
  if Size(B2)<>27 then Error("157de: <x12,x23> is not B(2,3) of order 27"); fi;
  iso:=IsomorphismPermGroup(B2);; isoInv:=InverseGeneralMapping(iso);;
  B2perm:=Image(iso);;
  bx:=Image(iso,b2x);; by:=Image(iso,b2y);; qdeg:=LargestMovedPoint(B2perm);;
  if qdeg<1 or Size(B2perm)<>27 then Error("157de: B(2,3) permutation model drift"); fi;
  coarseDegree:=36;;
  jx:=D972B34Q3JointBlocks([q0x],coarseDegree,[bx],qdeg);;
  jy:=D972B34Q3JointBlocks([q0y],coarseDegree,[by],qdeg);;
  J:=Group(jx,jy);;
  if Size(J)<>Size(Q0)*27 then
    Error("157de: coarse/B(2,3) marked diagonal is not the direct product");
  fi;
  proj:=GroupHomomorphismByImages(J,Q0,[jx,jy],[q0x,q0y]);;
  if proj=fail or Size(Image(proj))<>Size(Q0) then
    Error("157de: coarse projection failed");
  fi;
  K:=Kernel(proj);;
  if Size(K)<>27 then Error("157de: correction kernel order drift"); fi;
  F:=FreeGroup("q3cx","q3cy");; fg:=GeneratorsOfGroup(F);;
  epi:=GroupHomomorphismByImages(F,J,fg,[jx,jy]);;
  if epi=fail or Size(Image(epi))<>Size(J) then Error("157de: F2 diagonal epi failed"); fi;
  pc:=Pcgs(B2);; records:=[];; pcK:=Pcgs(K);; pcKWords:=[];;
  if Length(pcK)>3 then Error("157de: order-27 kernel pc length exceeds three"); fi;
  # Only the pc generators of K need an expensive free preimage in J.  Every
  # one of the 27 kernel elements is then reconstructed by its pc exponents.
  for z in pcK do
    pre:=PreImagesRepresentative(epi,z);;
    if pre=fail then Error("157de: correction pc-generator preimage missing"); fi;
    Add(pcKWords,D972B34Q3SignedFpWord(pre));;
  od;
  # This is the only full element enumeration in production; the order-27
  # kernel was proved immediately above.  Pi5, Q4 and E4 are never enumerated.
  for k in Elements(K) do
    e:=ExponentsOfPcElement(pcK,k);; coordWord:=[];;
    for j in [1..Length(e)] do
      if e[j]<0 then Error("157de: negative correction pc exponent"); fi;
      while e[j]>0 do Add(coordWord,j);; e[j]:=e[j]-1;; od;
    od;
    word:=D972B34Q3WordEval(coordWord,pcKWords);;
    if D972B34Q3EvalGroupWord(word,[jx,jy])<>k then
      Error("157de: pc-compressed correction preimage drift");
    fi;
    if D972B34Q3EvalGroupWord(word,[q0x,q0y])<>One(Q0) then
      Error("157de: correction word is not coarse-trivial");
    fi;
    qperm:=D972B34Q3BlockRestrict(k,coarseDegree,qdeg);;
    qorig:=Image(isoInv,qperm);;
    if D972B34Q3EvalGroupWord(word,[b2x,b2y])<>qorig then
      Error("157de: correction q3 image/preimage drift");
    fi;
    coords:=List(ExponentsOfPcElement(pc,qorig),Int);;
    Add(records,rec(word:=word,q_coords:=coords,
      q_permutation:=List([1..qdeg],i->i^qperm)));
  od;
  Sort(records,function(a,b) return a.q_coords<b.q_coords; end);;
  if Length(Set(List(records,r->r.q_coords)))<>27 then
    Error("157de: correction fibre q3 coordinates are not bijective");
  fi;
  return rec(records:=records,B2_internal:=B2,b2x_internal:=b2x,
    b2y_internal:=b2y,permutation_degree:=qdeg,
    certificate:=rec(order:=27,enumerated_count:=27,
      only_full_enumeration:="Elements of the proved order-27 correction kernel",
      diagonal_order_decimal:=String(Size(J)),coarse_order_decimal:=String(Size(Q0)),
      direct_product:=true,projection_kernel_order:=27,
      preimage_call_count:=Length(pcK),preimage_call_bound:=3,
      pc_compressed_preimages:=true,all_words_coarse_identity:=true,
      all_q3_coordinates_unique:=true));
end;;

D972B34Q3PP := function(xs)
  local z,i;
  if Length(xs)=0 then Error("157de: empty paper product"); fi;
  z:=One(xs[1]);;
  for i in Reversed([1..Length(xs)]) do z:=z*xs[i];; od;
  return z;
end;;

D972B34Q3MarkedSub := function(word,left,right)
  local images;
  images:=List([1..6],i->[]);; images[1]:=left;; images[4]:=right;;
  return D972B34Q3WordEval(word,images);
end;;

D972B34Q3GTComposeM0 := function(left,right)
  local ximg,yimg,newright;
  ximg:=[1];; yimg:=D972B34Q3Reduce(Concatenation(left,[2],D972B34Q3Inv(left)));;
  newright:=D972B34Q3WordEval(right,[ximg,yimg]);;
  return D972B34Q3Reduce(Concatenation(newright,left));
end;;

D972B34Q3Pairs := function(g)
  return [[g[1],g[4]],[g[4],g[6]],[D972B34Q3PP([g[2],g[4]]),g[6]],
    [D972B34Q3PP([g[1],g[2]]),D972B34Q3PP([g[5],g[6]])],
    [g[1],D972B34Q3PP([g[4],g[5]])]];
end;;

D972B34Q3HexPairs := function(x,y)
  local z,u;
  z:=D972B34Q3PP([x,y])^-1;; u:=D972B34Q3PP([y,x])^-1;;
  return [[x,y],[x,z],[y,z],[u,x],[u,y]];
end;;

D972B34Q3HexFromValues := function(values,x,y)
  local z,u,fxy,fxz,fyz,fux,fuy;
  if Length(values)<>5 then Error("157de: hex context width"); fi;
  z:=D972B34Q3PP([x,y])^-1;; u:=D972B34Q3PP([y,x])^-1;;
  fxy:=values[1];; fxz:=values[2];; fyz:=values[3];;
  fux:=values[4];; fuy:=values[5];;
  # marking m=0, lambda=1
  return [D972B34Q3PP([fxy,fxz^-1,fyz]),
    D972B34Q3PP([fux^-1,fxy^-1,fuy])];
end;;

D972B34Q3PentFromValues := function(parts)
  if Length(parts)<>5 then Error("157de: pentagon context width"); fi;
  return D972B34Q3PP([D972B34Q3PP([parts[5],parts[3]])^-1,
    parts[2],parts[4],parts[1]]);
end;;

D972B34Q3DtildeWord := function(word)
  local marked,x15,x45,a,b,c,d,e;
  marked:=List(word,n->SignInt(n)*([1,4][AbsInt(n)]));;
  x15:=[-3,-2,-1];; x45:=[-6,-5,-3];;
  a:=D972B34Q3MarkedSub(marked,x45,[6]);;
  b:=D972B34Q3MarkedSub(marked,[1],x15);;
  c:=D972B34Q3MarkedSub(marked,[4],[6]);;
  d:=D972B34Q3MarkedSub(marked,x45,x15);;
  e:=D972B34Q3MarkedSub(marked,[1],[4]);;
  return D972B34Q3Reduce(Concatenation(D972B34Q3Inv(a),D972B34Q3Inv(b),c,d,e));
end;;

D972B34Q3F2ExponentSums := function(word)
  return [Sum(Filtered(word,x->AbsInt(x)=1),SignInt),
    Sum(Filtered(word,x->AbsInt(x)=2),SignInt)];
end;;

D972B34Q3SourceWordsM0 := function(f)
  local ff,g,gs,f1234,h,x123;
  ff:=D972B34Q3WordEval(f,[[1],[4]]);;
  g:=D972B34Q3WordEval(f,[[1],[2]]);;
  gs:=D972B34Q3WordEval(f,[[4],[5]]);;
  f1234:=D972B34Q3WordEval(f,[[4,2],[6]]);;
  x123:=[2,1];; h:=D972B34Q3WordEval(f,[x123,[3]]);;
  return [[1],
    D972B34Q3Reduce(Concatenation(D972B34Q3Inv(g),[2],g)),
    D972B34Q3Reduce(Concatenation(D972B34Q3Inv(ff),D972B34Q3Inv(h),[3],h,ff)),
    D972B34Q3Reduce(Concatenation(D972B34Q3Inv(ff),[4],ff)),
    D972B34Q3Reduce(Concatenation(D972B34Q3Inv(ff),
      D972B34Q3Inv(D972B34Q3WordEval(f,[[2,1],[6,5]])),D972B34Q3Inv(gs),[5],gs,
      D972B34Q3WordEval(f,[[2,1],[6,5]]),ff)),
    D972B34Q3Reduce(Concatenation(D972B34Q3Inv(f1234),[6],f1234))];
end;;

D972B34Q3ExponentMatrix := function(words,n)
  return List(words,w->List([1..n],j->
    Sum(Filtered(w,x->AbsInt(x)=j),SignInt)));
end;;

D972B34Q3ContextTable := function(ps,corrections)
  return rec(pairs:=ps,values:=List(ps,p->
    List(corrections,c->D972B34Q3EvalGroupWord(c.word,p))));
end;;

D972B34Q3ContextBase := function(word,table)
  return List(table.pairs,p->D972B34Q3EvalGroupWord(word,p));
end;;

D972B34Q3ContextValues := function(base,table,index)
  return List([1..Length(base)],j->base[j]*table.values[j][index]);
end;;

D972B34Q3OntoCached := function(value,x,y,targetSize,keys,vals)
  local pos,answer;
  pos:=Position(keys,value);;
  if pos<>fail then return vals[pos]; fi;
  answer:=Size(Group(x,D972B34Q3PP([value^-1,y,value])))=targetSize;;
  Add(keys,value);; Add(vals,answer);; return answer;
end;;

D972B34Q3OntoQ0Cached := function(value,px,py,gx,gy,keys,vals)
  local pos,answer,vp,vg;
  pos:=Position(keys,value);;
  if pos<>fail then return vals[pos]; fi;
  vp:=D972B34Q3BlockRestrict(value,0,9);;
  vg:=D972B34Q3BlockRestrict(value,9,27);;
  # Q0=P x G9 and P is perfect while G9 is solvable, so the two full
  # projections have no common nontrivial quotient and the subdirect image is
  # the full product.  This avoids Size(Group(...)) in the 1.47M-element Q0.
  answer:=Size(Group(px,D972B34Q3PP([vp^-1,py,vp])))=504 and
    Size(Group(gx,D972B34Q3PP([vg^-1,gy,vg])))=2916;;
  Add(keys,value);; Add(vals,answer);; return answer;
end;;

D972B34Q3CanonicalPowers := function(wordsObj,px,py,gx,gy,qx,qy,correction)
  local base,all,n,stepWord,pv,gv,qv,matches,i,row,canon,coarseElt,outside,
    canonicalKeys,canonicalIndices,corrQ,B2,B2pc,canonQ,stepFibre,canonFibre,
    fibreReceipt,maxStepLength,maxCanonicalLength,identityMatches,identityRow,baseMatches,
    nineStep,nineMatches,nineRow,orbitRows;
  if wordsObj.schema<>"d972-b4-word-key-artifact/v1" or wordsObj.count<>972 then
    Error("157de: frozen roof artifact metadata drift");
  fi;
  # Evaluate every frozen coarse key exactly once.  The six power lookups below
  # use this cache; no 972-row scan performs another long-word evaluation.
  canonicalKeys:=[];; canonicalIndices:=[];;
  for i in [1..972] do
    row:=wordsObj.rows[i];;
    Add(canonicalKeys,[row[1],D972B34Q3EvalGroupWord(row[3],[px,py]),
      D972B34Q3EvalGroupWord(row[3],[gx,gy])]);;
    Add(canonicalIndices,i);;
  od;
  identityMatches:=Positions(canonicalKeys,[0,One(px),One(gx)]);;
  if Length(identityMatches)<>1 then Error("157de: frozen m=0 coarse identity row not unique"); fi;
  identityRow:=wordsObj.rows[canonicalIndices[identityMatches[1]]];;
  corrQ:=List(correction.records,r->D972B34Q3EvalGroupWord(r.word,[qx,qy]));;
  B2:=Group(qx,qy);; B2pc:=Pcgs(B2);;
  if Size(B2)<>27 or Length(Set(corrQ))<>27 then
    Error("157de: canonical power correction fibre is not all B(2,3)");
  fi;
  row:=wordsObj.rows[19];;
  if row[1]<>0 then Error("157de: row18 marking drift"); fi;
  base:=row[3];;
  baseMatches:=Positions(canonicalKeys,[0,D972B34Q3EvalGroupWord(base,[px,py]),
    D972B34Q3EvalGroupWord(base,[gx,gy])]);;
  if baseMatches<>[19] then Error("157de: frozen row18 coarse key not unique"); fi;
  qv:=D972B34Q3EvalGroupWord(base,[qx,qy]);;
  stepFibre:=Set(List(corrQ,c->qv*c));;
  if Length(stepFibre)<>27 then Error("157de: base q3 fibre is not distinct"); fi;
  all:=[rec(exponent:=1,word:=base,row_index:=19,key:=row[2],
    q3_shift_coords:=List(ExponentsOfPcElement(B2pc,One(B2)),Int),
    q3_shift_correction_index:=Position(corrQ,One(B2)),
    q3_step_fibre_rebased:=true,q3_bounded_step_fibre_size:=27,
    q3_canonical_fibre_size:=27,bounded_step_word_length:=Length(base),
    canonical_word_length:=Length(base))];;
  maxStepLength:=Length(base);; maxCanonicalLength:=Length(base);;
  for n in [2..8] do
    # Never retain the literal f^n word.  Compose once from the preceding
    # frozen canonical row, identify the next coarse roof, then canonicalize
    # again.  Fine completeness is the whole 27-element kernel fibre over that
    # coarse point, not equality with one exponentially growing representative.
    stepWord:=D972B34Q3GTComposeM0(base,all[n-1].word);;
    if Length(stepWord)>100000 then Error("157de: bounded canonical step word cap n=",n); fi;
    maxStepLength:=Maximum(maxStepLength,Length(stepWord));;
    pv:=D972B34Q3EvalGroupWord(stepWord,[px,py]);;
    gv:=D972B34Q3EvalGroupWord(stepWord,[gx,gy]);;
    qv:=D972B34Q3EvalGroupWord(stepWord,[qx,qy]);;
    matches:=Positions(canonicalKeys,[0,pv,gv]);;
    matches:=List(matches,j->canonicalIndices[j]);;
    if Length(matches)<>1 then Error("157de: powered roof canonical row not unique n=",n); fi;
    i:=matches[1];; row:=wordsObj.rows[i];; canon:=row[3];;
    maxCanonicalLength:=Maximum(maxCanonicalLength,Length(canon));;
    canonQ:=D972B34Q3EvalGroupWord(canon,[qx,qy]);;
    stepFibre:=Set(List(corrQ,c->qv*c));;
    canonFibre:=Set(List(corrQ,c->canonQ*c));;
    if Length(stepFibre)<>27 or Length(canonFibre)<>27 or stepFibre<>canonFibre then
      Error("157de: bounded-step/canonical q3 correction fibres differ n=",n);
    fi;
    fibreReceipt:=rec(q3_shift_coords:=List(ExponentsOfPcElement(B2pc,
        canonQ^-1*qv),Int),q3_step_fibre_rebased:=true,
      q3_bounded_step_fibre_size:=27,
      q3_canonical_fibre_size:=27,
      q3_shift_correction_index:=Position(corrQ,canonQ^-1*qv));;
    if fibreReceipt.q3_shift_correction_index=fail then
      Error("157de: q3 rebasing shift missing from correction fibre n=",n);
    fi;
    Add(all,rec(exponent:=n,word:=canon,row_index:=i,key:=row[2],
      q3_shift_coords:=fibreReceipt.q3_shift_coords,
      q3_shift_correction_index:=fibreReceipt.q3_shift_correction_index,
      q3_step_fibre_rebased:=true,q3_bounded_step_fibre_size:=27,
      q3_canonical_fibre_size:=27,bounded_step_word_length:=Length(stepWord),
      canonical_word_length:=Length(canon)));
  od;
  nineStep:=D972B34Q3GTComposeM0(base,all[8].word);;
  if Length(nineStep)>100000 then Error("157de: bounded canonical step word cap n=9"); fi;
  maxStepLength:=Maximum(maxStepLength,Length(nineStep));;
  pv:=D972B34Q3EvalGroupWord(nineStep,[px,py]);;
  gv:=D972B34Q3EvalGroupWord(nineStep,[gx,gy]);;
  nineMatches:=Positions(canonicalKeys,[0,pv,gv]);;
  if Length(nineMatches)<>1 then Error("157de: normalized ninth coarse row not unique"); fi;
  nineRow:=wordsObj.rows[canonicalIndices[nineMatches[1]]];;
  if nineRow<>identityRow then Error("157de: normalized GT-compose orbit does not close at nine"); fi;
  orbitRows:=Concatenation(
    [rec(exponent:=0,row_index:=canonicalIndices[identityMatches[1]],
      key:=identityRow[2],word:=identityRow[3])],
    List(all,r->rec(exponent:=r.exponent,row_index:=r.row_index,key:=r.key,word:=r.word)),
    [rec(exponent:=9,row_index:=canonicalIndices[identityMatches[1]],
      key:=identityRow[2],word:=identityRow[3])]);;
  if Length(Set(List(orbitRows{[1..9]},r->r.row_index)))<>9 then
    Error("157de: normalized GT-compose rows n=0..8 are not pairwise distinct");
  fi;
  outside:=all{[1,2,4,5,7,8]};;
  if Length(Set(List(outside,r->r.row_index)))<>6 then
    Error("157de: outside order-nine roof orbit rows are not distinct");
  fi;
  for row in outside do
    coarseElt:=D972B34Q3JointBlocks([D972B34Q3EvalGroupWord(row.word,[px,py])],9,
      [D972B34Q3EvalGroupWord(row.word,[gx,gy])],27);;
    if Order(coarseElt)<>9 then Error("157de: outside roof is not order nine"); fi;
  od;
  return rec(rows:=outside,coarse_key_cache_size:=Length(canonicalKeys),
    frozen_rows_evaluated_once:=true,canonicalized_each_step:=true,
    literal_power_words_retained:=false,bounded_step_word_cap:=100000,
    max_bounded_step_word_length:=maxStepLength,
    max_canonical_word_length:=maxCanonicalLength,
    normalized_orbit:=orbitRows,normalized_orbit_first_repeat:=9,
    normalized_orbit_n0_n8_distinct:=true,normalized_orbit_n9_identity:=true,
    outside_residues_complete_mod9:=[1,2,4,5,7,8],
    coarse_power_induction:="base compose previous canonical has the next frozen coarse key",
    fine_fibre_completeness:="E3=Q0 x B(2,3): every lift over each coarse roof is the complete 27-element right fibre");
end;;

D972B34Q3TryFactorAutoCached := function(G,x,y,sourceRows,imageRows,tag,
    cacheKeys,cacheVals,stats)
  local key,pos,ix,iy,h,answer,i;
  key:=[tag,imageRows];; pos:=Position(cacheKeys,key);;
  if pos<>fail then
    stats.small_factor_cache_hits:=stats.small_factor_cache_hits+1;;
    return cacheVals[pos];
  fi;
  stats.small_factor_bijectivity_calls:=stats.small_factor_bijectivity_calls+1;;
  ix:=Positions(sourceRows,x);; iy:=Positions(sourceRows,y);;
  if Length(ix)<>1 or Length(iy)<>1 then
    Error("157de: settlement factor marked X/Y selector drift ",tag);
  fi;
  h:=GroupHomomorphismByImages(G,G,[x,y],[imageRows[ix[1]],imageRows[iy[1]]]);;
  answer:=h<>fail and IsBijective(h);;
  if answer then
    for i in [1..6] do
      if Image(h,sourceRows[i])<>imageRows[i] then answer:=false;; break; fi;
    od;
  fi;
  Add(cacheKeys,key);; Add(cacheVals,answer);; return answer;
end;;

D972B34Q3TrySettlement := function(word,Q4,q4marks,P4,p4marks,p4pc,
    pGroup,pX,pY,gGroup,gX,gY,p4rels,cacheKeys,cacheVals,
    factorKeys,factorVals,stats)
  local sourceWords,imQ,imP,hQ,hP,hPinv,key,pos,value,F,fg,epiQ,epiP,
    qInverseWords,pInverseWords,i,j,pre,forwardPc,inversePc,abMatrix,
    structural,sourceRows,imageRows;
  sourceWords:=D972B34Q3SourceWordsM0(word);;
  abMatrix:=D972B34Q3ExponentMatrix(sourceWords,6);;
  if abMatrix<>IdentityMat(6) then
    Error("157de: settlement source is not identity on PB4 abelianization");
  fi;
  imQ:=List(sourceWords,w->D972B34Q3EvalGroupWord(w,q4marks));;
  imP:=List(sourceWords,w->D972B34Q3EvalGroupWord(w,p4marks));;
  key:=[imQ,imP];; pos:=Position(cacheKeys,key);;
  if pos<>fail then
    if cacheVals[pos]=fail then return fail; fi;
    value:=ShallowCopy(cacheVals[pos]);; value.source_words:=sourceWords;;
    return value;
  fi;
  stats.structural_settlement_tests:=stats.structural_settlement_tests+1;;
  structural:=not ForAny(p4rels,r->not IsOne(D972B34Q3EvalGroupWord(r,imP)));;
  if structural then
    for i in [0..3] do
      sourceRows:=List(q4marks,g->D972B34Q3BlockRestrict(g,9*i,9));;
      imageRows:=List(imQ,g->D972B34Q3BlockRestrict(g,9*i,9));;
      if not D972B34Q3TryFactorAutoCached(pGroup,pX,pY,sourceRows,imageRows,
          Concatenation("P",String(i+1)),factorKeys,factorVals,stats) then
        structural:=false;; break;
      fi;
      sourceRows:=List(q4marks,g->D972B34Q3BlockRestrict(g,36+27*i,27));;
      imageRows:=List(imQ,g->D972B34Q3BlockRestrict(g,36+27*i,27));;
      if not D972B34Q3TryFactorAutoCached(gGroup,gX,gY,sourceRows,imageRows,
          Concatenation("G9_",String(i+1)),factorKeys,factorVals,stats) then
        structural:=false;; break;
      fi;
    od;
  fi;
  if not structural then
    Add(cacheKeys,key);; Add(cacheVals,fail);; return fail;
  fi;
  # The small-factor test gives an ambient P^4 x G9^4 automorphism.  Every
  # image is a word in the six H9 generators, hence its restriction is an
  # injective endomorphism of finite H9 and therefore an automorphism.  The
  # PB4 relator replay plus exponent-three verbal descent and the identity
  # Frattini matrix give the Pi4 automorphism by Burnside's basis theorem.
  # Run each old global test only once, on the first structural witness, as an
  # assertion and to export inverse/preimage receipts.
  if stats.global_Q4_bijectivity_calls<>0 or stats.global_Pi4_bijectivity_calls<>0 then
    Error("157de: repeated global settlement assertion");
  fi;
  stats.global_Q4_bijectivity_calls:=stats.global_Q4_bijectivity_calls+1;;
  hQ:=GroupHomomorphismByImages(Q4,Q4,q4marks,imQ);;
  if hQ=fail or not IsBijective(hQ) then
    Error("157de: structural/global Q4 settlement mismatch");
  fi;
  stats.global_Pi4_bijectivity_calls:=stats.global_Pi4_bijectivity_calls+1;;
  hP:=GroupHomomorphismByImages(P4,P4,p4marks,imP);;
  if hP=fail or not IsBijective(hP) then
    Error("157de: structural/global Pi4 settlement mismatch");
  fi;
  hPinv:=InverseGeneralMapping(hP);;
  forwardPc:=List(p4pc,x->D972B34Q3Coords(p4pc,Image(hP,x)));;
  inversePc:=List(p4pc,x->D972B34Q3Coords(p4pc,Image(hPinv,x)));;
  F:=FreeGroup(6);; fg:=GeneratorsOfGroup(F);;
  epiQ:=GroupHomomorphismByImages(F,Q4,fg,imQ);;
  epiP:=GroupHomomorphismByImages(F,P4,fg,imP);;
  if epiQ=fail or epiP=fail then Error("157de: settlement image epi failed"); fi;
  qInverseWords:=[];; pInverseWords:=[];;
  for i in [1..6] do
    pre:=PreImagesRepresentative(epiQ,q4marks[i]);;
    if pre=fail then Error("157de: Q4 settlement inverse word missing"); fi;
    Add(qInverseWords,D972B34Q3SignedFpWord(pre));;
    pre:=PreImagesRepresentative(epiP,p4marks[i]);;
    if pre=fail then Error("157de: Pi4 settlement inverse word missing"); fi;
    Add(pInverseWords,D972B34Q3SignedFpWord(pre));;
  od;
  value:=rec(source_words:=sourceWords,Q4_bijective:=true,
    Pi4_q3_bijective:=true,pullback_direct_product_automorphism:=true,
    Pi4_frattini_matrix:=abMatrix,
    Pi4_frattini_quotient:="PB4_ab mod 3 = (C3)^6",
    Pi4_automorphism_theorem:="Burnside basis theorem: a finite p-group endomorphism inducing an automorphism on G/Phi(G) is an automorphism",
    Q4_inverse_words:=qInverseWords,Pi4_inverse_words:=pInverseWords,
    Pi4_forward_pc_images:=forwardPc,Pi4_inverse_pc_images:=inversePc,
    independent_bijectivity_certificate:=
      "inverse words generate every coarse marked generator; forward/inverse pc homomorphisms compose on Pi4 pc generators",
    quotient_diagram:="C4=1, hence component automorphisms induce E4=Q4 x Pi4[3]");;
  Add(cacheKeys,key);; Add(cacheVals,value);; return value;
end;;

D972B34Q3DirectScan := function(powers,correction,Q0,q0x,q0y,Q4,q4marks,
    B2,b2x,b2y,P4,p4marks,p4pc,dG9)
  local corr,hexQ0,hexB2,pentQ4,pentP4,dB2,sizeB2,ontoQKeys,
    ontoQVals,ontoBKeys,ontoBVals,solutions,powerRows,pow,baseHQ,baseHB,basePQ,
    basePP,baseQ,counts,i,cand,hq,hb,pq,pp,vQ,vB,charm,roof,hexQV,hexBV,pentQV,
    pentPV,dword,transport,ontoQ,ontoB,settle,pre,accepted,total,exps,
    dtildeApplicable,dtildePass,settleKeys,settleVals,powerRecord,gates,
    pX,pY,gX,gY,pGroup,gGroup,p4rels,factorKeys,factorVals,settleStats,
    settlementContract,corrExps,powExps;
  corr:=correction.records;;
  hexQ0:=D972B34Q3ContextTable(D972B34Q3HexPairs(q0x,q0y),corr);;
  hexB2:=D972B34Q3ContextTable(D972B34Q3HexPairs(b2x,b2y),corr);;
  pentQ4:=D972B34Q3ContextTable(D972B34Q3Pairs(q4marks),corr);;
  pentP4:=D972B34Q3ContextTable(D972B34Q3Pairs(p4marks),corr);;
  dB2:=NormalClosure(B2,Subgroup(B2,[Comm(b2x,b2y)]));;
  sizeB2:=Size(B2);;
  pX:=D972B34Q3BlockRestrict(q0x,0,9);; pY:=D972B34Q3BlockRestrict(q0y,0,9);;
  gX:=D972B34Q3BlockRestrict(q0x,9,27);; gY:=D972B34Q3BlockRestrict(q0y,9,27);;
  pGroup:=Group(pX,pY);; gGroup:=Group(gX,gY);; p4rels:=D972B34Q3PureRelations(4);;
  corrExps:=List(corr,r->D972B34Q3F2ExponentSums(r.word));;
  ontoQKeys:=[];; ontoQVals:=[];; ontoBKeys:=[];; ontoBVals:=[];;
  settleKeys:=[];; settleVals:=[];;
  factorKeys:=[];; factorVals:=[];;
  settleStats:=rec(structural_settlement_tests:=0,
    small_factor_bijectivity_calls:=0,small_factor_cache_hits:=0,
    global_Q4_bijectivity_calls:=0,global_Pi4_bijectivity_calls:=0);;
  settlementContract:=rec(
    checked_for_every_onto_candidate:=true,
    source_abelianization_matrix:=IdentityMat(6),
    Pi4_frattini_quotient:="PB4_ab mod 3 = (C3)^6",
    Pi4_automorphism_theorem:="Burnside basis theorem: a finite p-group endomorphism inducing an automorphism on G/Phi(G) is an automorphism",
    Pi4_relation_count:=11,
    Pi4_descent:="PB4 relators replay in exponent-three Pi4, so the verbal quotient receives the endomorphism",
    Q4_factor_method:="four P and four G9 marked factor automorphisms; H9 is invariant because all six images are H9 words",
    global_Q4_and_Pi4_assertions_at_most_once:=true);;
  solutions:=[];; powerRows:=[];; total:=0;;
  gates:=rec(roof:=[],charming:=[],hexagon:=[],pentagon:=[],
    dtilde_applicable:=[],dtilde_pass:=[],onto:=[],
    settlement_tested:=[],settled:=[]);;
  for pow in powers.rows do
    baseHQ:=D972B34Q3ContextBase(pow.word,hexQ0);;
    baseQ:=baseHQ[1];;
    baseHB:=D972B34Q3ContextBase(pow.word,hexB2);;
    basePQ:=D972B34Q3ContextBase(pow.word,pentQ4);;
    basePP:=D972B34Q3ContextBase(pow.word,pentP4);;
    powExps:=D972B34Q3F2ExponentSums(pow.word);;
    counts:=rec(total:=0,roof:=0,charming:=0,hexagon:=0,pentagon:=0,
      dtilde_applicable:=0,dtilde_pass:=0,onto:=0,settled:=0);;
    for i in [1..Length(corr)] do
      counts.total:=counts.total+1;; total:=total+1;;
      cand:=fail;;
      hq:=D972B34Q3ContextValues(baseHQ,hexQ0,i);;
      hb:=D972B34Q3ContextValues(baseHB,hexB2,i);;
      pq:=D972B34Q3ContextValues(basePQ,pentQ4,i);;
      pp:=D972B34Q3ContextValues(basePP,pentP4,i);;
      vQ:=hq[1];; vB:=hb[1];;
      roof:=vQ=baseQ;;
      if roof then counts.roof:=counts.roof+1;; Add(gates.roof,total);; fi;
      charm:=D972B34Q3BlockRestrict(vQ,9,27) in dG9 and vB in dB2;;
      if roof and charm then counts.charming:=counts.charming+1;;
        Add(gates.charming,total);; fi;
      hexQV:=D972B34Q3HexFromValues(hq,q0x,q0y);;
      hexBV:=D972B34Q3HexFromValues(hb,b2x,b2y);;
      if roof and charm and ForAll(Concatenation(hexQV,hexBV),IsOne) then
        counts.hexagon:=counts.hexagon+1;;
        Add(gates.hexagon,total);;
      else continue; fi;
      pentQV:=D972B34Q3PentFromValues(pq);; pentPV:=D972B34Q3PentFromValues(pp);;
      if IsOne(pentQV) and IsOne(pentPV) then counts.pentagon:=counts.pentagon+1;;
        Add(gates.pentagon,total);;
      else continue; fi;
      # PENT-FORM' identifies Dtilde with the direct pentagon only for this
      # raw representative when its two free exponent sums vanish.  Original
      # B4 charmingness is derived-subgroup membership of the coset and does
      # not imply that raw-word condition.  Direct A.18 pentagon above is the
      # terminal gate; Dtilde is a nullable diagnostic canary only.
      exps:=powExps+corrExps[i];;
      dtildeApplicable:=exps=[0,0];; dtildePass:=fail;; dword:=fail;;
      if dtildeApplicable then
        cand:=D972B34Q3Reduce(Concatenation(pow.word,corr[i].word));;
        counts.dtilde_applicable:=counts.dtilde_applicable+1;;
        Add(gates.dtilde_applicable,total);;
        dword:=D972B34Q3DtildeWord(cand);;
        dtildePass:=D972B34Q3EvalGroupWord(dword,q4marks)=pentQV and
          D972B34Q3EvalGroupWord(dword,p4marks)=pentPV;;
        if dtildePass then counts.dtilde_pass:=counts.dtilde_pass+1;;
          Add(gates.dtilde_pass,total);; fi;
      fi;
      ontoQ:=D972B34Q3OntoQ0Cached(vQ,pX,pY,gX,gY,ontoQKeys,ontoQVals);;
      ontoB:=D972B34Q3OntoCached(vB,b2x,b2y,sizeB2,ontoBKeys,ontoBVals);;
      if ontoQ and ontoB then counts.onto:=counts.onto+1;;
        Add(gates.onto,total);; else continue; fi;
      Add(gates.settlement_tested,total);;
      if cand=fail then cand:=D972B34Q3Reduce(Concatenation(pow.word,corr[i].word));; fi;
      settle:=D972B34Q3TrySettlement(cand,Q4,q4marks,P4,p4marks,p4pc,
        pGroup,pX,pY,gGroup,gX,gY,p4rels,settleKeys,settleVals,
        factorKeys,factorVals,settleStats);;
      if settle=fail then continue; fi;
      counts.settled:=counts.settled+1;;
      Add(gates.settled,total);;
      Add(solutions,rec(exponent:=pow.exponent,roof_row_index:=pow.row_index,
        roof_key:=pow.key,correction_index:=i,correction_q_coords:=corr[i].q_coords,
        correction_word:=corr[i].word,typed_source_word:=cand,
        arithmetic_outside_by_index_three:=true,
        exponent_not_divisible_by_three:=(pow.exponent mod 3<>0),
        marking_m:=0,lambda:=1,roof_reduction_exact:=true,charming:=true,
        hexagon_exact:=true,pentagon_exact:=true,
        dtilde_diagnostic:=rec(applicable:=dtildeApplicable,value:=dtildePass,
          raw_exponent_sums:=exps,word:=dword,terminal_gate:=false),
        onto_Q0:=true,onto_B2_q3:=true,settlement:=settle));
      powerRecord:=rec(exponent:=pow.exponent,row_index:=pow.row_index,key:=pow.key,
        fibre_size:=27,evaluated_candidates:=counts.total,
        progressive_counts:=counts);;
      Add(powerRows,powerRecord);;
      return rec(universe_preregistered:=true,outside_exponents:=[1,2,4,5,7,8],
        correction_fibre_size:=27,total_candidates:=162,evaluated_candidates:=total,
        power_records:=powerRows,solutions:=solutions,solution_count:=1,
        exhaustive:=false,stop_reason:="FIRST_TYPED_WITNESS",
        gate_pass_indices:=gates,
        frozen_roof_key_cache_size:=powers.coarse_key_cache_size,
        frozen_rows_evaluated_once:=powers.frozen_rows_evaluated_once,
        fixed_context_cache:=true,settlement_image_cache_size:=Length(settleKeys),
        settlement_only_after_word_gates:=true,
        settlement_crosscheck_contract:=settlementContract,
        settlement_performance:=settleStats);
    od;
    Add(powerRows,rec(exponent:=pow.exponent,row_index:=pow.row_index,key:=pow.key,
      fibre_size:=27,evaluated_candidates:=counts.total,progressive_counts:=counts));
  od;
  if total<>162 then Error("157de: outside roof correction universe is not 6*27"); fi;
  return rec(universe_preregistered:=true,outside_exponents:=[1,2,4,5,7,8],
    correction_fibre_size:=27,total_candidates:=162,power_records:=powerRows,
    evaluated_candidates:=total,solutions:=solutions,solution_count:=0,
    exhaustive:=true,stop_reason:="ALL_162_EXHAUSTED",
    gate_pass_indices:=gates,
    frozen_roof_key_cache_size:=powers.coarse_key_cache_size,
    frozen_rows_evaluated_once:=powers.frozen_rows_evaluated_once,
    fixed_context_cache:=true,settlement_image_cache_size:=Length(settleKeys),
    settlement_only_after_word_gates:=true,
    settlement_crosscheck_contract:=settlementContract,
    settlement_performance:=settleStats);
end;;

#############################################################################
## Tiny self-test: no production PB5 construction.
#############################################################################

D972B34Q3SelfTest := function()
  local f,c34,c45,d4,m,small,q,Q,smoke,first,second,raw;
  D972B34Q3CheckedIoSelftestMarkerCount:=0;;
  f:=D972B34Q3FormulaManifest();;
  if D972B34Q3Digest(f)<>D972B34Q3ExpectedFormulaSHA then
    Error("157de selftest: cross-language formula digest drift");
  fi;
  if f.presentations.PB3.relations<>D972B34Q3PureRelations(3) then
    Error("157de selftest: relation reconstruction drift");
  fi;
  if f.k5.vertex_count<>14 or not f.k5.boundary_zero then
    Error("157de selftest: K5 drift");
  fi;
  if LoadPackage("anupq")<>true then Error("157de selftest: ANUPQ absent"); fi;
  if PackageInfo("anupq")[1].Version<>"3.3.3" then
    Error("157de selftest: ANUPQ version drift");
  fi;
  small:=FreeGroup("x","y");;
  q:=PqEpimorphism(small : Prime:=3,ClassBound:=4,Exponent:=3);;
  if q=fail then Error("157de selftest: PqEpimorphism failed"); fi;
  Q:=Image(q);;
  if Size(Q)<>27 or Exponent(Q)<>3 or NilpotencyClassOfGroup(Q)<>2 then
    Error("157de selftest: B(2,3) terminal canary drift");
  fi;
  smoke:="ci/out/d972_b34_q3_checked_io_selftest.json";;
  first:=rec(schema:="d972-b34-q3-checked-io-selftest/v1",replace:=false,value:=1);;
  second:=rec(schema:="d972-b34-q3-checked-io-selftest/v1",replace:=true,value:=2);;
  D972B34Q3CheckedWrite(smoke,first);;
  D972B34Q3CheckedWrite(smoke,second);;
  if not IsExistingFile(smoke) then
    Error("157dh selftest: checked-write smoke output missing");
  fi;
  raw:=StringFile(smoke);;
  if raw<>Concatenation(D972B34Q3Json(second),"\n") or
     raw=Concatenation(D972B34Q3Json(first),"\n") then
    Error("157dh selftest: checked replacement readback drift");
  fi;
  RemoveFile(smoke);;
  if IsExistingFile(smoke) then Error("157de selftest: smoke cleanup failed"); fi;
  D972B34Q3CheckedIoSelftestMarkerCount:=
    D972B34Q3CheckedIoSelftestMarkerCount+1;;
  Print(D972B34Q3CheckedIoSelftestMarker,"\n");;
  if IsBoundGlobal("FlushAllStreams") then FlushAllStreams(); fi;
  Print("B34_Q3_MANIFEST_READY_FOR_GHA selftest=true formulas_sha256=",
    D972B34Q3Digest(f),"\n");
end;;

#############################################################################
## Full bounded construction.
#############################################################################

D972B34Q3Run := function()
  local t,pins,p3,p4,p5,formula,formulaSha,qmap,Q5,m5,idx4,idx3,Q4,Q3,m4,m3,
    pc5,pc4,pc3,pub5,pub4,pub3,d54,d43,h54,h43,c34,c45,cof34,cof45,
    dels54,dels43,maps,slot,strand,cp,receipt,construction,typedBoundary,
    formulaCore,sourceDigest,coarseQ4Marks,CoarseQ4,H9,Q0,q0x,q0y,abQ4,
    abH9,abG9,abQ0,shortGate,wordsObj,B2,b2x,b2y,correction,powers,directScan,
    terminal,status,chiefFox,selectedSolution,coarseModels,correctionPublic,r,
    endpointReceipt,derivedH9,ins43;
  t:=Runtime();;
  pins:=rec(
    # 459c... is the frozen mathematical-predicate snapshot.  The live path
    # may receive an I/O-only successor and is never loaded by this lane.
    frozen_157da_producer:=rec(path:=D972B34Q3Frozen157daProducer,
      sha256:=D972B34Q3Frozen157daProducerSHA),
    frozen_157da_checker:=D972B34Q3RequireSHA(D972B34Q3Frozen157daChecker,
      D972B34Q3Frozen157daCheckerSHA,"frozen 157da checker"),
    row18_producer:=D972B34Q3RequireSHA(D972B34Q3Row18Source,D972B34Q3Row18SourceSHA,"row18 producer"),
    row18_checker:=D972B34Q3RequireSHA(D972B34Q3Row18Checker,D972B34Q3Row18CheckerSHA,"row18 checker"),
    phase2b_receipt:=D972B34Q3RequireSHA(D972B34Q3Phase2b,D972B34Q3Phase2bSHA,"phase2b receipt"),
    frozen_word_artifact:=D972B34Q3RequireSHA(D972B34Q3Words,D972B34Q3WordsSHA,"word artifact"),
    row18_core:=D972B34Q3RequireSHA(D972B34Q3Core,D972B34Q3CoreSHA,"row18 v2 core"));;
  t:=D972B34Q3Phase("pins",t);;
  p3:=D972B34Q3BuildPureFp(3);; p4:=D972B34Q3BuildPureFp(4);;
  p5:=D972B34Q3BuildPureFp(5);;
  formula:=D972B34Q3FormulaManifest(p3,p4,p5);; formulaSha:=D972B34Q3Digest(formula);;
  if formulaSha<>D972B34Q3ExpectedFormulaSHA then
    Error("157de: cross-language formula digest drift: ",formulaSha);
  fi;
  if [p3.relation_count,p4.relation_count,p5.relation_count]<>[2,11,35] then
    Error("157de: FN presentation relation counts drift");
  fi;
  D972B34Q3Checkpoint("presentation",rec(schema:=D972B34Q3Schema,phase:="presentation",
    formula_sha256:=formulaSha,PB5_generator_count:=10,PB5_relation_count:=35,
    artin_faithful_replay:=true));;
  t:=D972B34Q3Phase("presentation",t);;
  # Reconstruct the pinned six-generator coarse joint target once.  This is
  # Q4=im(PB4 -> P^4 x H9), not the ambient E^4 source used by row18-v2.
  D972_BD_MODE:="full";;
  D972_BD_OUTPUT:=Concatenation(D972_B34_Q3_OUTPUT,".row18_core.json");;
  Read(D972B34Q3Core);
  coarseQ4Marks:=List([1..6],i->D972B34Q3JointBlocks(D972BDTuplePRows[i],9,
    D972BDTupleG9Rows[i],27));;
  CoarseQ4:=Group(coarseQ4Marks);; H9:=D972BDG9Image;;
  q0x:=D972B34Q3JointBlocks([D972BDPX],9,[D972BDX9],27);;
  q0y:=D972B34Q3JointBlocks([D972BDPY],9,[D972BDY9],27);;
  Q0:=Group(q0x,q0y);;
  if Size(Q0)<>Size(D972BDP)*Size(D972BDG9) then
    Error("157de: coarse PB3 Q0 is not P direct-product G9");
  fi;
  if Size(CoarseQ4)<>Size(D972BDP)^4*Size(H9) then
    Error("157de: actual six-generator Q4 is not P^4 direct-product H9");
  fi;
  if ForAny(coarseQ4Marks,g->ForAny([0..3],i->
       not (D972B34Q3BlockRestrict(g,9*i,9) in D972BDP))) then
    Error("157de: coarse Q4 marked P block lies outside P");
  fi;
  if ForAny(D972BDTupleG9Gens,g->ForAny([0..3],i->
       not (D972B34Q3BlockRestrict(g,27*i,27) in D972BDG9))) then
    Error("157de: H9 marked block lies outside G9");
  fi;
  # One derived computation on actual H9 suffices.  G9's already-pinned core
  # series is 2916 -> 729 -> 1; no second DerivedSubgroup or any
  # AbelianInvariants call is needed.
  derivedH9:=DerivedSubgroup(H9);;
  if Size(derivedH9)<>3^24 or QuoInt(Size(H9),Size(derivedH9))<>32 then
    Error("157de: H9 derived/order shortcut drift");
  fi;
  if D972BDG9SeriesOrders<>[2916,729,1] then
    Error("157de: pinned G9 derived series drift");
  fi;
  abH9:=rec(name:="H9_actual_six_generator_image",order_decimal:=String(Size(H9)),
    derived_order_decimal:=String(Size(derivedH9)),abelianization_order:=32,
    quotient_order:=32,coprime_to_3:=true,three_primary_trivial:=true,
    computation:="one actual DerivedSubgroup(H9); no AbelianInvariants");;
  abG9:=rec(name:="G9",order_decimal:=String(Size(D972BDG9)),
    derived_order_decimal:="729",abelianization_order:=4,quotient_order:=4,
    coprime_to_3:=true,three_primary_trivial:=true,
    computation:="reused pinned core DerivedSeries orders 2916,729,1");;
  abQ4:=rec(name:="coarse_Q4_joint_P4_H9",
    order_decimal:=String(Size(CoarseQ4)),
    derived_order_decimal:=String(Size(D972BDP)^4*
      QuoInt(Size(H9),abH9.abelianization_order)),
    abelianization_order:=abH9.abelianization_order,quotient_order:=32,
    coprime_to_3:=true,
    three_primary_trivial:=abH9.three_primary_trivial,computed_once:=true,
    reduction_proof:="Q4=P^4 x H9 and P=PSL(2,8) is perfect; Q4_ab=H9_ab");;
  abQ0:=rec(name:="coarse_Q0_P_times_G9",order_decimal:=String(Size(Q0)),
    derived_order_decimal:=String(Size(D972BDP)*
      QuoInt(Size(D972BDG9),abG9.abelianization_order)),
    abelianization_order:=abG9.abelianization_order,quotient_order:=4,
    coprime_to_3:=true,
    three_primary_trivial:=abG9.three_primary_trivial,computed_once:=true,
    reduction_proof:="Q0=P x G9 and P=PSL(2,8) is perfect; Q0_ab=G9_ab");;
  coarseModels:=rec(
    Q4:=rec(degree:=144,order_decimal:=String(Size(CoarseQ4)),
      marked_permutations:=List(coarseQ4Marks,g->D972B34Q3PermRow(g,144))),
    H9:=rec(degree:=108,order_decimal:=String(Size(H9)),
      marked_permutations:=List(D972BDTupleG9Gens,g->D972B34Q3PermRow(g,108))),
    Q0:=rec(degree:=36,order_decimal:=String(Size(Q0)),
      marked_permutations:=List([q0x,q0y],g->D972B34Q3PermRow(g,36))),
    G9:=rec(degree:=27,order_decimal:=String(Size(D972BDG9)),
      marked_permutations:=List([D972BDX9,D972BDY9],g->D972B34Q3PermRow(g,27))),
    P:=rec(degree:=9,order_decimal:=String(Size(D972BDP)),perfect:=true,
      marked_permutations:=List([D972BDPX,D972BDPY],g->D972B34Q3PermRow(g,9))));;
  shortGate:=rec(
    Q4:=abQ4,H9:=abH9,G9:=abG9,Q0:=abQ0,
    theorem:="a nontrivial finite 3-group quotient has a C3 quotient; therefore absence of 3-primary abelianization forbids every nontrivial common quotient with Pi_r[3]",
    Q4_common_q3_quotient_trivial:=abQ4.three_primary_trivial,
    Q0_common_q3_quotient_trivial:=abQ0.three_primary_trivial,
    actual_Q4_generator_source:="six marked joint (D972BDTuplePRows,D972BDTupleG9Rows), not ambient E^4",
    all_6x4_Q4_P_blocks_in_P:=true,
    all_6x4_H9_blocks_in_G9:=true,
    Q4_ab_reduced_to_H9_by_perfect_factor:=true,
    Q0_ab_reduced_to_G9_by_perfect_factor:=true,
    independent_nakayama_certificate:=rec(
      G9_derived_order:=729,G9_derived_structure:="C9^3",
      H9_derived_ambient:="(G9')^4 = (Z/9)^12",
      witness_generation:="all pair commutators of the six marked H9 generators and their six-generator conjugation orbit",
      mod3_span_rank:=12,nakayama_full_Z9_module:=true,
      checker_seed_commutator_count:=15,checker_module_action_cap:=72,
      checker_requires_invariant_span:=true,
      independently_reconstructed_from_marked_permutations_by_checker:=true),
    abelian_invariants_calls:=0,derived_subgroup_calls:=1,
    G9_derived_series_reused_from_core:=true,
    repeated_group_reconstruction:=false);;
  D972B34Q3Checkpoint("coarse_common_quotient_gate",rec(schema:=D972B34Q3Schema,
    phase:="coarse_common_quotient_gate",short_gate:=shortGate));;
  t:=D972B34Q3Phase("coarse_common_quotient_gate",t);;
  if not abQ4.three_primary_trivial or not abQ0.three_primary_trivial then
    Error("157de: frozen coarse no-common-C3 gate drift");
  fi;
  if LoadPackage("anupq")<>true then Error("157de: ANUPQ package unavailable"); fi;
  if PackageInfo("anupq")[1].Version<>"3.3.3" then
    Error("157de: ANUPQ version drift: ",PackageInfo("anupq")[1].Version);
  fi;
  Print("D972_B34_Q3_HEAVY_BEGIN operation=PqEpimorphism_PB4 prime=3 class_bound=4 exponent=3 pc_cap=",
    D972B34Q3PcCap,"\n");;
  if IsBoundGlobal("FlushAllStreams") then FlushAllStreams(); fi;
  qmap:=PqEpimorphism(p4.group : Prime:=3,ClassBound:=4,Exponent:=3);;
  if qmap=fail then
    receipt:=rec(schema:=D972B34Q3Schema,status:="B34_Q3_UNKNOWN_RESOURCE",
      terminal_token:="B34_Q3_UNKNOWN_RESOURCE",phase:="PB4_ANUPQ",
      reason:="PqEpimorphism returned fail",q_level:=3,roof_power_a_mod_9:=fail,
      pins:=pins,formulas:=formula,formula_sha256:=formulaSha,
      short_common_quotient_gate:=shortGate,coarse_models:=coarseModels,
      production_anupq_calls:=1,anupq_group:="PB4 only",
      PB5_constructions:=0,PB3_Pq_calls:=0,
      no_mathematical_obstruction_claimed:=true);;
    D972B34Q3CheckedWrite(D972_B34_Q3_OUTPUT,receipt);;
    Print("B34_Q3_UNKNOWN_RESOURCE phase=PB4_ANUPQ\n");; return;
  fi;
  Q4:=Image(qmap);; m4:=List(p4.gens,g->Image(qmap,g));;
  if Exponent(Q4)<>3 or NilpotencyClassOfGroup(Q4)>3 then
    Error("157de: PB4 exponent-three terminal-class drift");
  fi;
  if Size(Group(m4))<>Size(Q4) then
    Error("157de: marked PB4 images do not generate Pi4[3]");
  fi;
  D972B34Q3Checkpoint("pb4_summary",rec(schema:=D972B34Q3Schema,
    phase:="PB4_q3_summary",order_decimal:=String(Size(Q4)),
    exponent:=Exponent(Q4),nilpotency_class:=NilpotencyClassOfGroup(Q4),
    formula_sha256:=formulaSha,anupq_group:="PB4 only"));;
  t:=D972B34Q3Phase("PB4_q3_summary",t);;
  idx3:=List(p3.pairs,p->Position(p4.pairs,p));;
  if idx3<>[1,2,4] then Error("157de: PB3 endpoint insertion indices drift"); fi;
  m3:=m4{idx3};; Q3:=Group(m3);;
  pc4:=D972B34Q3PcReceipt("Pi4[3]",4,Q4,m4,p4);;
  pub4:=D972B34Q3PublicPcReceipt(pc4);;
  pc3:=D972B34Q3PcReceipt("Pi3[3]",3,Q3,m3,p3);;
  pub3:=D972B34Q3PublicPcReceipt(pc3);;
  d43:=D972B34Q3Deletions(4)[4];;
  h43:=D972B34Q3MapCertificate("delete_4_3_4","deletion","Pi4[3]","Pi3[3]",
    Q4,pc4.pcgs_internal,Q3,pc3.pcgs_internal,m4,m3,d43,rec(strand:=4));;
  ins43:=GroupHomomorphismByImages(Q3,Q4,m3,m4{idx3});;
  if ins43=fail then Error("157de: endpoint insertion homomorphism failed"); fi;
  if ForAny(pc3.pcgs_internal,
       x->Image(h43.hom_internal,Image(ins43,x))<>x) then
    Error("157de: deletion after endpoint insertion is not identity");
  fi;
  endpointReceipt:=rec(status:="PB4_DIRECT_ENDPOINT_RETRACTION",
    insertion_pair_indices:=idx3,
    insertion_target_marked_coords:=List(m4{idx3},
      x->D972B34Q3Coords(pc4.pcgs_internal,x)),
    insertion_source_pc_images:=List(pc3.pcgs_internal,
      x->D972B34Q3Coords(pc4.pcgs_internal,Image(ins43,x))),
    deletion:=D972B34Q3PublicMap(h43),
    deletion_after_insertion_on_pc_identity:=true,
    insertion_after_deletion_fixes_endpoint_image:=true,
    theorem:="i^-1 N_4(3)=N_3(3)",
    PB3_Pq_calls:=0,Pi3_recovered_as_endpoint_image:=true);;
  D972B34Q3Checkpoint("pb4_pb3_light",rec(schema:=D972B34Q3Schema,
    phase:="PB4_direct_PB3_endpoint_image",PB4:=pub4,PB3:=pub3,
    endpoint_retraction:=endpointReceipt,
    exactness_theorem:="i^-1 N_4(3)=N_3(3)"));;
  t:=D972B34Q3Phase("PB4_PB3_light_collectors",t);;
  # The no-common-quotient gate makes E3=Q0 x Pi3[3] and
  # E4=Q4 x Pi4[3].  The actual coarse-trivial F2 fibre is therefore the
  # order-27 kernel over B(2,3)=<A12,A23> inside Pi3[3].
  B2:=Group(m3[1],m3[3]);; b2x:=m3[1];; b2y:=m3[3];;
  correction:=D972B34Q3CorrectionFibre(Q0,q0x,q0y,B2,b2x,b2y);;
  for r in correction.records do
    r.ambient_Pi3_coords:=D972B34Q3Coords(pc3.pcgs_internal,
      D972B34Q3EvalGroupWord(r.word,[m3[1],m3[3]]));;
  od;
  correctionPublic:=rec(certificate:=correction.certificate,
    records:=correction.records);;
  wordsObj:=JsonStringToGap(StringFile(D972B34Q3Words));;
  powers:=D972B34Q3CanonicalPowers(wordsObj,D972BDPX,D972BDPY,D972BDX9,
    D972BDY9,b2x,b2y,correction);;
  for r in powers.rows do
    r.q3_shift_ambient_Pi3_coords:=
      correction.records[r.q3_shift_correction_index].ambient_Pi3_coords;;
  od;
  directScan:=D972B34Q3DirectScan(powers,correction,Q0,q0x,q0y,CoarseQ4,
    coarseQ4Marks,B2,b2x,b2y,Q4,m4,pc4.pcgs_internal,D972BDG9Series[2]);;
  if directScan.solution_count=1 and directScan.stop_reason="FIRST_TYPED_WITNESS" then
    Print("D972_B34_Q3_DIRECT_SCAN_RESULT result=first_typed_witness evaluated=",
      directScan.evaluated_candidates," exponent=",directScan.solutions[1].exponent,
      " correction_index=",directScan.solutions[1].correction_index,"\n");;
  elif directScan.solution_count=0 and directScan.exhaustive and
       directScan.evaluated_candidates=162 and
       directScan.stop_reason="ALL_162_EXHAUSTED" then
    Print("D972_B34_Q3_DIRECT_SCAN_RESULT result=all_162_negative evaluated=162 next=PB5_typed_d2\n");;
  else
    Error("157de: direct-scan branch receipt drift");
  fi;
  if IsBoundGlobal("FlushAllStreams") then FlushAllStreams(); fi;
  D972B34Q3Checkpoint("direct_scan",rec(schema:=D972B34Q3Schema,phase:="direct_scan",
    correction_fibre:=correctionPublic,canonical_roof_powers:=powers,
    direct_word_scan:=directScan));;
  t:=D972B34Q3Phase("direct_word_scan",t);;
  if directScan.solution_count=1 then
    terminal:="B34_Q3_TYPED_SIGN_EXACT_WITH_WORD_CORRECTION";;
    status:=terminal;; selectedSolution:=directScan.solutions[1];;
  else
    terminal:="B34_Q3_DIRECT_162_NEGATIVE_NEEDS_B5_D2";;
    status:=terminal;; selectedSolution:=fail;;
  fi;
  if directScan.solution_count=1 then
    if directScan.settlement_performance.global_Q4_bijectivity_calls<>1 or
       directScan.settlement_performance.global_Pi4_bijectivity_calls<>1 then
      Error("157de: positive global settlement assertion count drift");
    fi;
  else
    if directScan.solution_count<>0 or not directScan.exhaustive or
       directScan.evaluated_candidates<>162 then
      Error("157de: negative direct universe is not exhaustive 6*27");
    fi;
    if directScan.settlement_performance.global_Q4_bijectivity_calls<>0 or
       directScan.settlement_performance.global_Pi4_bijectivity_calls<>0 then
      Error("157de: negative branch made a positive global settlement assertion");
    fi;
  fi;
  construction:=rec(
    prime:=3,exponent_law:=3,class_bound_requested:=4,
    anupq_calls:=1,anupq_group:="PB4 only",anupq_version:="3.3.3",
    terminal_class_theorem:=rec(authors:="F. Levi and B. L. van der Waerden",
      title:="Ueber eine besondere Klasse von Gruppen",
      journal:="Abhandlungen aus dem Mathematischen Seminar der Universitaet Hamburg 9 (1932), 154-158",
      doi:="10.1007/BF02940639",
      statement:="every exponent-three group is nilpotent of class at most three"),
    terminal_not_truncated:=NilpotencyClassOfGroup(Q4)<=3,
    observed_PB4_class:=NilpotencyClassOfGroup(Q4),
    PB3_recovery:="endpoint insertion [1,2,4] plus strand-four deletion retraction; i^-1 N_4(3)=N_3(3)",
    PB3_Pq_calls:=0,PB5_constructions:=0,Q5_constructions:=0,
    Pi5_constructions:=0,PB5_pc_tables:=0,PB5_map_certificates:=0,
    typed_d2_constructions:=0,abelian_invariants_calls:=0,
    elements_calls:=1,elements_scope:="proved order-27 correction kernel only",
    large_group_full_element_enumeration:=false,bounded_kernel_enumeration_order:=27,
    correction_preimage_call_count:=correction.certificate.preimage_call_count,
    cayley_tables:=false,coarse_M5:=false,
    direct_predicate_reference_sha256:=D972B34Q3Frozen157daProducerSHA,
    direct_predicate_extensionally_identical:=true);;
  receipt:=rec(schema:=D972B34Q3Schema,status:=status,
    terminal_token:=terminal,q_level:=3,roof_power_a_mod_9:=fail,
    pins:=pins,construction:=construction,formulas:=formula,
    formula_sha256:=formulaSha,short_common_quotient_gate:=shortGate,
    coarse_models:=coarseModels,groups:=rec(PB3:=pub3,PB4:=pub4),
    endpoint_retraction:=endpointReceipt,
    correction_fibre:=correctionPublic,canonical_roof_powers:=powers,
    direct_word_scan:=directScan,selected_solution:=selectedSolution,
    bridge_to_frozen_157da:=rec(
      frozen_producer_sha256:=D972B34Q3Frozen157daProducerSHA,
      frozen_checker_sha256:=D972B34Q3Frozen157daCheckerSHA,
      same_preregistered_universe:=true,same_direct_predicates:=true,
      positive_semantics_identical:=true,
      frozen_positive_terminal:="B345_Q3_TYPED_SIGN_EXACT_WITH_WORD_CORRECTION",
      this_positive_terminal:="B34_Q3_TYPED_SIGN_EXACT_WITH_WORD_CORRECTION"),
    negative_scope:=rec(
      direct_162_complete:=(directScan.solution_count=0),
      PB5_typed_d2_next:=(directScan.solution_count=0),
      finite_obstruction_claimed:=false,A_or_B_claimed:=false),
    performance:=rec(one_gap_process:=true,PqEpimorphism_calls:=1,
      PqEpimorphism_group:="PB4 only",PB5_constructions:=0,PB3_Pq_calls:=0,
      AbelianInvariants_calls:=0,Elements_calls:=1,
      Elements_scope:="proved order-27 kernel only",
      global_Q4_IsBijective_calls:=
        directScan.settlement_performance.global_Q4_bijectivity_calls,
      global_Pi4_IsBijective_calls:=
        directScan.settlement_performance.global_Pi4_bijectivity_calls,
      global_bijectivity_positive_only:=true,
      fixed_word_context_caches:=true,frozen_972_rows_evaluated_once:=true,
      bounded_canonical_power_words:=true,lazy_candidate_materialization:=true,
      first_witness_exit:=true),
    provenance:=rec(producer:=D972B34Q3Producer,
      checker:="search/check_d972_b34_q3_positive_first_v1.py"));;
  if selectedSolution<>fail then
    receipt.roof_power_a_mod_9:=selectedSolution.exponent;;
  fi;
  D972B34Q3CheckedWrite(D972_B34_Q3_OUTPUT,receipt);;
  t:=D972B34Q3Phase("artifact",t);;
  Print(terminal," output=",D972_B34_Q3_OUTPUT,
    " formula_sha256=",formulaSha," PB4_order=",pub4.order_decimal,
    " solutions=",directScan.solution_count," evaluated=",
    directScan.evaluated_candidates," runtime_ms=",Runtime(),"\n");
end;;

if IsBound(D972_B34_Q3_SELFTEST) and D972_B34_Q3_SELFTEST=true then
  if IsBound(D972_B34_Q3_RUN) and D972_B34_Q3_RUN=true then
    Error("157de: SELFTEST and RUN are mutually exclusive");
  fi;
  D972B34Q3SelfTest();;
elif IsBound(D972_B34_Q3_RUN) and D972_B34_Q3_RUN=true then
  if not IsBound(D972_B34_Q3_OUTPUT) then
    D972_B34_Q3_OUTPUT:="ci/out/d972_b34_q3_positive_first_v1.json";;
  fi;
  D972B34Q3Run();;
else
  Error("157de: set exactly one of D972_B34_Q3_SELFTEST or D972_B34_Q3_RUN");
fi;
