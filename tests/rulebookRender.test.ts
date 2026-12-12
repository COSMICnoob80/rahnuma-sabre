import { renderScreen, renderedText, resetModules } from './aux/renderHarness.mjs';
import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  RULEBOOK_ENTRIES,
  RULEBOOK_HEADER,
  RULEBOOK_SUBHEAD,
  RULEBOOK_FOOTER,
} from '../src/data/rulebook.ts';

test('Rulebook screen renders its header, every sourced row and the disclaimer', () => {
  resetModules();
  const renderer = renderScreen('src/screens/RulebookScreen.tsx');
  const strings = renderedText(renderer);

  assert.ok(strings.includes(RULEBOOK_HEADER));
  assert.ok(strings.includes(RULEBOOK_SUBHEAD));
  assert.ok(strings.includes('Check for updates'));
  for (const entry of RULEBOOK_ENTRIES) {
    assert.ok(strings.includes(entry.label), `${entry.id} label is visible`);
    assert.ok(strings.includes(entry.value), `${entry.id} value is visible`);
    assert.ok(strings.includes(entry.sourceLabel), `${entry.id} source is visible`);
    assert.ok(
      strings.some((text) => text.includes(`Source date: ${entry.sourceDate} · Checked: ${entry.checkedDate}`)),
      `${entry.id} dates are visible`
    );
    assert.ok(strings.includes(entry.sourceUrl), `${entry.id} link is visible as text`);
  }
  assert.ok(strings.includes(RULEBOOK_FOOTER));
  assert.ok(!strings.some((text) => text.includes('What changed')), 'no check has run yet');
});
