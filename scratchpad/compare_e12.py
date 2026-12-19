import json

blind = json.load(open("scratchpad/e12_blind_derivation_raw.json", encoding="utf-8"))
reader = json.load(open("scratchpad/reader_e12_json.json", encoding="utf-8"))

blind_terms = {tuple(w): c for w, c in blind["terms"]}
reader_terms = {tuple(w): c for w, c in reader["terms"]}

print("blind n_terms:", len(blind_terms), "reader n_terms:", len(reader_terms))

blind_keys = set(blind_terms.keys())
reader_keys = set(reader_terms.keys())

only_blind = blind_keys - reader_keys
only_reader = reader_keys - blind_keys
common = blind_keys & reader_keys

coeff_mismatches = [(k, blind_terms[k], reader_terms[k]) for k in common if blind_terms[k] != reader_terms[k]]

print("only_in_blind:", sorted(only_blind))
print("only_in_reader:", sorted(only_reader))
print("common_count:", len(common))
print("coeff_mismatches:", coeff_mismatches)

full_match = (not only_blind) and (not only_reader) and (not coeff_mismatches)
print("FULL_MATCH:", full_match)
