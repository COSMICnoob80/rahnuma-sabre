import type { RulebookEntry } from '../data/rulebook';

export const SOURCE_HASH_KEY = 'rulebook_source_hashes';
export const SOURCE_CHECK_TIMEOUT_MS = 10_000;
export const SOURCE_WEB_MESSAGE = 'Source checks run on the phone. This browser blocks cross-origin requests.';

export type SourceStatus = 'new' | 'changed' | 'unchanged' | 'unreachable' | 'web_blocked';

export interface SourceChange {
  id: string;
  status: SourceStatus;
}

export interface SourceCheckRow extends SourceChange {
  hash: string | null;
}

export interface SourceWatchResult {
  rows: SourceCheckRow[];
  webBlocked: boolean;
}

export type SourceFetcher = (url: string, signal: AbortSignal) => Promise<string>;

export interface SourceWatchDeps {
  platform?: string;
  timeoutMs?: number;
  readHashes?: () => Promise<Record<string, string>>;
  writeHashes?: (hashes: Record<string, string>) => Promise<void>;
}

export function hashText(text: string): string {
  let hash = 5381;
  for (let index = 0; index < text.length; index += 1) {
    hash = ((hash << 5) + hash + text.charCodeAt(index)) | 0;
  }
  return (hash >>> 0).toString(36);
}

export function diffHashes(
  previous: Record<string, string>,
  current: Record<string, string>
): SourceChange[] {
  const ids = Array.from(new Set([...Object.keys(previous), ...Object.keys(current)]));
  return ids.map((id) => {
    const next = current[id];
    if (typeof next !== 'string' || next.length === 0) return { id, status: 'unreachable' };
    if (!Object.prototype.hasOwnProperty.call(previous, id)) return { id, status: 'new' };
    return { id, status: previous[id] === next ? 'unchanged' : 'changed' };
  });
}

async function defaultFetcher(url: string, signal: AbortSignal): Promise<string> {
  const response = await fetch(url, { signal });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.text();
}

async function readStoredHashes(): Promise<Record<string, string>> {
  try {
    const { getSetting } = await import('../database/db');
    const raw = await getSetting(SOURCE_HASH_KEY);
    if (!raw) return {};
    const parsed: unknown = JSON.parse(raw);
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) return {};
    const hashes: Record<string, string> = {};
    for (const [id, value] of Object.entries(parsed)) {
      if (typeof value === 'string') hashes[id] = value;
    }
    return hashes;
  } catch {
    return {};
  }
}

async function writeStoredHashes(hashes: Record<string, string>): Promise<void> {
  try {
    const { setSetting } = await import('../database/db');
    await setSetting(SOURCE_HASH_KEY, JSON.stringify(hashes));
  } catch {
    return;
  }
}

export async function checkSources(
  entries: RulebookEntry[],
  fetcher: SourceFetcher = defaultFetcher,
  deps: SourceWatchDeps = {}
): Promise<SourceWatchResult> {
  const platform = deps.platform ?? (await import('react-native')).Platform.OS;
  if (platform === 'web') {
    return {
      rows: entries.map((entry) => ({ id: entry.id, status: 'web_blocked' as const, hash: null })),
      webBlocked: true,
    };
  }

  const previous = await (deps.readHashes ?? readStoredHashes)();
  const current: Record<string, string> = {};
  const timeoutMs = deps.timeoutMs ?? SOURCE_CHECK_TIMEOUT_MS;

  const fetched = await Promise.all(
    entries.map(async (entry): Promise<SourceCheckRow> => {
      const controller = new AbortController();
      let timer: ReturnType<typeof setTimeout> | undefined;
      const timeout = new Promise<never>((_, reject) => {
        timer = setTimeout(() => {
          controller.abort();
          reject(new Error('Source check timed out'));
        }, timeoutMs);
      });
      try {
        const text = await Promise.race([fetcher(entry.sourceUrl, controller.signal), timeout]);
        const hash = hashText(text);
        current[entry.id] = hash;
        return { id: entry.id, status: 'unchanged', hash };
      } catch {
        return { id: entry.id, status: 'unreachable', hash: null };
      } finally {
        if (timer) clearTimeout(timer);
      }
    })
  );

  const statusById = new Map(diffHashes(previous, current).map((change) => [change.id, change.status]));
  const rows = fetched.map((row) => ({
    ...row,
    status: statusById.get(row.id) ?? row.status,
  }));
  await (deps.writeHashes ?? writeStoredHashes)({ ...previous, ...current });
  return { rows, webBlocked: false };
}
