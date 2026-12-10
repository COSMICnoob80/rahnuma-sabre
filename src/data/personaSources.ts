/**
 * Structured after hft.md's CC0 warren-buffett master prompt and buffett-lens MIT skill (hft.md/warren-buffett), independently rewritten; ideas referenced by letter year only, no quoted text.
 *
 * Source anchors per council voice. An anchor is a principle plus the dated
 * public source where the investor explained it, so a note can say which letter
 * it is drawing on instead of quoting one. A voice with no primary source (a
 * composite persona like Pakistani Street, or Michael Burry, who published no
 * letter series) ships an empty array on purpose: the card then says
 * "no primary-source anchors" rather than inventing an attribution.
 */

import type { PersonaId } from '../services/personaService';

export interface PersonaSourceAnchor {
  /** Stable id used in prompts and tests. */
  principle: string;
  /** Human-readable principle name. */
  label: string;
  /** Words that mark a note as drawing on this principle. */
  keywords: string[];
  /** Year of the source, or null when the source is not dated to one year. */
  year: number | null;
  /** The source itself, stated plainly. */
  source: string;
  /** In-line citation text, e.g. "2007 letter". */
  citation: string;
}

export const NO_PRIMARY_SOURCES_LABEL = 'no primary-source anchors';

const BUFFETT_ANCHORS: PersonaSourceAnchor[] = [
  {
    principle: 'moat',
    label: 'durable competitive advantage (moat)',
    keywords: ['moat', 'durable competitive advantage', 'competitive advantage'],
    year: 2007,
    source: 'Berkshire Hathaway shareholder letter, 2007',
    citation: '2007 letter',
  },
  {
    principle: 'circle-of-competence',
    label: 'circle of competence',
    keywords: ['circle of competence', 'inside my circle', 'understand the business'],
    year: 1996,
    source: 'Berkshire Hathaway shareholder letter, 1996',
    citation: '1996 letter',
  },
  {
    principle: 'margin-of-safety',
    label: 'margin of safety',
    keywords: ['margin of safety'],
    year: 1996,
    source: "Berkshire Hathaway Owner's Manual",
    citation: "Owner's Manual (1996)",
  },
  {
    principle: 'mr-market',
    label: 'Mr. Market, a manic-depressive counterparty',
    keywords: ['mr. market', 'mr market', 'mister market'],
    year: 1987,
    source: 'Berkshire Hathaway shareholder letter, 1987',
    citation: '1987 letter',
  },
  {
    principle: 'cigar-butts',
    label: 'cigar butts versus great businesses',
    keywords: ['cigar butt', 'cigar-butt'],
    year: 1989,
    source: 'Berkshire Hathaway shareholder letter, 1989',
    citation: '1989 letter',
  },
  {
    principle: 'inflation',
    label: 'inflation as a tax on the equity investor',
    keywords: ['inflation swindle', 'inflation swindles', 'how inflation swindles'],
    year: 1977,
    source: 'Fortune essay, May 1977',
    citation: '1977 Fortune essay',
  },
  {
    principle: 'owner-earnings',
    label: 'owner earnings',
    keywords: ['owner earnings', 'owner earnings appendix'],
    year: 1986,
    source: 'Berkshire Hathaway shareholder letter, 1986, appendix',
    citation: '1986 letter appendix',
  },
  {
    principle: 'reputation',
    label: 'reputation before money',
    keywords: ['reputation'],
    year: 1991,
    source: 'Salomon Inc. congressional testimony, 1991',
    citation: '1991 Salomon testimony',
  },
];

const MUNGER_ANCHORS: PersonaSourceAnchor[] = [
  {
    principle: 'wesco-letters',
    label: 'the long record in the Wesco letters',
    keywords: ['wesco', 'wesco letters', 'letters to Wesco shareholders'],
    year: 1983,
    source: 'Wesco Financial annual letters, 1983 to 2011',
    citation: 'Wesco letters (1983–2011)',
  },
  {
    principle: 'invert',
    label: 'invert, always invert',
    keywords: ['invert', 'inversion', 'invert, always invert'],
    year: 2005,
    source: "Munger's own talks collected in Poor Charlie's Almanack",
    citation: "Poor Charlie's Almanack (2005)",
  },
];

export const PERSONA_SOURCES: Record<PersonaId, PersonaSourceAnchor[]> = {
  oracle: BUFFETT_ANCHORS,
  munger: MUNGER_ANCHORS,
  rahnuma_default: [],
  fundamentalist: [],
  quant: [],
  pakistani_street: [],
  fire_architect: [],
  risk_manager: [],
  habib: [],
};

export function anchorsFor(personaId: PersonaId): PersonaSourceAnchor[] {
  return PERSONA_SOURCES[personaId] ?? [];
}

export function hasPrimarySources(personaId: PersonaId): boolean {
  return anchorsFor(personaId).length > 0;
}

export function citationLabelsFor(personaId: PersonaId): string[] {
  return anchorsFor(personaId).map((anchor) => anchor.citation);
}

export function anchorYearsFor(personaId: PersonaId): number[] {
  return anchorsFor(personaId)
    .map((anchor) => anchor.year)
    .filter((year): year is number => typeof year === 'number');
}

/** Every distinct dated anchor year across the council, ascending. */
export function allAnchorYears(): number[] {
  const years = new Set<number>();
  for (const anchors of Object.values(PERSONA_SOURCES)) {
    for (const anchor of anchors) {
      if (anchor.year !== null) years.add(anchor.year);
    }
  }
  return [...years].sort((a, b) => a - b);
}

/** Anchors whose principle is named in the text — the ones a citation belongs to. */
export function anchorsCitedIn(personaId: PersonaId, text: string): PersonaSourceAnchor[] {
  const lower = text.toLowerCase();
  return anchorsFor(personaId).filter((anchor) =>
    anchor.keywords.some((keyword) => lower.includes(keyword))
  );
}

function escapePattern(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

// The renderer repairs a missing citation rather than rendering a claim whose
// source cannot be named: the anchor's own citation text goes in parentheses
// directly after the first mention of its principle.
export function withInlineCitations(
  personaId: PersonaId,
  text: string
): { text: string; citations: string[] } {
  let out = text;
  const citations: string[] = [];

  for (const anchor of anchorsCitedIn(personaId, out)) {
    if (!out.includes(anchor.citation)) {
      for (const keyword of anchor.keywords) {
        const match = new RegExp(escapePattern(keyword), 'i').exec(out);
        if (!match) continue;
        const end = match.index + match[0].length;
        out = `${out.slice(0, end)} (${anchor.citation})${out.slice(end)}`;
        break;
      }
    }
    citations.push(anchor.citation);
  }

  return { text: out, citations };
}

/** Chip labels for one rendered note, plus the label a source-less voice shows. */
export function citationChipsFor(
  personaId: PersonaId,
  text: string
): { citations: string[]; sourceLabel: string | null } {
  if (!hasPrimarySources(personaId)) {
    return { citations: [], sourceLabel: NO_PRIMARY_SOURCES_LABEL };
  }
  const { citations } = withInlineCitations(personaId, text);
  return { citations, sourceLabel: null };
}
