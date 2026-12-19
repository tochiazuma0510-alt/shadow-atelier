Read("search/probe/wac_v1/gap_output_prelude.g");
tbl := CharacterTable("Symmetric",18);;
cmc := ClassMultiplicationCoefficient(tbl, 385, 9, 385);;
Print("N_labeled (CMC(18-cyc,2^8 1^2,18-cyc)) = ", cmc, "\n");
Print("N_labeled / 18 = ", cmc/18, "\n");
