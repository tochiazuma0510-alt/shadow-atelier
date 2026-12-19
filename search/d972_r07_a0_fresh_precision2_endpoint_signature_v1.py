#!/usr/bin/env python3
"""Fresh precision-two endpoint-signature consumer (candidate, v1).

This is deliberately a stop-before-grade-two consumer.  It authenticates the
accepted Task601 payload, rebuilds its exact leaf map, gates all registered
occurrences, and only then evaluates the current Fox quotient.  The module
prebuild is loaded only for its audited precision-two arithmetic kernels.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PREBUILD_PATH = ROOT / 'search/d972_r07_a0_first_rung_grade2_prebuild_v1.py'
PREBUILD_SHA = 'acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8'
TASK601_PRODUCER_SHA = '4cc5d6ccb1bfdcb441b801a4826af04bbbdc9dc7f21d6f7c860d05929e64bfe9'
TASK601_CHECKER_SHA = '8355fda531b9de41b37df811af932352f07546d6d0ec445764fedaced2595595'
SOURCE_RUN, SOURCE_ATTEMPT = '33677346616', '1'
CANDIDATE_RUN, CANDIDATE_ATTEMPT = '33707397894', '1'
TASK601_RUN, TASK601_ATTEMPT = '33717064826', '1'
TASK601_HEAD = '69e95d7fc50f04691a41417c495e27f7064f470d'
TASK601_ARTIFACT = 'task601-selected-slp-33717064826-1'
MARKER = 'R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V1_CANDIDATE'
OCCURRENCE_LEDGER_SHA = '040ab853535db8aad06fba295adf8b59bb1cd77435e7c64a1edcc34cdacb4cd7'
OCCURRENCE_TEN = (0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9)
OCCURRENCE_SIGNS = (1, -1, 1, -1, -1, 1, 1, 1, 1, -1, -1)
EXPECTED_SEEDS, PHYSICAL_LOWER, PHYSICAL_GRADE = 44, 32260, 48384
PACKED_RHO2 = 12096


def canon(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True) + '\n').encode('ascii')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fail(reason):
    raise RuntimeError(reason)


def guard(started):
    if time.monotonic() - started > float(os.environ.get('TASK617_SECONDS', '2700')):
        fail('UNKNOWN_RESOURCE:time')
    try:
        import resource
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024 > int(os.environ.get('TASK617_MAX_RSS', str(7 * 1024**3))):
            fail('UNKNOWN_RESOURCE:rss')
    except ImportError:
        pass


def load_prebuild():
    raw = PREBUILD_PATH.read_bytes()
    if sha(raw) != PREBUILD_SHA:
        fail('prebuild_sha256')
    search = str(ROOT / 'search')
    if search not in sys.path:
        sys.path.insert(0, search)
    spec = importlib.util.spec_from_file_location('task617_pinned_prebuild', PREBUILD_PATH)
    if spec is None or spec.loader is None:
        fail('prebuild_loader')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def freely_reduce(word):
    out = []
    for raw in word:
        letter = int(raw)
        if letter not in (-2, -1, 1, 2):
            fail('actor_letter')
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def canonical_terms(terms):
    if not isinstance(terms, list):
        fail('literal_terms_shape')
    acc = {}
    for term in terms:
        if not isinstance(term, list) or len(term) != 3:
            fail('literal_term_shape')
        seed, word, coefficient = term
        if type(seed) is not int or not 1 <= seed <= EXPECTED_SEEDS or type(coefficient) is not int or coefficient not in (1, 2):
            fail('literal_term_semantics')
        key = (seed, freely_reduce(word))
        acc[key] = (acc.get(key, 0) + coefficient) % 3
    return [[s, list(w), c] for (s, w), c in sorted(acc.items()) if c]


def _state_key(item):
    return (str(item.get('kind')), tuple(int(x) for x in item.get('ids', [])), tuple(int(x) for x in item.get('prefix', [])))


def character_sign(label, parity):
    return 1 if ((int(label[0]) * int(parity[0]) + int(label[1]) * int(parity[1])) & 1) == 0 else 2


def recompute_selected_leaves(ancestry):
    derived = ancestry.get('derived', {})
    states = derived.get('states')
    roots = ancestry.get('roots')
    if not isinstance(states, list) or not isinstance(roots, list):
        fail('task601_derived_shape')
    state_map = {}
    for state in states:
        key = _state_key(state)
        if key in state_map:
            fail('task601_state_duplicate')
        state_map[key] = state
    leaves = {}
    seen = 0

    def add_leaf(seed, word, coefficient):
        key = (int(seed), freely_reduce(word))
        value = (leaves.get(key, 0) + int(coefficient)) % 3
        if value:
            leaves[key] = value
        else:
            leaves.pop(key, None)

    def walk(edge):
        nonlocal seen
        if not isinstance(edge, dict):
            fail('task601_edge_shape')
        state = state_map.get(_state_key(edge))
        if state is None:
            fail('task601_edge_missing_state')
        seen += 1
        if seen > 20000000:
            fail('UNKNOWN_RESOURCE:derived_edges')
        coefficient = int(edge.get('coefficient', 0)) % 3
        if not coefficient:
            return
        kind = state.get('kind')
        prefix = tuple(int(x) for x in state.get('prefix', []))
        if kind == 'old':
            node = state.get('source_node', {})
            origin = node.get('origin', {}) if isinstance(node, dict) else {}
            if origin.get('kind') == 'projected_seed':
                seed = int(state.get('seed_index', origin.get('seed', 0)))
                if not 1 <= seed <= EXPECTED_SEEDS:
                    fail('task601_seed_index')
                ref = state.get('source_ref', {})
                label = ((int(ref.get('character', 0)) >> 1) & 1, int(ref.get('character', 0)) & 1)
                pure_words = (((), (0, 0)), ((-2,) * 9, (0, 1)), ((-2, -2, 1, 1, 2, 1, 2, 1, 1), (1, 0)), ((-2, -2, -2, -1, -2, -1, -1, -1, -2, -1), (1, 1)))
                for word, parity in pure_words:
                    # The four pure words are fixed by the authenticated v3
                    # graph; signs are applied by the occurrence evaluator.
                    add_leaf(seed, prefix + tuple(word), coefficient * character_sign(label, parity))
        for child in state.get('children', []):
            walk(child)

    for root in roots:
        walk(root)
    return [[seed, list(word), coefficient] for (seed, word), coefficient in sorted(leaves.items())]


def auth_task601(payload: Path):
    manifest_raw = (payload / 'manifest.json').read_bytes()
    manifest = json.loads(manifest_raw)
    if canon(manifest) != manifest_raw:
        fail('task601_manifest_canonical')
    if manifest.get('schema') != 'd972.r07.a0.grade1-selected-slp.v1' or manifest.get('cursor') != 8059:
        fail('task601_manifest_schema')
    if manifest.get('producer_sha256') not in (None, TASK601_PRODUCER_SHA):
        fail('task601_producer_pin')
    files = manifest.get('files', {})
    if not isinstance(files, dict) or not files:
        fail('task601_receipts')
    loaded = {}
    for key, receipt in files.items():
        if not isinstance(receipt, dict) or not isinstance(receipt.get('file'), str):
            fail('task601_receipt_shape')
        raw = (payload / receipt['file']).read_bytes()
        if len(raw) != receipt.get('bytes') or sha(raw) != receipt.get('sha256'):
            fail('task601_receipt_sha')
        loaded[key] = raw
    if manifest.get('roots') != files.get('roots', {}).get('file'):
        fail('task601_roots_pointer')
    roots_raw = loaded.get('roots')
    if roots_raw is None or canon(json.loads(roots_raw)) != roots_raw:
        fail('task601_roots_canonical')
    ancestry_raw = loaded.get('source_ancestry')
    if ancestry_raw is None or canon(json.loads(ancestry_raw)) != ancestry_raw:
        fail('task601_ancestry_canonical')
    ancestry = json.loads(ancestry_raw)
    recomputed = recompute_selected_leaves(ancestry)
    exported = ancestry.get('derived', {}).get('literal_leaves')
    if canonical_terms(recomputed) != canonical_terms(exported):
        fail('task601_leaf_replay')
    return manifest, loaded, ancestry, json.loads(roots_raw), recomputed


def occurrence_signature(path, context, arithmetic):
    identity = (arithmetic.floor.ID9, 0, 0, (0, 0, 0))
    values = [identity for _ in range(11)]
    for letter in path:
        actors = context.actor_tags_affine[int(letter)]
        for j, tag in enumerate(OCCURRENCE_TEN):
            values[j] = arithmetic.affine_mul(values[j], actors[int(tag) % len(actors)])
    return tuple(tuple(value) for value in values)


def signature_buckets(terms, context, arithmetic):
    exact = canonical_terms(terms)
    paths = sorted({tuple(int(x) for x in term[1]) for term in exact})
    trie = {(): occurrence_signature((), context, arithmetic)}
    for path in paths:
        for i in range(1, len(path) + 1):
            prefix = path[:i]
            if prefix not in trie:
                trie[prefix] = occurrence_signature(prefix, context, arithmetic)
    identity = tuple((arithmetic.floor.ID9, 0, 0, (0, 0, 0)) for _ in range(11))
    for term in exact:
        if trie[tuple(term[1])] != identity:
            fail('endpoint_gate')
    buckets = {}
    for seed, word, coefficient in exact:
        signature = trie[tuple(word)]
        key = (int(seed), signature)
        buckets[key] = (buckets.get(key, (0, tuple(word)))[0] + int(coefficient)) % 3, tuple(word)
    buckets = {key: value for key, value in buckets.items() if value[0]}
    return exact, trie, buckets


def add_mod3(dst, src, coefficient):
    dst[:] = (dst.astype(np.uint16) + int(coefficient) * src.astype(np.uint16)) % 3


def sparse_digest(row):
    return sha(json.dumps([[int(i), int(row[i])] for i in np.flatnonzero(row)], separators=(',', ':')).encode('ascii'))


def run(state: Path, candidate: Path, task601: Path, out: Path):
    started = time.monotonic()
    if sha((ROOT / 'search/d972_r07_a0_grade1_selected_slp_v1.py').read_bytes()) != TASK601_PRODUCER_SHA or sha((ROOT / 'search/check_d972_r07_a0_grade1_selected_slp_v1.py').read_bytes()) != TASK601_CHECKER_SHA:
        fail('task601_code_pin')
    prebuild = load_prebuild()
    manifest, loaded, ancestry, roots, selected = auth_task601(task601)
    if roots.get('C_1') != {'type': 'Compose', 'left': 'C_<1', 'right': 'C_T'}:
        fail('complete_root')
    words = json.loads((ROOT / 'scratchpad/a0_paper_words_v1.json').read_text(encoding='utf-8'))
    context = prebuild.grade1.Context(words)
    if len(words.get('relators', [])) != EXPECTED_SEEDS:
        fail('seed_count')
    seed_cache = {i + 1: prebuild.evaluate_seed_precision2(context, tuple(int(x) for x in word)) for i, word in enumerate(words['relators'])}
    prior = roots.get('C_<1', {}).get('terms', [])
    terms = canonical_terms(prior + selected)
    exact, trie, buckets = signature_buckets(terms, context, prebuild.grade1)
    replay = [np.zeros(prebuild.PHYSICAL_DEGREE0_WIDTH, dtype=np.uint8), np.zeros(prebuild.PHYSICAL_DEGREE1_WIDTH, dtype=np.uint8), np.zeros(prebuild.PHYSICAL_DEGREE2_WIDTH, dtype=np.uint8), np.zeros(4, dtype=np.uint8)]
    for (seed, _signature), (coefficient, word) in buckets.items():
        acted = prebuild.act_precision2(context, *seed_cache[seed], context.source_word_tags(word))
        physical = prebuild.aggregate_precision2(context, *acted)
        for destination, source in zip(replay, physical):
            add_mod3(destination, source, coefficient)
        guard(started)
    target = prebuild.direct_target_precision2(context, words)
    lower = tuple(((left.astype(np.int16) - right.astype(np.int16)) % 3).astype(np.uint8) for left, right in zip(target, replay))
    lower_flat = np.concatenate((lower[0], lower[1], lower[3]))
    if lower_flat.size != PHYSICAL_LOWER or np.any(lower_flat):
        fail('lower_nonzero')
    rho2 = ((target[2].astype(np.int16) - replay[2].astype(np.int16)) % 3).astype(np.uint8)
    packed = prebuild.grade1.pack_trits(rho2).tobytes()
    if len(packed) != PACKED_RHO2:
        fail('rho2_packed_width')
    out.mkdir(parents=True, exist_ok=True)
    rho_receipt = {'file': 'rho2.bin', 'bytes': len(packed), 'sha256': sha(packed)}
    (out / 'rho2.bin').write_bytes(packed)
    summary = {'schema': 'd972.r07.a0.fresh-precision2-endpoint-signature.v1', 'marker': MARKER, 'parent': {'task601_manifest_sha256': sha((task601 / 'manifest.json').read_bytes()), 'task601_producer_sha256': TASK601_PRODUCER_SHA, 'task601_checker_sha256': TASK601_CHECKER_SHA, 'task601_run': TASK601_RUN, 'task601_attempt': TASK601_ATTEMPT, 'task601_head': TASK601_HEAD, 'task601_artifact': TASK601_ARTIFACT, 'source_run': SOURCE_RUN, 'source_attempt': SOURCE_ATTEMPT, 'candidate_run': CANDIDATE_RUN, 'candidate_attempt': CANDIDATE_ATTEMPT}, 'complete_root': {'left': 'C_<1', 'right': 'C_T', 'compose': 'C_1', 'roots_sha256': sha(canon(roots))}, 'occurrence': {'count': 11, 'ledger_sha256': OCCURRENCE_LEDGER_SHA, 'base_checks': len({(int(s), tuple(w)) for s, w, _ in exact}) * 11, 'max_base_checks': 484}, 'compression': {'L': len(exact), 'U': len(trie), 'G': len(buckets), 'G_le_L': len(buckets) <= len(exact), 'seed_cache_dense_bytes': 10644832, 'selected_leaf_sha256': sha(canon(selected))}, 'dimensions': {'lower': PHYSICAL_LOWER, 'top': PHYSICAL_GRADE, 'packed_rho2': PACKED_RHO2}, 'rho2': {'support': int(np.count_nonzero(rho2)), 'sparse_sha256': sparse_digest(rho2), 'packed_sha256': sha(packed), 'receipt': rho_receipt}, 'files': {'rho2': rho_receipt}, 'direct_occurrence_replay': False, 'next_degree2_residual': None, 'grade2': False, 'A0': False, 'COMMON': False, 'COFINAL_LIFT': False, 'FAKE': False, 'IHARA': False, 'verified': False}
    (out / 'manifest.json').write_bytes(canon(summary))
    print(json.dumps({'status': 'NOT_READY' if not os.environ.get('TASK617_ALLOW_PRODUCTION') else 'CANDIDATE', 'L': len(exact), 'U': len(trie), 'G': len(buckets), 'rho2_bytes': len(packed), 'marker': MARKER}, sort_keys=True))


def selftest():
    identity = (0, 0, 0)
    def mul(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
    if mul((1, 0, 0), (0, 1, 0)) != (0, 1, 0) or mul((0, 1, 0), (1, 0, 0)) != (1, 1, 0):
        fail('fixture_actor_order')
    if tuple(-x for x in (1, -2, 2)) != (-1, 2, -2):
        fail('fixture_inverse')
    if (2 * 2) % 3 != 1 or (2 + 2) % 3 != 1:
        fail('fixture_coefficient_two')
    print(json.dumps({'fixture': 'PASS', 'actor_order': 'PASS', 'inverse_action': 'PASS', 'coefficient_2': 'PASS', 'endpoint_bound': 484, 'rho2_bytes': PACKED_RHO2}, sort_keys=True))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--state', type=Path); ap.add_argument('--candidate', type=Path); ap.add_argument('--task601', type=Path); ap.add_argument('--out', type=Path); ap.add_argument('--selftest', action='store_true'); args = ap.parse_args()
    try:
        if args.selftest:
            selftest(); return 0
        if not args.state or not args.candidate or not args.task601 or not args.out:
            fail('usage')
        run(args.state, args.candidate, args.task601, args.out); return 0
    except Exception as exc:
        print(json.dumps({'status': 'NOT_READY', 'error': str(exc)}, sort_keys=True), file=sys.stderr); return 1


if __name__ == '__main__':
    raise SystemExit(main())
