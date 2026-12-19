#############################################################################
## A4 v31 PRODUCTION/RESUME driver for the v17/v23 row-checkpoint owners.
## ASCII only. The v30 source is frozen; its exact seeds are carried through.
#############################################################################
if not IsBound(D386Mode) then Error("task409 MODE required"); fi;
if D386Mode<>"PRODUCTION" and D386Mode<>"RESUME" then
 Error("task409 MODE must be PRODUCTION or RESUME");
fi;

D409Base:="search/d972_r07_word_independent_successor_kernel_gha_driver_v30.g";;
D409BaseBytes:=76229;;
D409BaseSHA:="bacea39ac0615e0051d5cb59356f45f7fd8b8cd6867bad7b2bc2ec286949575c";;
D409Inner:="ci/out/a4_task409_inner.g";;
D409Read:=function(path)
 local raw;
 raw:=StringFile(path);;
 if raw=fail or Length(raw)=0 then Error("task409 missing input ",path); fi;
 return raw;
end;;
D409Count:=function(raw,needle)
 local i,n,m,count;
 n:=Length(raw);; m:=Length(needle);; count:=0;;
 if m=0 then Error("task409 empty needle"); fi;
 if n<m then return 0; fi;
 for i in [1..n-m+1] do
  if raw{[i..i+m-1]}=needle then count:=count+1;; fi;
 od;
 return count;
end;;
D409ReplaceOnce:=function(raw,old,new)
 if D409Count(raw,old)<>1 then Error("task409 replacement cardinality"); fi;
 return ReplacedString(raw,old,new);
end;;
D409ReplaceAll:=function(raw,old,new)
 local count;
 count:=D409Count(raw,old);;
 if count=0 then Error("task409 version marker absent"); fi;
 while D409Count(raw,old)>0 do raw:=ReplacedString(raw,old,new); od;
 return raw;
end;;

D409Raw:=D409Read(D409Base);;
if Length(D409Raw)<>D409BaseBytes or HexSHA256(D409Raw)<>D409BaseSHA then
 Error("task409 frozen v30 driver drift");
fi;
# Version every v30 transport/output/marker path, including the exact seeds.
D409Raw:=D409ReplaceAll(D409Raw,"v30","v31");;
D409Pairs:=[
 ["D345Producer:=\\\"search/d972_r07_word_independent_successor_kernel_v15.py\\\";;",
  "D345Producer:=\\\"search/d972_r07_word_independent_successor_kernel_v17.py\\\";;"],
 ["D345Checker:=\\\"crosscheck/check_d972_r07_word_independent_successor_kernel_v17.py\\\";;",
  "D345Checker:=\\\"crosscheck/check_d972_r07_word_independent_successor_kernel_v23.py\\\";;"],
 ["[D345Producer,7417,\\\"964b2311ac4f2a06ec2a1136e4ff798a9db1760da83bc2809deb912d9c238be7\\\"],",
  "[D345Producer,5596,\\\"20f1f8d08797d90017d057cf59a30d9a96bdadede64a9823c6fd0a364985963c\\\"],"],
 ["[D345Checker,7574,\\\"0b0281af7d38f4c255f7cd3346dc816987da863a29275a2c6c1851366171cef0\\\"],",
  "[D345Checker,2554,\\\"c9fcbf9b4c8d56a6dd773c878b87014cc24e6bdc23e649109de75ebf5963adce\\\"],"],
 ["R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V24_DRIVER_PASS\\\\n",
  "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V31_DRIVER_PASS\\\\n"],
 ["R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V24_DIAGNOSTIC_NO_SENTINEL\\\\n",
  "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V31_DIAGNOSTIC_NO_SENTINEL\\\\n"],
 ["R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V24_CAPTURE_PASS\\\\n",
  "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V31_CAPTURE_PASS\\\\n"]
];;
for D409Pair in D409Pairs do
 D409Raw:=D409ReplaceOnce(D409Raw,D409Pair[1],D409Pair[2]);;
od;
for D409Pair in D409Pairs do
 if D409Count(D409Raw,D409Pair[1])<>0 or D409Count(D409Raw,D409Pair[2])<>1 then
  Error("task409 post-replacement gate");
 fi;
od;
Exec("mkdir -p ci/out");;
D409Stream:=OutputTextFile(D409Inner,false);;
if D409Stream=fail then Error("task409 inner driver open"); fi;
SetPrintFormattingStatus(D409Stream,false);;
PrintTo(D409Stream,D409Raw);;
CloseStream(D409Stream);;
if D409Read(D409Inner)<>D409Raw then Error("task409 inner readback"); fi;
D386Mode:=D386Mode;;
Read(D409Inner);;
