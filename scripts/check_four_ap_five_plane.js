// Standalone Node.js checker for the anchored plane bound of 49 extras.
// Coordinate k runs through 1,2,3,4. Translating the time coordinate preserves APs.
// A ray mask records the 16 nonzero (column, scalar) vertices; zero is always selected.
'use strict';

const assert = require('node:assert/strict');
const field = [0, 1, 2, 3, 4];
const times = [1, 2, 3, 4];
const directions = [0, 1, 2, 3, 4, 5]; // slopes 0..4 and the vertical direction
const inverse = [0, 1, 3, 2, 4];
const full = 65535;
const points = field.flatMap(x => field.map(y => [x, y]));

function bitIndex(word) {
  return 31 - Math.clz32(word & -word);
}

function ray(x, y) {
  return x === 0 ? 5 : (y * inverse[x]) % 5;
}

function vertex(k, s) {
  return 1 << ((k - 1) * 4 + s - 1);
}

const bitCount = new Uint8Array(full + 1);
for (let m = 1; m <= full; m++) bitCount[m] = 1 + bitCount[m & (m - 1)];

const scalarEdges = field.flatMap(a => field.map(d => times.map(k => (a + k * d) % 5)));
const radialOccupancy = new Int32Array(full + 1).fill(-1);
const radialStates = Array.from({length: 17}, () => []);
for (let m = 0; m <= full; m++) {
  const touched = [0, 0, 0, 0];
  let legal = true;
  for (const edge of scalarEdges) {
    if (!edge.every((s, j) => s === 0 || (m & vertex(j + 1, s)))) continue;
    for (let j = 0; j < 4; j++) {
      const bit = 1 << edge[j];
      if (touched[j] & bit) legal = false;
      touched[j] |= bit;
    }
  }
  if (legal) {
    radialOccupancy[m] = touched.reduce((bits, col, j) => bits | ((col >> 1) << (4*j)), 0);
    radialStates[bitCount[m]].push(m);
  }
}
assert.equal(radialStates[9].length, 64);
assert.ok(radialStates.slice(10).every(group => group.length === 0));

// The maximum size of any legal submask of a given availability mask.
const capacity = new Uint8Array(full + 1);
for (let m = 0; m <= full; m++) {
  if (radialOccupancy[m] >= 0) {
    capacity[m] = bitCount[m];
  } else {
    for (let s = m; s; s &= s - 1) capacity[m] = Math.max(capacity[m], capacity[m ^ (s & -s)]);
  }
}

// Verify that the five sorted profiles cover every distribution of 50 vertices.
// A linear change of coordinates on the plane sends rays to rays and preserves every AP.
const profiles = ['999995', '999986', '999977', '999887', '998888'];
const rayVectors = field.map(y => [1, y]).concat([[0, 1]]);
const covered = new Set();
for (const [a, b] of points) for (const [c, d] of points) {
  if ((a*d - b*c) % 5 === 0) continue;
  const perm = rayVectors.map(([x, y]) => ray((a*x + b*y) % 5, (c*x + d*y) % 5));
  for (const p of profiles) covered.add(perm.map(i => p[i]).join(''));
}
assert.equal(covered.size, 126); // 6 nonnegative deficits 9-k_i summing to 4: C(9,4).

// Each nonradial AP meets four different rays. Within any one four-ray support,
// use a 32-bit set of edges to accelerate detecting which edges three selected rays force.
const allMixed = [];
const groups = new Map();
for (const [ax, ay] of points) for (const [dx, dy] of points) {
  if ((ax*dy - ay*dx) % 5 === 0) continue;
  const edge = Array(6).fill(0);
  for (const k of times) {
    const x = (ax + k*dx) % 5;
    const y = (ay + k*dy) % 5;
    edge[ray(x, y)] = vertex(k, x || y);
  }
  const support = directions.filter(i => edge[i]).join('');
  assert.equal(support.length, 4);
  if (!groups.has(support)) groups.set(support, []);
  groups.get(support).push(edge);
  allMixed.push(edge);
}
assert.equal(allMixed.length, 480);
assert.equal(groups.size, 15);

function buildTables(edges, d) {
  const incident = new Int32Array(16);
  for (let i = 0; i < 32; i++) incident[bitIndex(edges[i][d])] |= 1 << i;
  const edgesAt = new Int32Array(full + 1);
  for (let m = 1; m <= full; m++) edgesAt[m] = edgesAt[m & (m - 1)] | incident[bitIndex(m)];

  // Look up projected vertex masks one byte of edge indices at a time.
  const project = new Uint16Array(1024);
  for (let block = 0; block < 4; block++) for (let m = 1; m < 256; m++) {
    const start = 256 * block;
    project[start + m] = project[start + (m & (m - 1))] | edges[8*block + bitIndex(m)][d];
  }
  return {edgesAt, project};
}

function project(lookup, edges) {
  return lookup[edges & 255] | lookup[256 + ((edges >>> 8) & 255)] |
    lookup[512 + ((edges >>> 16) & 255)] | lookup[768 + (edges >>> 24)];
}

const prerequisites = directions.map(() => directions.map(() => []));
for (const [key, edges] of groups) {
  assert.equal(edges.length, 32);
  const support = [...key].map(Number);
  const tables = new Map(support.map(i => [i, buildTables(edges, i)]));
  for (const d of support) {
    const [a, b, c] = support.filter(i => i !== d);
    for (let depth = c + 1; depth <= d; depth++) {
      prerequisites[depth][d].push({a, b, c,
        A: tables.get(a).edgesAt, B: tables.get(b).edgesAt, C: tables.get(c).edgesAt,
        lookup: tables.get(d).project});
    }
  }
}

const domainCache = new Map();
function domain(size, banned) {
  if (!banned) return radialStates[size];
  const key = size * (full + 1) + banned;
  if (!domainCache.has(key)) {
    const result = [];
    const available = full ^ banned;
    for (let m = available;; m = (m - 1) & available) {
      if (bitCount[m] === size && radialOccupancy[m] >= 0) result.push(m);
      if (!m) break;
    }
    domainCache.set(key, result);
  }
  return domainCache.get(key);
}

// Only use the simultaneous coordinate scaling x -> b*x for the first mask.
// This invertible plane map fixes every direction and preserves all six sizes.
function firstRepresentative(m) {
  for (const b of [2, 3, 4]) {
    let scaled = 0;
    for (const k of times) for (const s of times) {
      if (m & vertex(k, s)) scaled |= vertex(k, (b*s) % 5);
    }
    if (scaled < m) return false;
  }
  return true;
}

function search(profile) {
  const sizes = [...profile].map(Number);
  const masks = new Int32Array(6);
  const radial = new Int32Array(6);
  let complete = 0;
  function visit(depth) {
    if (depth === 6) {
      complete++;
      const occupied = radial.slice();
      for (const edge of allMixed) {
        if (!directions.every(i => !edge[i] || (edge[i] & masks[i]))) continue;
        for (const i of directions) {
          if (occupied[i] & edge[i]) return;
          occupied[i] |= edge[i];
        }
      }
      throw new Error('Admissible plane found: ' + JSON.stringify(Array.from(masks)));
    }
    let currentBan = 0;
    let currentForced = 0;
    for (let d = depth; d < 6; d++) {
      let banned = 0;
      let forced = 0;
      for (const {a, b, c, A, B, C, lookup} of prerequisites[depth][d]) {
        const candidates = A[masks[a]] & B[masks[b]] & C[masks[c]];
        const occupied = A[radial[a]] | B[radial[b]] | C[radial[c]];
        // A forced mixed edge cannot meet an already occupied radial vertex.
        banned |= project(lookup, candidates & occupied);
        forced |= project(lookup, candidates);
      }
      if (capacity[full ^ banned] < sizes[d]) return;
      if (d === depth) {
        currentBan = banned;
        currentForced = forced;
      }
    }
    for (const m of domain(sizes[depth], currentBan)) {
      if (depth === 0 && !firstRepresentative(m)) continue;
      // A new radial edge cannot occupy the last vertex of a forced mixed edge.
      if (radialOccupancy[m] & currentForced) continue;
      masks[depth] = m;
      radial[depth] = radialOccupancy[m];
      visit(depth + 1);
    }
  }
  visit(0);
  return complete;
}

for (const p of profiles) {
  const complete = search(p);
  console.log(p + ': ' + complete + ' complete assignments, all rejected');
}
console.log('All size-50 profiles excluded. The anchored plane has at most 49 extras.');
