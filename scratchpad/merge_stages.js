// Merge per-stage LINS wall-probe JSON files into a single deliverable.
// Pure merge, no reinterpretation of the recorded facts.
const fs = require('fs');
const path = require('path');

const certsDir = path.join(__dirname, '..', 'search', 'certs');
const stages = [24, 48, 96, 192];

const merged = {
  probe: 'wall_probe_20260728',
  purpose: 'size measurement only (GAP package lins, LowIndexNormalSubgroupsSearch on B3 = <a,b|aba=bab>); no mathematical claim',
  index_bound_cap_seconds: 600,
  stages: []
};

for (const n of stages) {
  const stageFile = path.join(certsDir, `wall_probe_20260728_stage_${n}.json`);
  if (fs.existsSync(stageFile)) {
    const data = JSON.parse(fs.readFileSync(stageFile, 'utf8'));
    merged.stages.push({
      stage_index_bound: data.stage_index_bound,
      status: 'completed',
      lins_elapsed_ms_Runtime: data.lins_elapsed_ms_Runtime,
      normal_subgroup_count: data.normal_subgroup_count,
      pb3_count: data.pb3_count,
      records: data.records
    });
  } else {
    merged.stages.push({
      stage_index_bound: n,
      status: 'UNKNOWN_timed_out',
      lins_elapsed_ms_Runtime: null,
      normal_subgroup_count: null,
      pb3_count: null,
      records: null
    });
  }
}

const outFile = path.join(certsDir, 'wall_probe_20260728.json');
fs.writeFileSync(outFile, JSON.stringify(merged, null, 2) + '\n');
console.log('wrote', outFile);
console.log(merged.stages.map(s => `n=${s.stage_index_bound} status=${s.status} count=${s.normal_subgroup_count} pb3=${s.pb3_count} ms=${s.lins_elapsed_ms_Runtime}`).join('\n'));
