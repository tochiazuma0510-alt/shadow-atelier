r := LoadPackage("lins");
Print("LoadPackage(\"lins\") returned: ", r, "\n");
if r = true then
    Print("LINS version: ", InstalledPackageVersion("lins"), "\n");
fi;
QUIT;
