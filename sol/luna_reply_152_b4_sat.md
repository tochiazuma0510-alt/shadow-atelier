# Luna reply 152 — B4 finite permutation SAT lane

Status: implementation ready, calculation blocked fail-closed on two required
independent inputs. No local GAP run, workflow dispatch, commit, or push was
performed.

Preflight repair: GHA run `31915040203` stopped before mathematics at
`Sort(keyRows,(a,b)->...)` (GAP 4.16 parser error, line 169). The producer was
repaired to the GAP-compatible `function(a,b) ... end` form, and a repository
audit found no remaining multi-argument arrow in the affected GAP scripts.
The low-index producer now also exports the 158-word relator JSON (with the
frozen relator digest) on an all-pass run, using
`D972_B4_RELATOR_OUTPUT` to select its output path.

It exports the matching `d972-b4-word-key-artifact/v1` JSON as well (override
`D972_B4_WORD_KEY_OUTPUT`). `D972_B4_RELATOR_ONLY := true;;` exits immediately
after both artifacts, providing a short input-preparation dispatch without
launching the bounded subgroup enumeration.

Added:

- `search/sat/encode_d972_b4_perm_v1.py`: degree-6 default (degree 2–8
  accepted) DIMACS encoder. It allocates six permutation matrices, exact-one
  rows/columns, all 158 signed U_M relator identities, rho^5 on all six
  generators, and a non-identity disjunction for one selected roof word in the
  exact order rho^4, rho^3, rho^2, rho, 1. The selected word is bound to one
  row of the independently generated 972-row word/key artifact. The rho^5
  clauses encode `rho^5(g_i) * g_i^-1 = 1`, not the stronger and incorrect
  `rho^5(g_i)=1`.
- `search/sat/check_d972_b4_perm_model_v1.py`: independent fail-closed
  checker (no import of the encoder). It parses the solver model, checks every CNF clause, reconstructs
  all six permutations, verifies bijections, all 158 relators, rho^5, target
  row/key and artifact digests, checks manifest CNF SHA-256 plus parsed
  variable/clause counts, then recomputes the roof defect. A nonidentity
  receipt contains six images, rho words, all relators, the defect, target row,
  CNF hash, and artifact hash.

Frozen gates enforced by both sides:

```
relators:   158 words, sha256=12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
target keys: 972 rows,  sha256=9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
```

The repository has producers and independent checkers, but no generated JSON
inputs are currently present. Therefore no honest `cnf_path`/SHA256 or SAT
verdict can be reported in this turn. The encoder refuses either missing input
or a digest mismatch; it cannot silently use an empty or synthetic relation
set.

Checks run:

```
python -B -m py_compile search/sat/encode_d972_b4_perm_v1.py search/sat/check_d972_b4_perm_model_v1.py
python -B search/sat/encode_d972_b4_perm_v1.py --self-test
python -B search/sat/check_d972_b4_perm_model_v1.py --self-test
python -B search/sat/encode_d972_b4_perm_v1.py --help
python -B search/sat/check_d972_b4_perm_model_v1.py --help
git diff --check -- search/sat/encode_d972_b4_perm_v1.py search/sat/check_d972_b4_perm_model_v1.py
```

All passed, including the actual positive/tamper self-tests. A degree-2
in-memory circuit smoke test produced 1,648 variables
and 8,095 clauses; it used no repository or GAP input and is not a mathematical
run. An independent positive tiny semantic test with all six generators equal
to the transposition `(2,1)` passed rho^5 equality and produced the expected
nonidentity roof defect `(2,1)` for target word `[1]`.

After the two inputs are independently produced and checked, the following
GHA handoff is provisional for `target-index=0`; index 0 has no presumed
mathematical significance. The `--target-index` option must be varied after
artifact inspection to search nonempty/distinct target words.

The concrete provisional GHA handoff is:

First run the existing low-index producer in artifact-only mode with GAP
preamble (this is preparation, not a SAT verdict):

```gap
D972_B4_RELATOR_ONLY := true;;
D972_B4_RELATOR_OUTPUT := "ci/out/d972_b4_u_relators_v1.json";;
D972_B4_WORD_KEY_OUTPUT := "ci/out/d972_b4_word_key_artifact_v1.json";;
```

```
python -B search/check_d972_b4_word_key_artifact_v1.py ci/out/d972_b4_word_key_artifact_v1.json
python -B search/sat/encode_d972_b4_perm_v1.py --degree 6 \
  --relators ci/out/d972_b4_u_relators_v1.json \
  --word-key-artifact ci/out/d972_b4_word_key_artifact_v1.json \
  --target-index 0 --out-prefix search/sat/out/d972_b4_perm_d6_t000
sha256sum search/sat/out/d972_b4_perm_d6_t000.cnf
```

Dispatch `sat-run.yml` only after recording that SHA256, with
`cnf_path=search/sat/out/d972_b4_perm_d6_t000.cnf`, the recorded hash,
`run_label=theorem`, `out_dir=ci/out/d972_b4_perm_d6_t000`, and a sufficiently
large timeout. After a SAT result, download `model_vlines.txt` and run:

```
python -B search/sat/check_d972_b4_perm_model_v1.py \
  --cnf search/sat/out/d972_b4_perm_d6_t000.cnf \
  --manifest search/sat/out/d972_b4_perm_d6_t000.manifest.json \
  --model ci/out/model_vlines.txt \
  --relators ci/out/d972_b4_u_relators_v1.json \
  --word-key-artifact ci/out/d972_b4_word_key_artifact_v1.json \
  --receipt ci/out/d972_b4_perm_d6_receipt.json
```

SAT plus checker PASS is a finite B4-A candidate only. UNSAT excludes degree 6
only; finite all-pass/UNSAT does not establish B4-A or B4-B.
