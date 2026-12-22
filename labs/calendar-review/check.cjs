'use strict';
const schedule = require('./schedule.js');
const reference = require('./reference.js');
const { isDeepStrictEqual } = require('node:util');
const mode = process.argv[2] || 'finish';
if (!['finish', 'design', 'all'].includes(mode)) {
  console.error('Use node check.cjs finish, design or all');
  process.exit(2);
}
let count = 0;
let failed = 0;
function check(label, result, expected) {
  count++;
  if (!isDeepStrictEqual(result, expected)) {
    failed++;
    console.log('FAIL ' + label + '   got [' + result + ']   expected [' + expected + ']');
  }
}

if (mode === 'design') {
  check('Design +1 off', schedule(1, true).Design, [4, 6]);
} else {
  // The expected handovers were counted separately for each scenario.
  const finish = { 0: [7, 8], 1: [8, 9], 3: [10, 11] };
  for (const delay of [0, 1, 3]) {
    for (const off of [false, true]) {
      const result = schedule(delay, off);
      const tag = '+' + delay + (off ? ' off' : ' open');
      if (mode === 'finish') {
        check('Handover ' + tag, result.Handover, [finish[delay][Number(off)]]);
      } else {
        const expected = reference(delay, off);
        for (const key of Object.keys(expected)) {
          check(key + ' ' + tag, result[key], expected[key]);
        }
      }
    }
  }
}
console.log(count - failed + '/' + count + ' passed   ' + failed + ' failed');
process.exitCode = failed ? 1 : 0;
