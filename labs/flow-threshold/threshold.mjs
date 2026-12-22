// Ghayl Flow • https://github.com/GhaylStack/ghayl-flow/blob/1900e7cd43e5c3e924bd3157cdb19c07e2af5b53/site/example.js#L23-L26
// This is the public example's routing rule, isolated from the browser UI.
// Run with Node.js. No account, network access or packages required.
import assert from 'node:assert/strict';

const threshold = 500; // site/example.js, line 23
const cases = [
  { amount: 450, expected: false },
  { amount: 500, expected: true  },
  { amount: 750, expected: true  }
];

function demoRule(i, threshold) {
    const finance = [450,500,750][i] >= threshold;
    return finance;
}

// A hypothetical edit for this lesson. The upstream demo already uses >=.
function strictExperiment(i, threshold) {
    const finance = [450,500,750][i] > threshold;
    return finance;
}

function run(label, rule) {
  console.log(label);
  const failures = [];
  for (const [i, {amount, expected}] of cases.entries()) {
    const actual = rule(i, threshold);
    const passed = actual === expected;
    const route = actual ? 'REVIEW' : 'SKIP';
    if (!passed) failures.push(amount);
    console.log(`  ${amount}  ${route.padEnd(6)}  ${passed ? 'PASS' : 'FAIL'}`);
  }
  console.log(`  ${cases.length - failures.length}/${cases.length} passed\n`);
  return failures;
}

assert.deepEqual(run('DEMO  >= 500', demoRule), []);
assert.deepEqual(run('EXPERIMENT  > 500', strictExperiment), [500]);
assert.deepEqual(run('RESTORED  >= 500', demoRule), []);
