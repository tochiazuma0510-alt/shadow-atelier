'use strict';
// Compute |Mon(<sigma0,tau>)| for each canonical representative tau found
// by census.js, via a direct orbit/Schreier-generator stabilizer chain
// (correct orbit-stabilizer theorem application at each base point;
// not a fully-optimized BSGS but exact).

const N = 18;
const fs = require('fs');
const path = require('path');

function ident() { const a = new Array(N); for (let i = 0; i < N; i++) a[i] = i; return a; }
function compose(f, g) { // apply g then f
  const r = new Array(N);
  for (let i = 0; i < N; i++) r[i] = f[g[i]];
  return r;
}
function inverse(f) {
  const r = new Array(N);
  for (let i = 0; i < N; i++) r[f[i]] = i;
  return r;
}
function key(p) { return p.join(','); }

const sigma0 = new Array(N);
for (let i = 0; i < N; i++) sigma0[i] = (i + 1) % N;

function groupOrder(gensIn) {
  let gens = gensIn.slice();
  let order = 1n;
  const usedBase = new Set();
  for (let base = 0; base < N; base++) {
    if (usedBase.has(base)) continue;
    if (gens.length === 0) break;
    // orbit of base under current gens
    const orbit = [base];
    const uMap = new Map();
    uMap.set(base, ident());
    const seen = new Set([base]);
    for (let idx = 0; idx < orbit.length; idx++) {
      const x = orbit[idx];
      const ux = uMap.get(x);
      for (const g of gens) {
        const y = g[x];
        if (!seen.has(y)) {
          seen.add(y);
          orbit.push(y);
          uMap.set(y, compose(g, ux));
        }
      }
    }
    order *= BigInt(orbit.length);
    // Schreier generators for stabilizer of base
    const newGensSet = new Map();
    for (const x of orbit) {
      const ux = uMap.get(x);
      for (const g of gens) {
        const y = g[x];
        const uy = uMap.get(y);
        const s = compose(inverse(uy), compose(g, ux));
        // skip identity
        let isId = true;
        for (let i = 0; i < N; i++) if (s[i] !== i) { isId = false; break; }
        if (!isId) {
          const k = key(s);
          if (!newGensSet.has(k)) newGensSet.set(k, s);
        }
      }
    }
    gens = Array.from(newGensSet.values());
    usedBase.add(base);
  }
  return order;
}

// --- load representatives ---
const repsPath = path.join(__dirname, 'reps.bin');
const buf = fs.readFileSync(repsPath);
const count = buf.length / N;
console.error(`loaded ${count} representatives`);

const limit = process.argv[2] ? parseInt(process.argv[2], 10) : count;
const startIdx = process.argv[3] ? parseInt(process.argv[3], 10) : 0;
const endIdx = Math.min(count, startIdx + limit);

const dist = new Map(); // order -> count
let targetOrder = null;
let targetIdx = -1;

// lambda9 target triple from cert (raw, permitted): d2_gate_v1_20260813.json
// sigma0_target = 18-cycle (1,11,8,13,6,15,4,17,2,10,9,12,7,14,5,16,3,18) [1-indexed]
// sigma1_target = (2,9)(3,8)(4,7)(5,6)(10,17)(11,16)(12,15)(13,14) [1-indexed, fixes 1,18]
// Convert to 0-indexed and to our canonical frame (sigma0 = standard cycle x->x+1 mod 18):
// find g such that g * sigma0_target * g^-1 = sigma0 (standard), i.e. g maps the
// cycle sequence of sigma0_target, in order, to 0,1,2,...,17.
const sigma0TargetCycle1idx = [1,11,8,13,6,15,4,17,2,10,9,12,7,14,5,16,3,18];
const sigma0TargetCycle0idx = sigma0TargetCycle1idx.map(v => v - 1);
// g maps sigma0TargetCycle0idx[k] -> k  (so that conjugated sigma0_target becomes standard cycle)
const g = new Array(N);
for (let k = 0; k < N; k++) g[sigma0TargetCycle0idx[k]] = k;
const ginv = inverse(g);

const sigma1TargetPairs1idx = [[2,9],[3,8],[4,7],[5,6],[10,17],[11,16],[12,15],[13,14]];
const sigma1Target = ident();
for (const [a,b] of sigma1TargetPairs1idx) {
  sigma1Target[a-1] = b-1;
  sigma1Target[b-1] = a-1;
}
// sigma1 fixes 1 and 18 (1-indexed) i.e. 0 and 17 (0-indexed) already via ident() default only for those not touched -- verify
// conjugate: tauTarget = g * sigma1Target * g^-1
const tauTarget = compose(g, compose(sigma1Target, ginv));

// canonicalize tauTarget under rotation by sigma0^j to find canonical form
function rotate(tau, j) {
  const r = new Array(N);
  for (let x = 0; x < N; x++) {
    const src = ((x - j) % N + N) % N;
    r[x] = (tau[src] + j) % N;
  }
  return r;
}
let canonicalTauTarget = tauTarget;
for (let j = 0; j < N; j++) {
  const r = rotate(tauTarget, j);
  if (key(r) < key(canonicalTauTarget)) canonicalTauTarget = r;
}
const canonicalTauTargetKey = key(canonicalTauTarget);
console.error('canonical tauTarget:', canonicalTauTargetKey);
// sanity: verify sigma0*tauTarget is 18-cycle and consistent
{
  const prod = compose(sigma0, tauTarget);
  const seen = new Set(); let x=0, steps=0;
  while(!seen.has(x)){seen.add(x); x=prod[x]; steps++;}
  console.error('sigma0*tauTarget cycle length check:', steps, 'seen size', seen.size);
}

const t0 = Date.now();
for (let i = startIdx; i < endIdx; i++) {
  const tau = new Array(N);
  for (let k = 0; k < N; k++) tau[k] = buf[i * N + k];
  const ord = groupOrder([sigma0, tau]);
  const ordStr = ord.toString();
  dist.set(ordStr, (dist.get(ordStr) || 0) + 1);
  if (key(tau) === canonicalTauTargetKey) {
    targetOrder = ordStr;
    targetIdx = i;
  }
  if ((i - startIdx) % 100000 === 0 && i > startIdx) {
    console.error(`processed ${i - startIdx} / ${endIdx - startIdx}, elapsed=${((Date.now()-t0)/1000).toFixed(1)}s`);
  }
}

console.log(JSON.stringify({
  startIdx, endIdx, count: endIdx - startIdx,
  elapsed_sec: (Date.now() - t0) / 1000,
  dist: Object.fromEntries(dist),
  targetOrder, targetIdx,
}, null, 2));
