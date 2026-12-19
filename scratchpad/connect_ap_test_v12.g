## non-degenerate runtime witness for AbstractProd's expansion (v1.2 / A-1, A-2)
Read("search/week3-battery-common.g");;
f:=(1,2,3,4,5);; y:=(1,3)(2,4);; u:=3;;
Print("y^u                        = ", y^u, "\n");
Print("AbstractProd([f^-1,y^u,f]) = ", AbstractProd([f^-1,y^u,f]), "\n");
Print("f*y^u*f^-1                 = ", f*y^u*f^-1, "\n");
Print("f^-1*y^u*f                 = ", f^-1*y^u*f, "\n");
Print("MATCH  f*y^u*f^-1 : ", AbstractProd([f^-1,y^u,f]) = f*y^u*f^-1, "\n");
Print("MATCH  f^-1*y^u*f : ", AbstractProd([f^-1,y^u,f]) = f^-1*y^u*f, "\n");
Print("degenerate? f*y^u*f^-1 = f^-1*y^u*f : ", f*y^u*f^-1 = f^-1*y^u*f, "\n");
QUIT;
