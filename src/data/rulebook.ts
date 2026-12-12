export interface RulebookEntry {
  id: string;
  label: string;
  value: string;
  sourceLabel: string;
  sourceUrl: string;
  sourceDate: string;
  checkedDate: string;
  note: string;
}

export const RULEBOOK_HEADER = 'RULEBOOK';
export const RULEBOOK_SUBHEAD = 'Every rule, its source and the date it was checked.';
export const RULEBOOK_FOOTER = 'Information only · Not investment advice';
export const CHECK_FOR_UPDATES_LABEL = 'Check for updates';
export const WHAT_CHANGED_HEADER = 'What changed';

export const RULEBOOK_ENTRIES: RulebookEntry[] = [
  {
    id: 'psx-brokerage-commission',
    label: 'PSX brokerage commission',
    value: '0.15% or 3 paisa per share (whichever is higher), up to 2.5% per side',
    sourceLabel: 'PSX Regulations, Annexure-III, updated 2026-09-23',
    sourceUrl: 'https://www.psx.com.pk/psx/themes/psx/uploads/PSX-Regulations-September-23-2026.pdf',
    sourceDate: '2026-09-23',
    checkedDate: '2026-12-10',
    note: 'The exchange publishes the band as written; this row names no broker.',
  },
  {
    id: 'chase-nafa-fees',
    label: 'Chase Securities via Nafa',
    value: '0.15% per side; Rs 1,000 minimum; no account fee; Raast funding',
    sourceLabel: 'Nafa App Store listing, checked 2026-12-10',
    sourceUrl: 'https://apps.apple.com/pk/app/nafa-by-tickeranalysts/id6783932932',
    sourceDate: '2026-12-10',
    checkedDate: '2026-12-10',
    note: 'A public app listing, not an endorsement; confirm current terms with the provider.',
  },
  {
    id: 'cgt-psx-post-2024',
    label: 'CGT on PSX securities acquired on/after 2024-07-01',
    value: 'flat 15%, any holding period',
    sourceLabel: 'NCCPL notice, 2025-08-05',
    sourceUrl: 'https://www.nccpl.com.pk/',
    sourceDate: '2025-08-05',
    checkedDate: '2026-12-10',
    note: 'Earlier acquisition windows have different treatment; see docs/TAX-RULES.md before applying this row.',
  },
  {
    id: 'mufap-daily-nav',
    label: 'MUFAP daily NAV report',
    value: 'source only: daily NAV for 500+ funds',
    sourceLabel: 'MUFAP NAV report',
    sourceUrl: 'https://www.mufap.com.pk/nav-report.php?tab=01',
    sourceDate: '2026-12-12',
    checkedDate: '2026-12-12',
    note: 'Source-only entry: the report publishes NAVs daily; this row restates no figure from it.',
  },
  {
    id: 'psx-online-brokers',
    label: 'PSX online broker list',
    value: 'source only: PSX online brokerage registry',
    sourceLabel: 'PSX online-only broker list',
    sourceUrl: 'https://www.psx.com.pk/psx/online-only-broker',
    sourceDate: '2026-12-12',
    checkedDate: '2026-12-12',
    note: 'The registry page prints no separate publication date; 2026-12-12 is the date this build checked it.',
  },
];
