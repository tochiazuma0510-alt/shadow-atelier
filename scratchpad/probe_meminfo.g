Print("GAPInfo.CommandLineOptions = ", GAPInfo.CommandLineOptions, "\n");
if IsBound(GAPInfo.CommandLineOptions.o) then
  Print("o (maxworkspace) raw = ", GAPInfo.CommandLineOptions.o, "\n");
fi;
if IsBound(GAPInfo.CommandLineOptions.K) then
  Print("K (limitworkspace) raw = ", GAPInfo.CommandLineOptions.K, "\n");
fi;
Print("GasmanStatistics() = ", GasmanStatistics(), "\n");
QUIT;
