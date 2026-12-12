import { test } from 'node:test';
import assert from 'node:assert/strict';
import type { RulebookEntry } from '../src/data/rulebook.ts';
import {
  SOURCE_HASH_KEY,
  SOURCE_WEB_MESSAGE,
  checkSources,
  diffHashes,
  hashText,
} from '../src/services/sourceWatch.ts';

function entry(id: string): RulebookEntry {
  return {
    id,
    label: id,
    value: 'source only: registry',
    sourceLabel: 'Test registry',
    sourceUrl: `https://example.com/${id}`,
    sourceDate: '2026-12-12',
    checkedDate: '2026-12-12',
    note: 'Test row',
  };
}

const ENTRIES = [entry('one'), entry('two')];

function deps(previous: Record<string, string> = {}) {
  const written: Record<string, string>[] = [];
  return {
    platform: 'ios',
    readHashes: async () => ({ ...previous }),
    writeHashes: async (hashes: Record<string, string>) => { written.push({ ...hashes }); },
    written,
  };
}

test('hash: same text is stable, one changed character changes the hash', () => {
  assert.equal(hashText('PSX Regulations'), hashText('PSX Regulations'));
  assert.notEqual(hashText('PSX Regulations'), hashText('PSX RegulationS'));
  assert.equal(hashText(''), hashText(''));
});

test('hash: the 5381 rolling pattern matches the context-note hash family', () => {
  const reference = (text: string): string => {
    let hash = 5381;
    for (let i = 0; i < text.length; i += 1) hash = ((hash << 5) + hash + text.charCodeAt(i)) | 0;
    return (hash >>> 0).toString(36);
  };
  for (const text of ['', 'a', 'PSX 0.15%', 'NCCPL notice, 2025-08-05']) {
    assert.equal(hashText(text), reference(text));
  }
});

test('diff: new, changed, unchanged and missing sources get distinct statuses', () => {
  const previous = { a: 'hash-a', b: 'hash-b', c: 'hash-c' };
  const current = { b: 'hash-b', c: 'hash-c-new', d: 'hash-d' };
  assert.deepEqual(diffHashes(previous, current), [
    { id: 'a', status: 'unreachable' },
    { id: 'b', status: 'unchanged' },
    { id: 'c', status: 'changed' },
    { id: 'd', status: 'new' },
  ]);
});

test('watch: a first check marks rows new and persists the hashes under the settings key', async () => {
  const d = deps();
  const result = await checkSources(ENTRIES, async (url) => `body for ${url}`, d);
  assert.equal(result.webBlocked, false);
  assert.deepEqual(result.rows.map((row) => row.status), ['new', 'new']);
  assert.ok(result.rows.every((row) => typeof row.hash === 'string' && row.hash.length > 0));
  assert.equal(d.written.length, 1);
  assert.equal(Object.keys(d.written[0]).length, 2);
  assert.equal(SOURCE_HASH_KEY, 'rulebook_source_hashes');
});

test('watch: a later check reports changed and unchanged against the stored hashes', async () => {
  const first = deps();
  const initial = await checkSources(ENTRIES, async () => 'same body', first);
  const oldHashes = first.written[0];
  const d = deps(oldHashes);
  const result = await checkSources(ENTRIES, async (url) => (url.endsWith('one') ? 'new body' : 'same body'), d);
  assert.deepEqual(result.rows.map((row) => row.status), ['changed', 'unchanged']);
  assert.equal(result.rows[1].hash, initial.rows[1].hash);
});

test('watch: a failed fetcher is unreachable, never an exception, and keeps old hashes', async () => {
  const d = deps({ one: 'keep-me', two: 'keep-me-too' });
  const result = await checkSources(ENTRIES, async () => { throw new Error('offline'); }, d);
  assert.deepEqual(result.rows.map((row) => row.status), ['unreachable', 'unreachable']);
  assert.ok(result.rows.every((row) => row.hash === null));
  assert.deepEqual(d.written[0], { one: 'keep-me', two: 'keep-me-too' });
});

test('watch: a stalled fetch is bounded by the timeout and reported unreachable', async () => {
  const result = await checkSources(ENTRIES, async () => new Promise<string>(() => {}), {
    platform: 'ios',
    timeoutMs: 5,
    readHashes: async () => ({}),
    writeHashes: async () => undefined,
  });
  assert.deepEqual(result.rows.map((row) => row.status), ['unreachable', 'unreachable']);
});

test('watch: web never fetches and returns the honest browser message', async () => {
  let called = false;
  const result = await checkSources(ENTRIES, async () => { called = true; return 'body'; }, {
    platform: 'web',
    readHashes: async () => ({}),
    writeHashes: async () => { throw new Error('web must not write'); },
  });
  assert.equal(called, false);
  assert.equal(result.webBlocked, true);
  assert.deepEqual(result.rows.map((row) => row.status), ['web_blocked', 'web_blocked']);
  assert.match(SOURCE_WEB_MESSAGE, /Source checks run on the phone/);
});
