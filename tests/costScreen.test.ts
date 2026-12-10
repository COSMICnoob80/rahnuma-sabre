import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { COST_FOOTER, FEE_ROWS } from '../src/data/feeGrid.ts';

const SCREEN_SOURCE = readFileSync('src/screens/CostScreen.tsx', 'utf8');
const NAV_SOURCE = readFileSync('src/navigation/AppNavigator.tsx', 'utf8');
const GRID_COPY = JSON.stringify(FEE_ROWS);

function row(id: string) {
  return FEE_ROWS.find((entry) => entry.id === id);
}

test('fee grid: the grid ships five rows and the Rahnuma row is PKR 0', () => {
  assert.equal(FEE_ROWS.length, 5);
  assert.deepEqual(FEE_ROWS.map((entry) => entry.id), [
    'rahnuma',
    'pro-seat',
    'india-tier',
    'brokerage',
    'chase-nafa',
  ]);

  const rahnuma = row('rahnuma');
  assert.ok(rahnuma);
  assert.equal(rahnuma.price, 'PKR 0');
  assert.match(rahnuma.note, /no account, no contract, no call/);
  assert.equal(rahnuma.reported, undefined);
});

test('fee grid: the screen renders FEE_ROWS and every price/note comes from the data module', () => {
  assert.match(SCREEN_SOURCE, /FEE_ROWS\.map/);
  assert.match(SCREEN_SOURCE, /\{row\.price\}/);
  assert.match(SCREEN_SOURCE, /\{row\.note\}/);
  assert.match(SCREEN_SOURCE, /COST_FOOTER/);
});

test('fee grid: every pro row is labelled reported, sourced and dated', () => {
  const reported = FEE_ROWS.filter((entry) => entry.reported);
  assert.deepEqual(reported.map((entry) => entry.id), ['pro-seat', 'india-tier']);

  for (const entry of reported) {
    assert.match(entry.price, /^reported /i, `${entry.id} is not labelled reported`);
    assert.ok(entry.source && entry.source.trim().length > 0, `${entry.id} has no source`);
  }

  const seat = row('pro-seat');
  assert.ok(seat);
  assert.match(seat.price, /\$31,980/);
  assert.match(seat.converted ?? '', /PKR 8,843,358/);
  assert.match(seat.source ?? '', /276\.527777/);
  assert.match(seat.source ?? '', /2026-11-04/);

  const india = row('india-tier');
  assert.ok(india);
  assert.match(india.price, /₹151,000/);
  assert.match(india.converted ?? '', /2\.5%/);
  assert.match(india.source ?? '', /Bloomberg/);
  assert.match(india.source ?? '', /Oct 2026/);
  assert.match(`${india.note} ${india.source}`, /not verified live/i);
});

test('fee grid: the brokerage row carries the PSX-prescribed band with its source and date', () => {
  const brokerage = row('brokerage');
  assert.ok(brokerage);
  assert.equal(brokerage.reported, undefined);
  assert.match(brokerage.price, /0\.15%/);
  assert.match(brokerage.price, /2\.5%/);
  assert.match(brokerage.source ?? '', /PSX/);
  assert.match(brokerage.source ?? '', /2026-09-23/);
  assert.match(brokerage.source ?? '', /2026-12-10/);
  assert.match(brokerage.note, /floor/i);
});

test('fee grid: a market figure carries digits only when the row names a source and a year', () => {
  // The Rahnuma row is the app's own price, so it is exempt from the market
  // rule and may state PKR 0 without a dated source.
  for (const entry of FEE_ROWS) {
    if (entry.id === 'rahnuma') continue;
    if (!/\d/.test(entry.price)) continue;
    assert.ok(
      entry.source && entry.source.trim().length > 0,
      `${entry.id} shows a number in its price but names no source`
    );
    assert.match(
      entry.source ?? '',
      /\b(19|20)\d{2}\b/,
      `${entry.id} shows a number but its source carries no four-digit year`
    );
  }
});

test('fee grid: the Chase Securities via Nafa row ships the 0.15% floor with source and date', () => {
  const chase = row('chase-nafa');
  assert.ok(chase);
  assert.equal(chase.reported, undefined);
  assert.match(chase.price, /0\.15%/);
  assert.match(chase.note, /Rs 1,000/);
  assert.match(chase.note, /no account fee/i);
  assert.match(chase.note, /Raast/);
  assert.match(chase.source ?? '', /Nafa/);
  assert.match(chase.source ?? '', /2026-12-10/);
});

test('fee grid: no provider recommendation and no ranking language anywhere in the grid', () => {
  assert.equal(/recommend/i.test(SCREEN_SOURCE), false, 'CostScreen contains "recommend"');
  assert.equal(/recommend/i.test(GRID_COPY), false, 'fee grid copy contains "recommend"');
  assert.equal(
    /\brank(ed|ing)?\b|\bbest\b|\bscore\b|\btop pick\b/i.test(`${SCREEN_SOURCE} ${GRID_COPY}`),
    false,
    'fee grid copy ranks or scores a provider'
  );
});

test('fee grid: the footer is the never-advice law line', () => {
  assert.match(COST_FOOTER, /Information only/);
  assert.match(COST_FOOTER, /Not investment advice/);
  assert.match(COST_FOOTER, /never tell you to buy or sell/);
});

test('fee grid: the Costs screen sits behind the More entry on a five-tab bar', () => {
  const tabScreens = NAV_SOURCE.match(/<Tab\.Screen/g) ?? [];
  assert.equal(tabScreens.length, 5, 'the bottom bar must keep exactly five tabs');
  for (const name of ['Dashboard', 'Portfolio', 'CommandCenter', 'Budget', 'Settings']) {
    assert.match(NAV_SOURCE, new RegExp(`<Tab\\.Screen\\s+name="${name}"`), `${name} is not a bottom tab`);
  }
  assert.match(NAV_SOURCE, /<Stack\.Screen name="More" component=\{MoreScreen\}/);
  assert.match(NAV_SOURCE, /<Stack\.Screen name="Costs" component=\{CostScreen\}/);
  assert.match(NAV_SOURCE, /^\s*Costs: \($/m, 'Costs tab icon is not registered');
});

test('fee grid: versionCode is synced across both config sources', () => {
  // Sync, not a literal: app.json and build.gradle must never drift, but a
  // legitimate version bump (this lane ships 14) must not break this test.
  const appCode = /"versionCode":\s*(\d+)/.exec(readFileSync('app.json', 'utf8'))?.[1];
  const gradleCode = /versionCode\s+(\d+)/.exec(readFileSync('android/app/build.gradle', 'utf8'))?.[1];
  assert.ok(appCode, 'app.json carries no versionCode');
  assert.ok(gradleCode, 'build.gradle carries no versionCode');
  assert.equal(appCode, gradleCode, 'versionCode drifted between app.json and build.gradle');
  assert.ok(Number(appCode) >= 13, `versionCode went backwards: ${appCode}`);
});
