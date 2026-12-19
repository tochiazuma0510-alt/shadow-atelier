import pickle, json, sys, time
sys.path.insert(0, 'search')
import koubou158_L3_core_v1_1 as core

q3 = json.loads(open(core.Q3_CHIEF, encoding='utf-8').read())
e4 = core.E4(q3)
pc = e4.pc

with open('scratchpad/koubou158_m2_24combo_raw.pkl', 'rb') as fh:
    data = pickle.load(fh)
results = data['results']
frozen_h1 = data['frozen_h1']

pb4_rels = q3['formulas']['presentations']['PB4']['relations']
rk = [core.fox_gradient(e4, r) for r in pb4_rels]
rk_pi = [core.project_to_pi(v) for v in rk]

JS = [2, 3, 4]
echelons = {}
idxs = {}
sps = {}
for j in JS:
    t0 = time.time()
    monomials = core.enumerate_monomials(j)
    idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in monomials)}
    sp = core.F3BitSpace(len(idx))
    ech = core.F3BitEchelon(sp)
    for v_pi in rk_pi:
        core.submodule_closure_with_depth(v_pi, j, idx, sp, pc, ech)
    echelons[j] = ech
    idxs[j] = idx
    sps[j] = sp
    print(f'built D2bar-alone echelon j={j} dim={len(idx)} rank={ech.rank()} ({time.time()-t0:.1f}s)', flush=True)

table = []
for r in results:
    combo_word = r['h1_pb4_word']
    diff_word = core.reduce_word(combo_word + core.inv_word(frozen_h1))
    diff_val = e4.eval(diff_word)
    diff_grad = core.fox_gradient(e4, diff_word)
    diff_pi = core.project_to_pi(diff_grad)
    row = {
        'z_word_variant': r['z_word_variant'], 'direction': r['direction'],
        'perm_order': r['perm_order'], 'word_len': r['word_len'],
        'entry_count': r['entry_count'], 'sha256': r['sha256'],
        'sha_match_tier1': r['sha_match_tier1'],
        'diff_value_is_identity': diff_val == e4.identity,
        'diff_nonzero_terms_pi': len(diff_pi),
        'tier2_membership_by_j': {},
    }
    for j in JS:
        target_proj = core.project_vec_to_Ij(diff_pi, j)
        target_indexed = {idxs[j][k]: c for k, c in target_proj.items() if k in idxs[j]}
        tv = sps[j].vec(target_indexed)
        ech_clone = echelons[j].clone()
        _, pivot = ech_clone.reduce(tv)
        member = pivot < 0
        row['tier2_membership_by_j'][j] = member
    table.append(row)
    print(f"z={row['z_word_variant']:7s} dir={row['direction']} perm={row['perm_order']} "
          f"len={row['word_len']:3d} entries={row['entry_count']:3d} tier1={row['sha_match_tier1']} "
          f"diff_terms={row['diff_nonzero_terms_pi']:3d} tier2={row['tier2_membership_by_j']}", flush=True)

with open('scratchpad/koubou158_m2_judgment_table.json', 'w', encoding='utf-8') as fh:
    json.dump(table, fh, indent=2)
print('saved judgment table')
