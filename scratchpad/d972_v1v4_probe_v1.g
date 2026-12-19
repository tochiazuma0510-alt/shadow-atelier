## probe: understand PGammaL(2,8)'s natural representation and degree-9 action
Read("search/probe/wac_v1/gap_output_prelude.g");
G := PGammaL(2,8);;
S := PSL(2,8);;
Print("G type: ", G, "\n");
Print("IsPermGroup(G) = ", IsPermGroup(G), "\n");
if IsPermGroup(G) then
  Print("NrMovedPoints(G) = ", NrMovedPoints(G), "\n");
fi;
Print("IsPermGroup(S) = ", IsPermGroup(S), "\n");
if IsPermGroup(S) then Print("NrMovedPoints(S) = ", NrMovedPoints(S), "\n"); fi;
Print("DONE\n");
QUIT;
