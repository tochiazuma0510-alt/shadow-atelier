GASMAN("collect");;
s := GasmanStatistics();;
Print(RecNames(s), "\n");
if IsBound(s.full) then Print("full: ", RecNames(s.full), "\n"); fi;
Print("partial: ", RecNames(s.partial), "\n");
Print(s.partial, "\n");
QUIT;
