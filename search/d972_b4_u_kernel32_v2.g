#############################################################################
## Type-hardened v2 wrapper for the canonical kernel32 probe.
##
## v1 reaches the exact 32-coset kernel table but passes the Tietze
## Presentation object directly to RelatorsOfFpGroup, which GAP 4.16 rejects.
## This wrapper pins v1, rewrites exactly that one type boundary in a temporary
## copy, requests the RRS/Tietze diagnostic, and leaves v1 unchanged.
#############################################################################

D972UKV2Source := StringFile("search/d972_b4_u_kernel32_v1.g");;
D972UKV2SourceSha :=
  "48203fcab4d9accd009076c3ecc60600b31f2cd6b93d85c467bb79d7e449a500";;
if D972UKV2Source=fail or HexSHA256(D972UKV2Source)<>D972UKV2SourceSha then
  Error("U kernel32 v2: pinned v1 source drift");
fi;
D972UKV2Old := Concatenation(
  "D972UKPG := GeneratorsOfPresentation(D972UKPres);;\n",
  "D972UKPR := RelatorsOfFpGroup(D972UKPres);;");;
D972UKV2New := Concatenation(
  "D972UKPresFp := FpGroupPresentation(D972UKPres);;\n",
  "D972UKPG := GeneratorsOfGroup(D972UKPresFp);;\n",
  "D972UKPR := RelatorsOfFpGroup(D972UKPresFp);;");;
if PositionSublist(D972UKV2Source,D972UKV2Old)=fail then
  Error("U kernel32 v2: one-occurrence type boundary missing");
fi;
D972UKV2Source := ReplacedString(D972UKV2Source,D972UKV2Old,D972UKV2New);;
D972UKV2Tmp := Filename(DirectoryTemporary(),
  "d972_b4_u_kernel32_v2_pinned.g");;
FileString(D972UKV2Tmp,D972UKV2Source);;
D972_B4_U_KERNEL32_SIMPLIFY := true;;
D972_B4_U_KERNEL32_OUTPUT := Filename(DirectoryTemporary(),
  "d972_b4_u_kernel32_v2.json");;
Print("B4_U_KERNEL32_V2_SOURCE_PASS sha=",D972UKV2SourceSha,
  " replacement_count=1\n");
Read(D972UKV2Tmp);;
Print("B4_U_KERNEL32_V2_FINAL_MARKER status=DIAGNOSTIC_RRS\n");
QUIT;
