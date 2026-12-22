// A hypothetical change for a review exercise. The actual app is untouched.
import assert from 'node:assert/strict';
import { ready } from './closure.mjs';

function proposed(stage, pending) {
  return stage === 2;
}

const examples = [
  [1, false, false],
  [2, false, true],
  [1, true, false],
  [2, true, false],
];

function check(implementation, rows) {
  const failures = [];
  for (const [stage, pending, expected] of rows) {
    const got = implementation(stage, pending);
    const ok = got === expected;
    if (!ok) failures.push([stage, pending]);
    const status = ok ? 'PASS' : 'FAIL';
    const receipt = pending ? 'pending' : 'clear';
    const state = got ? 'ready' : 'blocked';
    console.log(status, 'stage', stage, receipt, state);
  }
  console.log(rows.length - failures.length, 'of', rows.length, 'passed');
  return failures;
}

console.log('Two initial cases');
assert.deepEqual(check(proposed, examples.slice(0, 2)), []);
console.log('Proposal with pending cases');
assert.deepEqual(check(proposed, examples), [[2, true]]);
console.log('Original with pending cases');
assert.deepEqual(check(ready, examples), []);

