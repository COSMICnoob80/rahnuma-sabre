export const BUY_PRICE_LABEL = 'Buy price — your cost basis';
export const USE_LATEST_LABEL = 'Use latest as buy price';
export const LATEST_UNAVAILABLE =
  'Latest price unavailable. Enter your actual buy price; Refresh Prices on the portfolio screen will retry.';

const PKT_OFFSET_MS = 5 * 60 * 60 * 1000;

export function formatLatestTimestamp(fetchedAt: string): string {
  const fetchedMs = Date.parse(fetchedAt);
  if (!Number.isFinite(fetchedMs)) return 'time unknown';
  const pkt = new Date(fetchedMs + PKT_OFFSET_MS).toISOString();
  return `${pkt.slice(0, 10)} ${pkt.slice(11, 16)} PKT`;
}

export function buildLatestPriceLine(price: number, source: string, fetchedAt: string): string {
  return `Latest: Rs. ${price.toFixed(2)} · ${source} · ${formatLatestTimestamp(fetchedAt)}`;
}
