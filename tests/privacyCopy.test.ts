import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  ADVISORY_DISCLOSURE,
  OUTLOOK_DISCLOSURE,
  README_PRIVACY_SENTENCE,
} from '../src/data/privacyCopy.ts';

const NO_ADVICE_OR_RANKING = /\b(buy|sell|recommend|rank|top pick|best pick|predict)\b/i;

test('privacy copy: all three constants are non-empty and state the required scope', () => {
  const constants = [ADVISORY_DISCLOSURE, OUTLOOK_DISCLOSURE, README_PRIVACY_SENTENCE];
  for (const copy of constants) {
    assert.ok(copy.length > 0);
    assert.doesNotMatch(copy, NO_ADVICE_OR_RANKING);
  }

  assert.match(ADVISORY_DISCLOSURE, /ledger stays on your phone/i);
  assert.match(ADVISORY_DISCLOSURE, /holdings/i);
  assert.match(ADVISORY_DISCLOSURE, /budget/i);
  assert.match(ADVISORY_DISCLOSURE, /AI provider/i);

  assert.match(OUTLOOK_DISCLOSURE, /public market/i);
  assert.match(OUTLOOK_DISCLOSURE, /No holdings or budget/i);

  assert.match(README_PRIVACY_SENTENCE, /ledger stays on your phone/i);
  assert.match(README_PRIVACY_SENTENCE, /holdings/i);
  assert.match(README_PRIVACY_SENTENCE, /budget/i);
  assert.match(README_PRIVACY_SENTENCE, /AI provider/i);
  assert.match(README_PRIVACY_SENTENCE, /public market/i);
});

test('privacy copy: README carries the exact sentence and qualifies the offline claim', () => {
  const readme = readFileSync('README.md', 'utf8');
  assert.ok(readme.includes(README_PRIVACY_SENTENCE));
  assert.match(readme, /Your ledger lives in on-device SQLite\. No account, no sync, no server\. AI features send data only when you use them/);
});

test('privacy copy: Advisory and Outlook screens render their disclosures', () => {
  const advisory = readFileSync('src/screens/AdvisoryScreen.tsx', 'utf8');
  const outlook = readFileSync('src/screens/OutlookScreen.tsx', 'utf8');

  assert.match(advisory, /ADVISORY_DISCLOSURE/);
  assert.match(advisory, /<Text style=\{styles\.controlsHint\}>\{ADVISORY_DISCLOSURE\}<\/Text>/);

  assert.match(outlook, /OUTLOOK_DISCLOSURE/);
  assert.match(outlook, /<Text style=\{styles\.councilProvider\}>\{OUTLOOK_DISCLOSURE\}<\/Text>/);
});
