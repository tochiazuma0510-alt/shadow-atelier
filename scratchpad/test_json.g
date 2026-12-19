r := LoadPackage("json");;
Print("LoadPackage(json) = ", r, "\n");
Print("IsBoundGlobal(ParseJsonString) = ", IsBoundGlobal("ParseJsonString"), "\n");
Print("IsBoundGlobal(JsonStringToGap) = ", IsBoundGlobal("JsonStringToGap"), "\n");
QUIT;
