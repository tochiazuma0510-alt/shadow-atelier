import re
import json

with open('scratchpad/v3_cert_dump.txt', encoding='utf-8') as fh:
    lines = fh.read().split('\n')


def parse_gap_int_list(s):
    s = s.strip()
    assert s.startswith('[') and s.endswith(']'), s[:80]
    inner = s[1:-1].strip()
    if not inner:
        return []
    return [int(x.strip()) for x in inner.split(',')]


def parse_gap_nested_int_list(s):
    # e.g. "[ [ 1, 0 ], [ 0, 1 ] ]" -> [[1,0],[0,1]]
    return json.loads(re.sub(r'\s+', ' ', s.strip()).replace('[ ', '[').replace(' ]', ']')
                       .replace(', ', ',').replace(' ,', ','))


def parse_bool(s):
    return s.strip() == 'true'


windows = []
i = 0
cur = None
cur_rep = None
while i < len(lines):
    line = lines[i]
    if line.startswith('WINDOW_ID='):
        if cur is not None:
            windows.append(cur)
        wid = parse_gap_int_list(line[len('WINDOW_ID='):])
        cur = {'window_id': wid, 'reps': []}
    elif line.startswith('dimV='):
        cur['dimV'] = int(line[len('dimV='):])
    elif line.startswith('dBasis='):
        cur['dBasis'] = int(line[len('dBasis='):])
    elif line.startswith('kappa='):
        cur['kappa'] = int(line[len('kappa='):])
    elif line.startswith('m0xy='):
        cur['m0xy'] = parse_gap_int_list(line[len('m0xy='):])
    elif line.startswith('nWords='):
        cur['nWords'] = int(line[len('nWords='):])
    elif line.startswith('firstWord='):
        m = re.search(r'firstWord="(.*)"', line)
        cur['firstWord'] = m.group(1)
    elif line.startswith('rankD='):
        cur['rankD'] = int(line[len('rankD='):])
    elif line.startswith('dimKerD='):
        cur['dimKerD'] = int(line[len('dimKerD='):])
    elif line.startswith('rankU='):
        cur['rankU'] = int(line[len('rankU='):])
    elif line.startswith('C2='):
        cur['C2'] = parse_bool(line[len('C2='):])
    elif line.startswith('C3='):
        cur['C3'] = parse_bool(line[len('C3='):])
    elif line.startswith('basisWords='):
        # nested list of int lists
        cur['basisWords'] = parse_gap_nested_int_list(line[len('basisWords='):])
    elif line.startswith('S1_bits='):
        cur['S1_bits'] = parse_gap_nested_int_list(line[len('S1_bits='):])
    elif line.startswith('S2_bits='):
        cur['S2_bits'] = parse_gap_nested_int_list(line[len('S2_bits='):])
    elif line.startswith('REP_START'):
        m = re.search(r'rep=(\w+) m=(-?\d+) u=(-?\d+) verdict="([^"]+)"', line)
        cur_rep = {'rep': m.group(1), 'm': int(m.group(2)), 'u': int(m.group(3)), 'verdict': m.group(4)}
    elif line.startswith('f_sigma_word='):
        cur_rep['f_sigma_word'] = parse_gap_int_list(line[len('f_sigma_word='):])
    elif line.startswith('Amat1_bits='):
        cur_rep['Amat1_bits'] = parse_gap_nested_int_list(line[len('Amat1_bits='):])
    elif line.startswith('Amat2_bits='):
        cur_rep['Amat2_bits'] = parse_gap_nested_int_list(line[len('Amat2_bits='):])
    elif line.startswith('r1coeffs_bits='):
        cur_rep['r1coeffs_bits'] = parse_gap_int_list(line[len('r1coeffs_bits='):])
    elif line.startswith('r2coeffs_bits='):
        cur_rep['r2coeffs_bits'] = parse_gap_int_list(line[len('r2coeffs_bits='):])
    elif line.startswith('witness_support_size='):
        cur_rep['witness_support_size'] = int(line[len('witness_support_size='):])
    elif line.startswith('direct_verification_zero='):
        cur_rep['direct_verification_zero'] = parse_bool(line[len('direct_verification_zero='):])
    elif line.startswith('fredholm_lambda_len='):
        cur_rep['fredholm_lambda_len'] = int(line[len('fredholm_lambda_len='):])
    elif line.startswith('fredholm_lambda_bits='):
        cur_rep['fredholm_lambda_bits'] = parse_gap_int_list(line[len('fredholm_lambda_bits='):])
    elif line.startswith('fredholm_check_lambda_dot_target='):
        cur_rep['fredholm_check_lambda_dot_target'] = int(line[len('fredholm_check_lambda_dot_target='):])
    elif line.startswith('REP_END'):
        cur['reps'].append(cur_rep)
        cur_rep = None
    i += 1
if cur is not None:
    windows.append(cur)

print('parsed windows:', len(windows))
for w in windows:
    print(w['window_id'], 'dimV=', w['dimV'], 'dBasis=', w['dBasis'], 'kappa=', w['kappa'],
          'nWords=', w['nWords'], 'C2=', w['C2'], 'C3=', w['C3'],
          'len(S1_bits)=', len(w['S1_bits']), 'len(S1_bits[0])=', len(w['S1_bits'][0]),
          'len(basisWords)=', len(w['basisWords']))
    for r in w['reps']:
        extra = ''
        if r['verdict'] == 'SURVIVES-K':
            extra = f"witness_support_size={r['witness_support_size']} direct_verification_zero={r['direct_verification_zero']}"
        else:
            extra = f"fredholm_lambda_len={r['fredholm_lambda_len']} check_dot_target={r['fredholm_check_lambda_dot_target']}"
        print('  ', r['rep'], r['verdict'], extra, 'len(Amat1)=', len(r['Amat1_bits']))

with open('scratchpad/v3_parsed.json', 'w', encoding='utf-8') as fh:
    json.dump(windows, fh)
print('WROTE scratchpad/v3_parsed.json')
