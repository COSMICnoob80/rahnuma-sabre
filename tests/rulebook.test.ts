import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  RULEBOOK_ENTRIES,
  RULEBOOK_HEADER,
  RULEBOOK_SUBHEAD,
  RULEBOOK_FOOTER,
} from '../src/data/rulebook.ts';

const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const NO_ADVICE = /\b(recommend\w*|rank\w*|best|score|top pick|buy|sell|should|advise|advice)\b/i;

test('rulebook: sourced entries with the required fields', () => {
  assert.equal(RULEBOOK_ENTRIES.length, 27);
  assert.equal(new Set(RULEBOOK_ENTRIES.map((entry) => entry.id)).size, RULEBOOK_ENTRIES.length);

  for (const entry of RULEBOOK_ENTRIES) {
    for (const field of ['label', 'value', 'sourceLabel', 'sourceUrl', 'sourceDate', 'checkedDate', 'note'] as const) {
      assert.ok(entry[field].trim().length > 0, `${entry.id} has an empty ${field}`);
    }
    const url = new URL(entry.sourceUrl);
    assert.equal(url.protocol, 'https:', `${entry.id} does not link over https`);
    assert.match(entry.sourceDate, ISO_DATE, `${entry.id} has no source date`);
    assert.match(entry.checkedDate, ISO_DATE, `${entry.id} has no checked date`);
  }
});

test('rulebook: any number on a row has a named source and a dated source', () => {
  for (const entry of RULEBOOK_ENTRIES) {
    if (!/\d/.test(entry.value)) continue;
    assert.ok(entry.sourceLabel.trim().length > 0, `${entry.id} prints a number without a source`);
    assert.match(entry.sourceDate, ISO_DATE, `${entry.id} prints a number with no source date`);
    assert.match(entry.checkedDate, ISO_DATE, `${entry.id} prints a number with no checked date`);
    assert.equal(new URL(entry.sourceUrl).protocol, 'https:');
  }
});

test('rulebook: the shipped facts match the verified source lines', () => {
  const byId = new Map(RULEBOOK_ENTRIES.map((entry) => [entry.id, entry]));
  const commission = byId.get('psx-brokerage-commission');
  assert.equal(commission?.value, '0.15% or 3 paisa per share (whichever is higher), up to 2.5% per side');
  assert.equal(commission?.sourceLabel, 'PSX Regulations, Annexure-III, updated 2026-09-23');
  assert.equal(commission?.sourceDate, '2026-09-23');
  assert.equal(commission?.checkedDate, '2026-12-10');
  assert.equal(
    commission?.sourceUrl,
    'https://www.psx.com.pk/psx/themes/psx/uploads/PSX-Regulations-September-23-2026.pdf'
  );

  const chase = byId.get('chase-nafa-fees');
  assert.equal(chase?.value, '0.15% per side; Rs 1,000 minimum; no account fee; Raast funding');
  assert.equal(
    chase?.sourceLabel,
    'Nafa App Store listing, checked 2026-12-10; TBT x Nafa (Saad Pasta) podcast, Dec 2026'
  );
  assert.match(chase?.sourceLabel ?? '', /podcast/i, 'Nafa entry cites the podcast interview');
  assert.equal(
    chase?.sourceUrl,
    'https://apps.apple.com/pk/app/nafa-by-tickeranalysts/id6783932932'
  );
  assert.equal(chase?.sourceDate, '2026-12-10');

  const cgt = byId.get('cgt-psx-post-2024');
  assert.equal(cgt?.value, 'flat 15%, any holding period');
  assert.equal(cgt?.sourceLabel, 'NCCPL notice, 2025-08-05; Finance Act 2025');
  assert.equal(cgt?.sourceUrl, 'https://www.nccpl.com.pk/');
  for (const id of ['cgt-psx-pre-2013', 'cgt-psx-2013-2022', 'cgt-psx-2022-2024', 'cgt-pmex', 'cgt-mutual-funds', 'cgt-section-4c-super-tax']) {
    assert.equal(byId.get(id)?.sourceLabel, 'NCCPL notice, 2025-08-05; Finance Act 2025');
  }
  assert.match(byId.get('cgt-psx-2013-2022')?.note ?? '', /low confidence/i);
  assert.match(byId.get('cgt-psx-2022-2024')?.note ?? '', /boundaries not published/i);

  const trec = byId.get('trec-holders-registry');
  assert.equal(trec?.value, '286 TREC holders, 210 active (PSX list dated 2026-12-10)');
  assert.equal(trec?.sourceLabel, 'List of TREC Holders of PSX');
  assert.equal(trec?.sourceUrl, 'https://www.psx.com.pk/psx/themes/psx/uploads/List-of-TREC-Holders-New-10-12-26.pdf');
  assert.equal(trec?.sourceDate, '2026-12-10');
  assert.equal(trec?.checkedDate, '2026-12-25');

  const amc = byId.get('amc-directory-registry');
  assert.equal(amc?.sourceLabel, 'MUFAP member registry');
  assert.equal(amc?.sourceUrl, 'https://www.mufap.com.pk/members.php');
  assert.equal(amc?.checkedDate, '2026-12-25');
  assert.match(amc?.note ?? '', /403/i);

  for (const id of ['cdc-charges', 'nccpl-charges', 'sales-tax-on-commission']) {
    assert.equal(byId.get(id)?.value, 'not verified in this build');
  }

  const nav = byId.get('mufap-daily-nav');
  assert.equal(nav?.value, 'source only: daily NAV for 500+ funds');
  assert.equal(nav?.sourceUrl, 'https://www.mufap.com.pk/nav-report.php?tab=01');
  assert.equal(nav?.checkedDate, '2026-12-12');

  const brokers = byId.get('psx-online-brokers');
  assert.equal(brokers?.value, 'source only: PSX online brokerage registry');
  assert.equal(brokers?.sourceUrl, 'https://www.psx.com.pk/psx/online-only-broker');
  assert.equal(brokers?.checkedDate, '2026-12-12');
});

test('rulebook: no ranking or recommendation language in any row', () => {
  const copy = JSON.stringify(RULEBOOK_ENTRIES);
  assert.equal(NO_ADVICE.test(copy), false, 'a rulebook row ranks or advises');
});

test('rulebook: broker rows are a sourced price table, at least 10 entries', () => {
  const brokerIds = new Set(['psx-brokerage-commission', 'chase-nafa-fees']);
  const brokerRows = RULEBOOK_ENTRIES.filter(
    (entry) => entry.id.startsWith('broker-') || brokerIds.has(entry.id)
  );
  assert.ok(brokerRows.length >= 10, `only ${brokerRows.length} broker rows`);
  for (const entry of brokerRows) {
    assert.ok(entry.sourceLabel.trim().length > 0, `${entry.id} has no source label`);
    assert.equal(new URL(entry.sourceUrl).protocol, 'https:');
    assert.match(entry.sourceDate, ISO_DATE);
    assert.match(entry.checkedDate, ISO_DATE);
    assert.equal(NO_ADVICE.test(JSON.stringify(entry)), false, `${entry.id} carries recommendation language`);
  }
  for (const id of ['broker-akd', 'broker-ktrade', 'broker-foundation', 'broker-scs', 'broker-pakpaisa']) {
    assert.ok(brokerRows.some((entry) => entry.id === id), `missing ${id} row`);
  }
});

test('rulebook: the screen copy is a dated rulebook with the never-advice footer', () => {
  assert.equal(RULEBOOK_HEADER, 'RULEBOOK');
  assert.equal(RULEBOOK_SUBHEAD, 'Every rule, its source and the date it was checked.');
  assert.equal(RULEBOOK_FOOTER, 'Information only · Not investment advice');
});
