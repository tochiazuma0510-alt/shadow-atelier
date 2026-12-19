import json, re, glob
from collections import OrderedDict

# ---- parse the full 90-cell structconst scan log ----
log = open('scratchpad_structconst_scan.log', encoding='utf-8', errors='replace').read()
lines = log.splitlines()
cur_type = None
cur_iw0 = None
cur_sizew0 = None
cur_sign = None
cur_kparity = None
rows = []
type_header_re = re.compile(r'^=== (\S+)\s+iW0=(\d+) \|K\(w0\)\|=(\d+)\s+sign=(-?\d+)\s+kparity=(\d+) ===')
row_re = re.compile(r'^\s*k=(\d+) m=(\d+)\s+iA=(\d+) \|A\|=(\d+)\s+iB=(\d+) \|B\|=(\d+)\s+CMC=(\d+)\s+structconst=(\d+)')
i = 0
while i < len(lines):
    line = lines[i]
    m = type_header_re.match(line)
    if m:
        cur_type, cur_iw0, cur_sizew0, cur_sign, cur_kparity = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        i += 1
        continue
    # CMC value sometimes wraps to next line (long integers wrapped by GAP terminal)
    m = re.match(r'^\s*k=(\d+) m=(\d+)\s+iA=(\d+) \|A\|=(\d+)\s+iB=(\d+) \|B\|=(\d+)\s+CMC=$', line)
    if m:
        cmc_line = lines[i+1].strip()
        sc_line = lines[i+2] if i+2 < len(lines) else ''
        msc = re.match(r'^(\d+)\s+structconst=(\d+)', cmc_line + ' ' + sc_line) if False else None
        # actual wrap format: "CMC=\n10321920  structconst=625"
        combined = cmc_line
        msc2 = re.match(r'^(\d+)\s+structconst=(\d+)', combined)
        if msc2:
            cmc = int(msc2.group(1)); sc = int(msc2.group(2))
            rows.append(dict(w0type=cur_type, k=int(m.group(1)), m=int(m.group(2)),
                              iA=int(m.group(3)), sizeA=int(m.group(4)), iB=int(m.group(5)), sizeB=int(m.group(6)),
                              iW0=cur_iw0, sizeW0=cur_sizew0, cmc=cmc, structconst=sc))
            i += 2
            continue
    m = row_re.match(line)
    if m:
        rows.append(dict(w0type=cur_type, k=int(m.group(1)), m=int(m.group(2)),
                          iA=int(m.group(3)), sizeA=int(m.group(4)), iB=int(m.group(5)), sizeB=int(m.group(6)),
                          iW0=cur_iw0, sizeW0=cur_sizew0, cmc=int(m.group(7)), structconst=int(m.group(8))))
    i += 1

print("parsed rows:", len(rows))
assert len(rows) == 90, "expected 90 (type,k,m) rows"
total_sc = sum(r['structconst'] for r in rows)
print("sum of all structconsts (90 cells) =", total_sc)

# ---- load the 15 exhaustive cell census files ----
cellfiles = sorted(glob.glob('search/certs/.r4_cell_*.json'))
cells = []
for f in cellfiles:
    d = json.load(open(f, encoding='utf-8'))
    cells.append(d)
print("loaded cell census files:", len(cells))

# sanity: every nonzero-structconst row has a matching exhaustive cell, and matches target
nonzero_rows = [r for r in rows if r['structconst'] > 0]
print("nonzero structconst rows:", len(nonzero_rows))
cell_by_key = {}
for c in cells:
    cell_by_key[(c['w0_type'], c['k'], c['m'])] = c

mismatches = []
for r in nonzero_rows:
    key = (r['w0type'], r['k'], r['m'])
    if key not in cell_by_key:
        mismatches.append(('MISSING_CELL', key))
        continue
    c = cell_by_key[key]
    if c['target_structconst'] != r['structconst']:
        mismatches.append(('TARGET_MISMATCH', key, c['target_structconst'], r['structconst']))
    if c['enumerated'] != r['structconst'] or not c['complete']:
        mismatches.append(('ENUM_MISMATCH', key, c['enumerated'], c['complete']))

print("mismatches:", mismatches)
assert not mismatches

total_enum = sum(c['enumerated'] for c in cells)
print("sum enumerated across 15 cells =", total_enum, " == sum nonzero structconst?", total_enum == sum(r['structconst'] for r in nonzero_rows))

# ---- existence table per (w0type, k, m) ----
existence_table = []
for r in rows:
    key = (r['w0type'], r['k'], r['m'])
    entry = dict(w0_type=r['w0type'], k=r['k'], m=r['m'], structconst=r['structconst'])
    if r['structconst'] == 0:
        entry['status'] = 'NO_SOLUTIONS'
        entry['exists_pair'] = False
        entry['exists_A20_pair'] = False
        entry['exists_S20_pair'] = False
    else:
        c = cell_by_key[key]
        entry['status'] = 'EXHAUSTIVELY_ENUMERATED_COMPLETE' if c['complete'] else 'INCOMPLETE'
        entry['enumerated'] = c['enumerated']
        entry['num_orbits'] = c['num_orbits']
        entry['exists_pair'] = c['enumerated'] > 0
        entry['exists_A20_pair'] = any(o['eq_A20'] for o in c['orbit_reps'])
        entry['exists_S20_pair'] = any(o['eq_S20'] for o in c['orbit_reps'])
        entry['any_transitive'] = any(o['transitive'] for o in c['orbit_reps'])
        entry['any_nontransitive'] = any(not o['transitive'] for o in c['orbit_reps'])
        entry['group_orders_seen'] = sorted(set(o['group_order'] for o in c['orbit_reps']))
    existence_table.append(entry)

out = OrderedDict()
out['generated_by'] = "search/probe/wac_v1/r4_structconst_scan.g + search/probe/wac_v1/r4cells/r4_cell_*.g (via search/probe/wac_v1/r4_cell_logic.g)"
out['note'] = ("PRUNE-law r=4 window realization-pair EXHAUSTIVE decision. xbar type (5,5,5,5), n=20, ell=5, r=4, t=0. "
               "Structure-constant-first method (same as tail8_exact.g for n=21 W-D-A21-13t8): CharacterTable(\"Symmetric\",20) "
               "+ ClassMultiplicationCoefficient gives the exact solution count per (w0-type,k,m) cell; every nonzero cell "
               "(15 of 90) has structconst <= 20500, far under the 1e7 exhaustive threshold, so ALL nonzero cells were "
               "exhaustively enumerated via C_S20(w0)-orbit decomposition (not sampled). Raw machine output only -- no "
               "judgement, no interpretation, no comparison to pruning_law_v1.md or ideas/ (contact isolation per instruction). "
               "NOT a ledger claim. Not committed.")
out['formula_validation'] = {
    "method": "#{a' in A : a'*w0^-1 in B} = (|A|/|K(w0)|) * ClassMultiplicationCoefficient(ct, iB, iW0, iA)",
    "validated_against": "tail8_exact.g W-D-A21-13t8 known structconst 4160 (n=21, w0 type [13,2,2,2,2], a class 2^10 1, b class 3^7)",
    "script": "search/probe/wac_v1/r4_ct_validate.g",
    "result": "exact match (4160 == 4160)"
}
out['window_params'] = {"n": 20, "ell": 5, "r": 4, "t": 0, "xbar_type_target": [5, 5, 5, 5]}
out['w0_types'] = [
    {"label": "type-A_(5,5,5,5)", "w0_cycle_type": [5,5,5,5], "sign_w0": 1, "k_parity": "even"},
    {"label": "type-B_(10,5,5)", "w0_cycle_type": [10,5,5], "sign_w0": -1, "k_parity": "odd"},
    {"label": "type-C_(10,10)", "w0_cycle_type": [10,10], "sign_w0": 1, "k_parity": "even"},
]
out['structconst_scan_90cells'] = rows
out['exhaustive_cells_15'] = cells
out['existence_table_type_k_m'] = existence_table

out['sanity_checks'] = {
    "structconst_scan_row_count_is_90": len(rows) == 90,
    "sum_all_90_structconsts": total_sc,
    "nonzero_cell_count": len(nonzero_rows),
    "exhaustive_cell_count": len(cells),
    "every_nonzero_cell_has_matching_exhaustive_census": len(mismatches) == 0,
    "sum_enumerated_15cells_equals_sum_nonzero_structconst": total_enum == sum(r['structconst'] for r in nonzero_rows),
    "sum_enumerated_15cells": total_enum,
    "all_15_cells_complete_true": all(c['complete'] for c in cells),
}

# top-level existence summary (collapsed over m, per w0type x k)
by_typek = {}
for e in existence_table:
    key = (e['w0_type'], e['k'])
    d0 = by_typek.setdefault(key, dict(w0_type=e['w0_type'], k=e['k'], any_solution_any_m=False,
                                        any_A20_pair=False, any_S20_pair=False, total_realization_pairs=0))
    if e.get('exists_pair'):
        d0['any_solution_any_m'] = True
        d0['total_realization_pairs'] += e.get('enumerated', 0)
    if e.get('exists_A20_pair'): d0['any_A20_pair'] = True
    if e.get('exists_S20_pair'): d0['any_S20_pair'] = True
out['existence_summary_type_k_collapsed_over_m'] = list(by_typek.values())

with open('search/certs/r4_exhaustive_20260730.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

print("WROTE search/certs/r4_exhaustive_20260730.json")
print()
print("=== existence summary (type x k, collapsed over m) ===")
for d0 in by_typek.values():
    print(d0)
print()
print("=== cells with A20 or S20 generation ===")
for e in existence_table:
    if e.get('exists_A20_pair') or e.get('exists_S20_pair'):
        print(e['w0_type'], 'k=',e['k'],'m=',e['m'], 'A20=',e['exists_A20_pair'],'S20=',e['exists_S20_pair'])
