// Run with "node check.mjs" from this directory.
import { needsFinance } from './review.mjs';

const minimum = 525;
const cases = [
  [524, false],
  [525, true],
  [526, true],
];

let failures = 0;
for (const [amount, expected] of cases) {
  const actual = needsFinance(amount, minimum);
  const ok = actual === expected;
  if (!ok) failures++;
  const status = ok ? 'PASS' : 'FAIL';
  const label = x => x ? 'review' : 'skip';
  console.log(
    status, amount, 'expected', label(expected),
    'got', label(actual),
  );
}
console.log(cases.length - failures, 'of', cases.length, 'passed');
if (failures) process.exitCode = 1;

