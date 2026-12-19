## Exact B4 roof word/key producer v2 (versioned).
##
## The v1 producer asks GAP's finitely-presented preimage routine once per
## target.  This version builds one parent-pointer Cayley dictionary for the
## marked compact pure permutation group and obtains every target word by a
## dictionary lookup plus parent-chain reconstruction.  The four steps are
## x, x^-1, y, y^-1 and are multiplied on the right, so the reconstructed
## signed list has the ordinary marked F2 evaluation order.

D972WK2LoadPrefix := function(path, marker)
  local src, at, tmp;
  src:=StringFile(path);
  if src=fail then Error("word/key v2: missing source ",path); fi;
  at:=PositionSublist(src,marker);
  if at=fail then Error("word/key v2: worker marker missing"); fi;
  tmp:=Filename(DirectoryTemporary(),"d972_b4_word_key_worker_v2.g");
  FileString(tmp,src{[1..at-1]});
  Read(tmp);
end;;
if not IsBound(GetEnv) then GetEnv:=name->fail; fi;
Read("search/gaplib_common.g");;
D972WK2LoadPrefix("search/d972_dovetail_worker_v1.g",
  "\nif D972Mode = \"selftest\" then");;

if not IsBound(D972BuildBase) or not IsBound(D972ScanCalibrationBase) then
  Error("word/key v2: worker definitions unavailable");
fi;

D972WK2Less := function(a,b)
  local i, av, bv;
  if IsInt(a) and IsInt(b) then return a < b; fi;
  if not (IsList(a) and IsList(b)) then Error("word/key v2 comparator drift"); fi;
  for i in [1..Minimum(Length(a),Length(b))] do
    av:=a[i]; bv:=b[i];
    if av=bv then continue; fi;
    return D972WK2Less(av,bv);
  od;
  return Length(a)<Length(b);
end;;

D972WK2Json := function(x)
  local i,parts;
  if IsInt(x) then return String(x); fi;
  if not IsList(x) then Error("word/key v2 JSON value drift"); fi;
  parts:=List([1..Length(x)],i->D972WK2Json(x[i]));
  return Concatenation("[",D972Join(parts,","),"]");
end;;

## Evaluate a signed ordinary F2 word in the marked compact model.  This is
## intentionally independent of GAP's ExtRep formatting.
D972WK2Eval := function(word,x,y)
  local out,gens,z;
  out:=One(x); gens:=[x,y];
  for z in word do
    if z=1 then out:=out*x;
    elif z=-1 then out:=out*x^-1;
    elif z=2 then out:=out*y;
    elif z=-2 then out:=out*y^-1;
    else Error("word/key v2 invalid signed letter ",z); fi;
  od;
  return out;
end;;

D972WK2FreeWord := function(word,F)
  local out,gens,z;
  out:=One(F); gens:=GeneratorsOfGroup(F);
  for z in word do
    if z=1 then out:=out*gens[1];
    elif z=-1 then out:=out*gens[1]^-1;
    elif z=2 then out:=out*gens[2];
    elif z=-2 then out:=out*gens[2]^-1;
    else Error("word/key v2 invalid free letter ",z); fi;
  od;
  return out;
end;;

## A parent-pointer dictionary avoids retaining a signed list for all
## 1,469,664 states.  The queue stores permutation states, while parents and
## letters are packed integer lists.  Right multiplication matches ordinary
## FreeGroup word order: parent-word * step = child permutation.
D972WK2BuildCayley := function(G,x,y)
  local dict,queue,parents,letters,steps,stepLetters,qi,cur,step,nv,
        childId,expected;
  expected:=Size(G);
  steps:=[x,x^-1,y,y^-1]; stepLetters:=[1,-1,2,-2];
  dict:=NewDictionary(One(G),true);
  queue:=[One(G)]; parents:=[0]; letters:=[0];
  AddDictionary(dict,queue[1],1);
  qi:=1;
  while qi<=Length(queue) do
    cur:=queue[qi];
    for step in [1..4] do
      nv:=cur*steps[step];
      if LookupDictionary(dict,nv)=fail then
        childId:=Length(queue)+1;
        Add(queue,nv); Add(parents,qi); Add(letters,stepLetters[step]);
        AddDictionary(dict,nv,childId);
      fi;
    od;
    if qi mod 100000=0 then
      Print("B4_WORD_KEY_V2_BFS states=",qi,"/",expected,"\n");
    fi;
    qi:=qi+1;
  od;
  if Length(queue)<>expected then
    Error("word/key v2 Cayley coverage failed: ",Length(queue),"/",expected);
  fi;
  Print("B4_WORD_KEY_V2_BFS_PASS states=",Length(queue),"\n");
  return rec(dict:=dict,parents:=parents,letters:=letters,
    state_count:=Length(queue));
end;;

D972WK2WordAt := function(bfs,id)
  local rev,cur;
  if id=fail then Error("word/key v2 target absent from Cayley dictionary"); fi;
  rev:=[]; cur:=id;
  while cur>1 do
    Add(rev,bfs.letters[cur]); cur:=bfs.parents[cur];
  od;
  return Reversed(rev);
end;;

## Tiny noncommuting regression gate for the dictionary orientation and parent
## reconstruction.  The full producer repeats the same gates on the marked
## 36-point model and every frozen target row.
D972WK2SelfTest := function()
  local x,y,G,b,id,w,t;
  x:=(1,2,3); y:=(1,2); G:=Group(x,y);
  b:=D972WK2BuildCayley(G,x,y);
  id:=LookupDictionary(b.dict,One(G));
  if id<>1 or D972WK2WordAt(b,id)<>[] then
    Error("word/key v2 selftest identity reconstruction failed");
  fi;
  t:=x*y; id:=LookupDictionary(b.dict,t);
  if id=fail then Error("word/key v2 selftest target lookup failed"); fi;
  w:=D972WK2WordAt(b,id);
  if D972WK2Eval(w,x,y)<>t then
    Error("word/key v2 selftest signed orientation failed");
  fi;
  Print("B4_WORD_KEY_V2_SELFTEST_PASS states=",b.state_count,"\n");
end;;

D972WK2SelfTest();;
Print("B4_WORD_KEY_V2_BASE_BEGIN\n");
B4WK2Base:=D972BuildBase(false);;
B4WK2Res:=D972ScanCalibrationBase(B4WK2Base);;
if B4WK2Res.shadow_count<>972 or
   B4WK2Res.target_key_set_sorted_sha256<>
     "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" then
  Error("word/key v2: exact frozen 972 calibration gate failed");
fi;
Print("B4_WORD_KEY_V2_BASE_PASS count=972\n");

B4WK2FullPure:=Group(B4WK2Base.s1^2,B4WK2Base.s2^2);;
if Size(B4WK2FullPure)<>B4WK2Base.pure_size then
  Error("word/key v2: full pure order drift");
fi;
## D972ScanCalibrationBase stores row.f in the full 20520-point model,
## whereas the frozen key is computed from the compact 36-point model.  The
## marked maps below are the same compact<->full bijection gate used by the
## scan; never feed row.f directly to the compact Cayley dictionary.
B4WK2ToFull:=GroupHomomorphismByImages(B4WK2Base.compact_pure,
  B4WK2FullPure,[B4WK2Base.compact_x,B4WK2Base.compact_y],
  [B4WK2Base.s1^2,B4WK2Base.s2^2]);;
B4WK2FromFull:=GroupHomomorphismByImages(B4WK2FullPure,
  B4WK2Base.compact_pure,[B4WK2Base.s1^2,B4WK2Base.s2^2],
  [B4WK2Base.compact_x,B4WK2Base.compact_y]);;
if B4WK2ToFull=fail or B4WK2FromFull=fail or
   not IsBijective(B4WK2ToFull) or not IsBijective(B4WK2FromFull) or
   Image(B4WK2ToFull,B4WK2Base.compact_x)<>B4WK2Base.s1^2 or
   Image(B4WK2ToFull,B4WK2Base.compact_y)<>B4WK2Base.s2^2 or
   Image(B4WK2FromFull,B4WK2Base.s1^2)<>B4WK2Base.compact_x or
   Image(B4WK2FromFull,B4WK2Base.s2^2)<>B4WK2Base.compact_y then
  Error("word/key v2: compact/full marked bijection gate failed");
fi;

B4WK2F2:=FreeGroup("x","y");;
B4WK2Epi:=GroupHomomorphismByImages(B4WK2F2,B4WK2Base.compact_pure,
  [B4WK2F2.1,B4WK2F2.2],
  [B4WK2Base.compact_x,B4WK2Base.compact_y]);;
if B4WK2Epi=fail or Image(B4WK2Epi,B4WK2F2.1)<>B4WK2Base.compact_x or
   Image(B4WK2Epi,B4WK2F2.2)<>B4WK2Base.compact_y then
  Error("word/key v2: marked compact epi failed");
fi;

B4WK2Bfs:=D972WK2BuildCayley(B4WK2Base.compact_pure,
  B4WK2Base.compact_x,B4WK2Base.compact_y);;
B4WK2Rows:=[];;
for B4WK2Sh in B4WK2Res.shadows do
  B4WK2CompactF:=Image(B4WK2FromFull,B4WK2Sh.f);;
  if Image(B4WK2ToFull,B4WK2CompactF)<>B4WK2Sh.f then
    Error("word/key v2: full/compact target round-trip failed");
  fi;
  B4WK2Id:=LookupDictionary(B4WK2Bfs.dict,B4WK2CompactF);;
  if B4WK2Id=fail then Error("word/key v2: target lookup failed"); fi;
  B4WK2Word:=D972WK2WordAt(B4WK2Bfs,B4WK2Id);;
  if D972WK2Eval(B4WK2Word,B4WK2Base.compact_x,
      B4WK2Base.compact_y)<>B4WK2CompactF then
    Error("word/key v2: Cayley word round-trip failed");
  fi;
  B4WK2FreeWord:=D972WK2FreeWord(B4WK2Word,B4WK2F2);;
  if Image(B4WK2Epi,B4WK2FreeWord)<>B4WK2CompactF then
    Error("word/key v2: marked F2 epi round-trip failed");
  fi;
  B4WK2First:=D972BlockRestrict(B4WK2CompactF,0,27);;
  B4WK2Second:=D972BlockRestrict(B4WK2CompactF,27,9);;
  B4WK2Key:=[B4WK2Sh.m,D972Can9(B4WK2First),D972Can4(B4WK2Second)];;
  Add(B4WK2Rows,[B4WK2Sh.m,B4WK2Key,B4WK2Word]);
od;
if Length(B4WK2Rows)<>972 then Error("word/key v2: row count drift"); fi;
Sort(B4WK2Rows,function(a,b) return D972WK2Less(a[2],b[2]); end);
if Length(Set(List(B4WK2Rows,r->r[2])))<>972 then
  Error("word/key v2: duplicate reconstructed target key");
fi;

B4WK2RowJson:=List(B4WK2Rows,D972WK2Json);;
B4WK2RowsJson:=Concatenation("[",D972Join(B4WK2RowJson,","),"]");;
B4WK2Digest:=HexSHA256(B4WK2RowsJson);;
B4WK2TupleJson:=D972WK2Json(List(B4WK2Rows,r->r[2]));;
B4WK2TupleDigest:=HexSHA256(B4WK2TupleJson);;
if B4WK2TupleDigest<>
    "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91" then
  Error("word/key v2: frozen tuple digest drift");
fi;
B4WK2Out:=fail;;
if IsBound(D972_B4_WORD_KEY_OUTPUT) then
  B4WK2Out:=D972_B4_WORD_KEY_OUTPUT;
else
  B4WK2Out:=GetEnv("D972_B4_WORD_KEY_OUTPUT");
fi;
if B4WK2Out=fail or B4WK2Out="" then
  B4WK2Out:=Filename(DirectoryTemporary(),"d972_b4_word_key_artifact_v2.json");
fi;
B4WK2Json:=Concatenation(
  "{\"schema\":\"d972-b4-word-key-artifact/v1\",",
  "\"count\":972,",
  "\"source_target_key_digest\":\"",
    B4WK2Res.target_key_set_sorted_sha256,"\",",
  "\"frozen_tuple_sha256\":\"",B4WK2TupleDigest,"\",",
  "\"word_method\":\"parent_pointer_cayley_bfs_v2\",",
  "\"cayley_state_count\":",String(B4WK2Bfs.state_count),",",
  "\"canonical_bytes_sha256\":\"",B4WK2Digest,"\",",
  "\"rows\":",B4WK2RowsJson,"}");
WriteFile(B4WK2Out,Concatenation(B4WK2Json,"\n"));;
Print("B4_WORD_KEY_V2_ARTIFACT_PASS count=972 digest=",B4WK2Digest,
  " states=",B4WK2Bfs.state_count," output=",B4WK2Out,"\n");
QUIT;
