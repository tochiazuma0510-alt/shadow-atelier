Read("scratchpad/crosscheck_tier2/roof_defs_only.g");
Print("testing RunRoof(K(3), 1152[b])...\n");
row := RunRoof(BuildKWindow(3), BuildR1152Window("b"), 600.0);;
Print("status=", row.status, " shadow_total=", row.shadow_total, "\n");
Print("no crash -- OK\n");

Print("\ntesting RunRoof(K(3), 1152[a]) again for regression...\n");
row2 := RunRoof(BuildKWindow(3), BuildR1152Window("a"), 600.0);;
Print("status=", row2.status, " shadow_total=", row2.shadow_total, "\n");
if row2.status = "COMPLETE" then
  Print("|X|=", row2.size_X, " |Phi|=", row2.size_Phi, " |X/Phi|=", row2.size_Xbar,
        " n_classes=", row2.n_classes, "\n");
fi;
QUIT;
