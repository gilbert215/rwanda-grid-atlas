// Checks the model and prints the figures quoted on the page. Run: node test.js
const fs = require('fs'), path = require('path'), assert = require('assert');
const { makeModel, SHAPE } = require('./model.js');
const { PROJ } = require('./proj.js');
const D = JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json')));
const M = makeModel(D);
const base = { hyd: 1, kigali: 0.5, line: -1, lines: [], out: new Set() };
const uganda = D.E.findIndex(e => e.b === 'MI');
const add = ids => PROJ.filter(p => ids.includes(p.id)).flatMap(p => p.add);

// Worst shortage over 24 hours. Also checks that power balances at every substation.
function worst(o) {
  let w = 0;
  for (let h = 0; h < 24; h++) {
    const r = M.run({ ...base, ...o, h });
    M.keys.forEach((k, i) => {
      let s = r.inj[i];
      D.E.forEach((e, j) => { if (e.a === k) s -= r.flow[j]; if (e.b === k) s += r.flow[j]; });
      assert(Math.abs(s) < 1e-6, `power does not balance at ${k}, hour ${h}`);
    });
    w = Math.max(w, r.short);
  }
  return w;
}

const inst = D.P.reduce((s, p) => s + p.i, 0);
assert(Math.abs(inst - 466.2) < 0.05, 'installed capacity should match REG total');
assert.strictEqual(D.D.length, 30, 'all 30 districts');
const lf = SHAPE.reduce((a, b) => a + b) / 24;

console.log('Installed capacity, MW:', inst.toFixed(1));
console.log('Typical evening peak from yearly energy, MW:', (1774700 / 365 / 24 / lf).toFixed(1));
const cases = {
  'Typical day': { peak: 262 },
  'Record day': { peak: 296.9 },
  'Typical day, Uganda line cut': { peak: 262, line: uganda },
  'Record day, Uganda line cut': { peak: 296.9, line: uganda },
  '2030, nothing new built': { peak: 428 },
  '2030, new solar only': { peak: 428, extra: add(['solar']) },
  '2030, dated projects': { peak: 428, extra: add(['nyab', 'small', 'solar']) },
  '2030, plus methane and imports': { peak: 428, extra: add(['nyab', 'small', 'solar', 'gas', 'imp']) },
};
console.log('\nWorst shortage in the day, MW');
for (const [n, o] of Object.entries(cases)) console.log(' ', n.padEnd(34), worst(o).toFixed(1));
console.log('\nAll checks passed.');
