// scratchpad/verify_a25_class_cnf.mjs -- ad hoc spot check (not the
// committed checker): evaluate the ACTUAL WRITTEN DIMACS FILE
// search/sat/out/a25_class.cnf against an assignment built purely from
// search/sat/fixtures/witness_a25_2transitive.json (independent of
// encode_a25.py's Python code -- this file re-derives the X/D/B id
// scheme itself, does not import the encoder).
import { readFileSync } from "node:fs";

const N = 25;
const fixture = JSON.parse(readFileSync("search/sat/fixtures/witness_a25_2transitive.json", "utf8"));
const aImg = fixture.a_images_1indexed;
const bImg = fixture.b_images_1indexed;

const PAIRS = [];
for (let i = 1; i <= N; i++) for (let j = i + 1; j <= N; j++) PAIRS.push([i, j]);
const PAIR_IDX = new Map();
PAIRS.forEach(([i, j], k) => PAIR_IDX.set(`${i},${j}`, k + 1));
const X_BASE = 0, X_COUNT = PAIRS.length;
function Xvar(i, j) { if (i > j) [i, j] = [j, i]; return X_BASE + PAIR_IDX.get(`${i},${j}`); }
const D_BASE = X_BASE + X_COUNT;
function Dvar(i) { return D_BASE + i; }
const B_BASE = D_BASE + N;
function Bvar(i, k) { return B_BASE + (i - 1) * N + k; }

const trueSet = new Set();
for (let i = 1; i <= N; i++) {
  const ai = aImg[i - 1];
  if (ai === i) trueSet.add(Dvar(i)); else trueSet.add(Xvar(i, ai));
  trueSet.add(Bvar(i, bImg[i - 1]));
}

const text = readFileSync("search/sat/out/a25_class.cnf", "utf8");
let nvars = 0, nclauses = 0, violated = 0;
const violatedList = [];
let clauseIdx = 0;
for (const line of text.split("\n")) {
  const t = line.trim();
  if (t.length === 0 || t.startsWith("c")) continue;
  if (t.startsWith("p")) {
    const parts = t.split(/\s+/);
    nvars = Number(parts[2]); nclauses = Number(parts[3]);
    continue;
  }
  clauseIdx++;
  const lits = t.split(/\s+/).map(Number).filter((x) => x !== 0);
  const sat = lits.some((lit) => (lit > 0 ? trueSet.has(lit) : !trueSet.has(-lit)));
  if (!sat) { violated++; violatedList.push({ clauseIdx, lits }); }
}
console.log(JSON.stringify({
  declared_nvars: nvars, declared_nclauses: nclauses,
  clauses_read: clauseIdx, violated, sample_violations: violatedList.slice(0, 5),
}, null, 2));
process.exit(violated === 0 ? 0 : 1);
