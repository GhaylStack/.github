import assert from 'node:assert/strict';
import { noteVisible } from './preview.mjs';

// Capture expectations independently of the implementation.
const cases = [
  ['Good',       false, false],
  ['Damaged',    false, true ],
  ['Unassigned', false, false],
  ['Good',       true,  false],
  ['Damaged',    true,  false],
  ['Unassigned', true,  false],
];

let visible = 0;
for (const [choice, reader, expected] of cases) {
  const got = noteVisible(choice, reader);
  const view = reader ? 'Reader' : 'Form';
  assert.equal(got, expected, view + ' / ' + choice);
  console.log(view.padEnd(7), choice.padEnd(11), got ? 'visible' : 'hidden');
  if (got) visible++;
}
assert.equal(visible, 1);
console.log('6 passed, 1 visible note');

