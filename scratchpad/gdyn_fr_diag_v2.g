LoadPackage("nq");;
LoadPackage("lpres");;
LoadPackage("gbnp");;
loaded := LoadPackage("fr");;
Print("gate: LoadPackage(fr) after nq/lpres/gbnp preloaded = ", loaded, "\n");
tryM := FRMachine([[[1],[1]]], [(1,2)]);;
res := "err";;
if IsBoundGlobal("IsContracting") then
  res := IsContracting(tryM);;
fi;
Print("gate: IsContracting after preload = ", res, "\n");
QUIT;
