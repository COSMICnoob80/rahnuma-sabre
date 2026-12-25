// Briefing render tests: the screen must never be blank.
// Mounts the real BriefingScreen on an empty device ledger.

import { renderScreen, renderedText, loadDb, resetModules, flush } from './aux/renderHarness.mjs';
import { test } from 'node:test';
import assert from 'node:assert/strict';

const BRIEFING = 'src/screens/BriefingScreen.tsx';
const ERROR_LINE = 'Briefing could not load. Pull down to retry. Your portfolio and budget still work.';

test('Briefing, zero income, zero expenses and no holdings: plan, mechanics and streak all render', async () => {
  resetModules();
  loadDb();

  const renderer = renderScreen(BRIEFING);
  await flush(renderer);
  const strings = renderedText(renderer);

  assert.ok(strings.includes('Your plan, restated'), 'the plan card is rendered');
  assert.ok(strings.includes('Rs. 0'), 'spare capacity is Rs. 0, not a blank');
  assert.ok(strings.includes('Short of the plan amount this month.'), 'the plan status is explicit');
  assert.ok(
    strings.includes('What a fixed amount does in a falling market'),
    'the mechanics card is rendered'
  );
  assert.ok(strings.includes('Your streak'), 'the streak card is rendered');
  assert.ok(strings.includes(' monthly builds · no skips'), 'the streak card states monthly builds');
  assert.ok(strings.includes('0'), 'the streak count is zero');
  assert.ok(strings.includes('Refresh'), 'a visible Refresh action is offered');
  assert.ok(!strings.includes('Briefing unavailable.'), 'the screen is not blank');
  assert.ok(!strings.includes(ERROR_LINE), 'no error is shown when the ledger is merely empty');
});

test('Briefing, a failed read: shows the plain error line and keeps the Refresh action', async () => {
  resetModules();
  const db = loadDb();
  const original = db.getTotalIncomeByMonth;
  db.getTotalIncomeByMonth = async () => {
    throw new Error('db read failed');
  };

  try {
    const renderer = renderScreen(BRIEFING);
    await flush(renderer);
    const strings = renderedText(renderer);

    assert.ok(strings.includes(ERROR_LINE), 'the exact fallback message is rendered');
    assert.ok(strings.includes('Refresh'), 'a visible Refresh action is offered for retry');
  } finally {
    db.getTotalIncomeByMonth = original;
  }
});
