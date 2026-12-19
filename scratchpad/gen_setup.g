LoadPackage("anupq");;
SetInfoLevel(InfoANUPQ, 4);
F := FreeGroup(2);;
r := Pq(F : Prime := 7, ClassBound := 4, Exponent := 7, SetupFile := "scratchpad/pq_setup.txt" );;
Print("RESULT r = ", r, "\n");
Print("DONE_GEN_SETUP\n");
QUIT;
