import json, glob

killers = set()
ntested = set()
n = 0
statuses = set()
for f in sorted(glob.glob('ci/koubou158_sweep_artifacts_32509466511/koubou158-sweep-p5-shard-*/*.jsonl')):
    for line in open(f, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        killers.add(r['killer_target'])
        ntested.add(r['n_targets_tested'])
        statuses.add(r['status'])
        n += 1
print('n_records', n)
print('killers', killers)
print('n_targets_tested set', ntested)
print('statuses', statuses)
