import json

d = json.load(open('ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json', encoding='utf-8'))
pb4 = d['groups']['PB4']
n = pb4['generator_count']
power = pb4['power_relations']
conj = pb4['conjugate_relations']

lines = []
lines.append('F := FreeGroup(%d);;' % n)
lines.append('gens := GeneratorsOfGroup(F);;')
lines.append('rels := [];;')


def word_from_coords(coords):
    # coords_word semantics: x_1^c1 x_2^c2 ... x_10^c10 (ascending order)
    parts = []
    for idx, exp in enumerate(coords, start=1):
        if exp:
            parts.append('gens[%d]^%d' % (idx, exp))
    if not parts:
        return 'One(F)'
    return ' * '.join(parts)


# power relations: x_i^3 = W_i (W_i is coords_word(power[i-1]))
for i in range(1, n + 1):
    w = word_from_coords(power[i - 1])
    lines.append('Add(rels, gens[%d]^3 * Inverse(%s));' % (i, w))

# conjugate relations: x_a * x_b = x_b * W(a,b)  =>  relator = x_a*x_b*W^-1*x_b^-1
for row in conj:
    a, b, coords = row['i'], row['j'], row['coords']
    w = word_from_coords(coords)
    lines.append('Add(rels, gens[%d] * gens[%d] * Inverse(%s) * Inverse(gens[%d]));' % (a, b, w, b))

lines.append('Fq := F / rels;;')
lines.append('Print("FpGroup built, converting to PcGroup...\\n");')
lines.append('G := Image(IsomorphismPcGroup(Fq));;')
lines.append('Print("|G| = ", Size(G), "\\n");')
lines.append('pcgs := SpecialPcgs(G);;')
lines.append('w := LGWeights(pcgs);;')
lines.append('Print("LGWeights = ", w, "\\n");')
lines.append('js := JenningsSeries(G);;')
lines.append('Print("JenningsSeries lengths = ", List(js, Size), "\\n");')
lines.append('QuitGap(0);')

open('search/koubou158_L3_jennings_gap_check_v1.g', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('wrote search/koubou158_L3_jennings_gap_check_v1.g', len(lines), 'lines')
