## scratchpad/gdyn_fr_diag_v1.g -- Task 4: fr package partial-install diagnosis
Read("search/probe/wac_v1/gap_output_prelude.g");

Print("doc-keyword: probing fr package installation state\n");
ver := InstalledPackageVersion("fr");;
Print("gate: InstalledPackageVersion(\"fr\") = ", ver, "\n");

loaded := LoadPackage("fr");;
Print("gate: LoadPackage(\"fr\") succeeded = ", loaded, "\n");

Print("gate: IsBoundGlobal(\"IsContracting\") = ", IsBoundGlobal("IsContracting"), "\n");
Print("gate: IsBoundGlobal(\"IMGMachine\") = ", IsBoundGlobal("IMGMachine"), "\n");
Print("gate: IsBoundGlobal(\"PolynomialIMGMachine\") = ", IsBoundGlobal("PolynomialIMGMachine"), "\n");
Print("gate: IsBoundGlobal(\"NucleusOfFRMachine\") = ", IsBoundGlobal("NucleusOfFRMachine"), "\n");
Print("gate: IsBoundGlobal(\"FRMachine\") = ", IsBoundGlobal("FRMachine"), "\n");

## dependency check
Print("doc-keyword: checking fr's declared dependencies via PackageInfo\n");
info := First(PackageInfo("fr"));;
if info <> fail then
  Print("gate: fr PackageInfo Version = ", info.Version, "\n");
  if IsBound(info.Dependencies) then
    Print("gate: fr Dependencies.NeededOtherPackages = ", info.Dependencies.NeededOtherPackages, "\n");
    Print("gate: fr Dependencies.SuggestedOtherPackages = ", info.Dependencies.SuggestedOtherPackages, "\n");
  fi;
fi;

## try minimal machine construction + IsContracting call, capture the exact error
Print("\ndoc-keyword: attempting minimal FRMachine + IsContracting call\n");
if IsBoundGlobal("FRMachine") then
  tryM := FRMachine([[[1],[1]]], [(1,2)]);;
  Print("gate: minimal FRMachine constructed : ", tryM <> fail, "\n");
  res := "not attempted";;
  if IsBoundGlobal("IsContracting") then
    res := IsContracting(tryM);;
    Print("gate: IsContracting(minimal machine) = ", res, "\n");
  fi;
fi;

Print("D972_GDYN_FR_DIAG_V1_DONE\n");
QUIT;
