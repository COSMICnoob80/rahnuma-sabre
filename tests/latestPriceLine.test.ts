import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  BUY_PRICE_LABEL,
  USE_LATEST_LABEL,
  LATEST_UNAVAILABLE,
  formatLatestTimestamp,
  buildLatestPriceLine,
} from '../src/utils/latestPriceLine.ts';

test('add-holding copy keeps the buy price separate from the latest quote', () => {
  assert.equal(BUY_PRICE_LABEL, 'Buy price — your cost basis');
  assert.equal(USE_LATEST_LABEL, 'Use latest as buy price');
  assert.match(LATEST_UNAVAILABLE, /Refresh Prices on the portfolio screen will retry/);
});

test('latest timestamp is shown in PKT with its date, not a local timezone guess', () => {
  assert.equal(formatLatestTimestamp('2026-12-12T11:30:00Z'), '2026-12-12 16:30 PKT');
  assert.equal(formatLatestTimestamp('bad-date'), 'time unknown');
});

test('latest price line carries price, source and dated time', () => {
  assert.equal(
    buildLatestPriceLine(298.1, 'Yahoo Finance (.KAR)', '2026-12-12T11:30:00Z'),
    'Latest: Rs. 298.10 · Yahoo Finance (.KAR) · 2026-12-12 16:30 PKT'
  );
});
