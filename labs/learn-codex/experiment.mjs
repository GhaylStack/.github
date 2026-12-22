// Run with "node experiment.mjs". Uses an isolated temporary folder.
// The original files and the Ghayl Flow app are never modified.
import { readFile, writeFile, mkdtemp, unlink, rmdir } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { strict as assert } from 'node:assert';

const rule = await readFile(new URL('./review.mjs', import.meta.url), 'utf8');
const checks = await readFile(new URL('./check.mjs', import.meta.url), 'utf8');
assert.equal(rule.split('amount >= minimum').length, 2, 'Inspect the rule first.');
const variant = rule.replace('amount >= minimum', 'amount > minimum');
const work = await mkdtemp(join(tmpdir(), 'ghayl-lesson-'));
const modulePath = join(work, 'review.mjs');
const testPath = join(work, 'check.mjs');
const run = async (heading, source, expectedFailures) => {
  await writeFile(modulePath, source);
  const result = spawnSync(process.execPath, ['check.mjs'], {
    cwd: work, encoding: 'utf8', timeout: 10000,
  });
  if (result.error) throw result.error;
  console.log(heading);
  process.stdout.write(result.stdout);
  assert.equal(result.status, expectedFailures.length ? 1 : 0, result.stderr);
  const rows = result.stdout.trim().split(/\r?\n/);
  assert.equal(rows.length, 4);
  assert.deepEqual(rows.slice(0, 3).map(s => Number(s.split(' ')[1])), [524, 525, 526]);
  const failures = rows.filter(s => s.startsWith('FAIL '));
  assert.deepEqual(failures, expectedFailures);
  assert.equal(rows[3], (3 - expectedFailures.length) + ' of 3 passed');
  assert.equal(await readFile(testPath, 'utf8'), checks);
};
try {
  await writeFile(testPath, checks);
  await run('1. Original', rule, []);
  await run('2. Strict copy', variant, ['FAIL 525 expected review got skip']);
  await run('3. Restored', rule, []);
} finally {
  for (const p of [testPath, modulePath]) {
    try { await unlink(p); } catch (error) { if (error.code !== 'ENOENT') throw error; }
  }
  await rmdir(work);
}

