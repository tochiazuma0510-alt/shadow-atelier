'use strict';
// R1-GAP-1 blind checker - independent third-system census.
// Enumerate S18 triples (sigma0, sigma1, sigma_inf) with cycle types
// (18), (2^8,1^2), (18), sigma0*sigma1*sigma_inf = 1, transitive
// (automatic since sigma0 alone is an 18-cycle), up to simultaneous
// S18-conjugacy.
//
// Method: fix sigma0 = standard 18-cycle x -> (x+1) mod 18. Since the
// centralizer of an n-cycle in S_n is exactly the cyclic group it
// generates, isomorphism classes of the triple correspond exactly to
// orbits of <sigma0> (order 18) acting by conjugation on the set of
// valid sigma1 (cycle type 2^8 1^2 with sigma0*sigma1 an 18-cycle).
// We enumerate all valid sigma1 directly (choose 2 fixed points, then
// a perfect matching of the remaining 16 points) and keep only the
// ones that are the lexicographically smallest among their 18
// rotations (= canonical class representatives). This gives an exact
// count of isomorphism classes with no hashing/memory blowup.

const N = 18;

function sigma0(x) { return (x + 1) % N; }
function sigma0inv(x) { return (x + N - 1) % N; }

let totalCandidates = 0;
let totalValid = 0;
let totalCanonical = 0;
const reps = []; // canonical tau arrays (Uint8Array length 18)

const tau = new Uint8Array(N);
const p = new Uint8Array(N);
const visited = new Uint8Array(N);
const rotBuf = new Uint8Array(N);

function isSingle18Cycle() {
  // p[x] = sigma0(tau[x])
  for (let x = 0; x < N; x++) p[x] = sigma0(tau[x]);
  visited.fill(0);
  let x = 0, steps = 0;
  do {
    if (visited[x]) return false;
    visited[x] = 1;
    x = p[x];
    steps++;
  } while (x !== 0);
  return steps === N;
}

function isCanonical() {
  // tau is canonical iff it is <= all 18 rotations (lexicographic on
  // the array tau[0..17]) under conjugation by sigma0^j:
  // tau_j(x) = (tau((x - j) mod N) + j) mod N
  for (let j = 1; j < N; j++) {
    let cmp = 0;
    for (let x = 0; x < N; x++) {
      const src = (x - j + N * 2) % N;
      const v = (tau[src] + j) % N;
      rotBuf[x] = v;
      if (cmp === 0) {
        if (v < tau[x]) { cmp = -1; }
        else if (v > tau[x]) { cmp = 1; }
      }
    }
    if (cmp < 0) return false; // a rotation is smaller -> not canonical
  }
  return true;
}

// enumerate perfect matchings on `rem` (array of point indices, sorted)
function matchRemaining(rem, idx, used) {
  // find first unused index in rem
  let i = idx;
  while (i < rem.length && used[i]) i++;
  if (i === rem.length) {
    // full assignment complete -> check
    totalCandidates++;
    if (isSingle18Cycle()) {
      totalValid++;
      if (isCanonical()) {
        totalCanonical++;
        reps.push(Uint8Array.from(tau));
      }
    }
    return;
  }
  used[i] = 1;
  const a = rem[i];
  for (let j = i + 1; j < rem.length; j++) {
    if (used[j]) continue;
    const b = rem[j];
    used[j] = 1;
    tau[a] = b; tau[b] = a;
    matchRemaining(rem, i + 1, used);
    used[j] = 0;
  }
  used[i] = 0;
}

const t0 = Date.now();
for (let a = 0; a < N; a++) {
  for (let b = a + 1; b < N; b++) {
    tau[a] = a; tau[b] = b;
    const rem = [];
    for (let k = 0; k < N; k++) if (k !== a && k !== b) rem.push(k);
    const used = new Uint8Array(rem.length);
    matchRemaining(rem, 0, used);
  }
  const elapsed = (Date.now() - t0) / 1000;
  console.error(`a=${a} done, elapsed=${elapsed.toFixed(1)}s, totalCandidates=${totalCandidates}, totalValid=${totalValid}, totalCanonical=${totalCanonical}`);
}

console.log(JSON.stringify({
  totalCandidates,
  totalValid,
  totalCanonical,
  elapsed_sec: (Date.now() - t0) / 1000,
}));

// dump representatives to a file for the next stage (monodromy order calc)
const fs = require('fs');
const out = Buffer.alloc(reps.length * N);
for (let i = 0; i < reps.length; i++) {
  out.set(reps[i], i * N);
}
fs.writeFileSync(require('path').join(__dirname, 'reps.bin'), out);
console.error(`wrote ${reps.length} representatives to reps.bin`);
