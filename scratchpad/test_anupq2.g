LoadPackage("anupq");;
SetInfoLevel(InfoANUPQ, 3);
SetAssertionLevel(0);
F := FreeGroup(2);;
Print("about to call Pq\n");
P := Pq(F : Prime := 7, ClassBound := 2 );;
Print("Size(P) = ", Size(P), "\n");
Print("DONE_TEST_ANUPQ2\n");
QUIT;
