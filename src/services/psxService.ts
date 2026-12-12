import { getHoldings, updateHoldingPrice } from '../database/db';
import { fetchDpsCompanyPrice } from './globalMarkets';

export { priceFreshness } from './priceFreshness';
export type { PriceFreshness } from './priceFreshness';

const YAHOO_HOSTS = [
  'https://query1.finance.yahoo.com/v8/finance/chart',
  'https://query2.finance.yahoo.com/v8/finance/chart',
];
const CACHE_TTL_MS = 15 * 60 * 1000;
const LATEST_PRICE_TIMEOUT_MS = 8_000;
const YAHOO_SOURCE = 'Yahoo Finance (.KAR)';
const DPS_SOURCE = 'PSX DPS company page';

export interface LatestPriceQuote {
  price: number;
  source: string;
  fetchedAt: string;
}

async function fetchPriceFromHost(
  host: string,
  ticker: string,
  signal?: AbortSignal
): Promise<LatestPriceQuote | null> {
  try {
    const response = await fetch(`${host}/${ticker}.KAR?interval=1d&range=1d`, { signal });
    if (!response.ok) return null;
    const data = await response.json();
    const meta = data?.chart?.result?.[0]?.meta;
    const close = data?.chart?.result?.[0]?.['indicators']?.quote?.[0]?.close?.[0];
    const price = meta?.regularMarketPrice ?? (typeof close === 'number' ? close : null);
    if (typeof price !== 'number' || !Number.isFinite(price) || price <= 0) return null;
    return { price, source: YAHOO_SOURCE, fetchedAt: new Date().toISOString() };
  } catch {
    return null;
  }
}

async function fetchPriceWithSource(
  ticker: string,
  signal?: AbortSignal
): Promise<LatestPriceQuote | null> {
  for (const host of YAHOO_HOSTS) {
    const quote = await fetchPriceFromHost(host, ticker, signal);
    if (quote) return quote;
  }
  // Yahoo 429s whole host families for some networks; PSX's own server-rendered
  // company page is the verified second path (probed 2026-10-25).
  const price = await fetchDpsCompanyPrice(ticker);
  if (price === null || !Number.isFinite(price) || price <= 0) return null;
  return { price, source: DPS_SOURCE, fetchedAt: new Date().toISOString() };
}

async function fetchPrice(ticker: string): Promise<number | null> {
  return (await fetchPriceWithSource(ticker))?.price ?? null;
}

// Informational only: the buy price stays user-entered, so a stalled quote must
// never hold the Add Holding form. Abort where possible and bound the whole call.
export async function fetchLatestPrice(
  ticker: string,
  timeoutMs = LATEST_PRICE_TIMEOUT_MS
): Promise<LatestPriceQuote | null> {
  const controller = new AbortController();
  let timer: ReturnType<typeof setTimeout> | undefined;
  const timeout = new Promise<null>((resolve) => {
    timer = setTimeout(() => { controller.abort(); resolve(null); }, timeoutMs);
  });
  try {
    return await Promise.race([fetchPriceWithSource(ticker, controller.signal), timeout]);
  } catch {
    return null;
  } finally {
    if (timer) clearTimeout(timer);
  }
}

export interface RefreshResult {
  success: number;
  failed: number;
  stale: number;
}

// A failed fetch leaves the last good price in place and reports it as stale
// rather than blanking the holding out.
export async function refreshAllPrices(): Promise<RefreshResult> {
  const holdings = await getHoldings();
  let success = 0;
  let failed = 0;
  let stale = 0;

  for (const h of holdings) {
    const isFresh = h.last_fetched && Date.now() - Date.parse(h.last_fetched.includes('T') ? h.last_fetched : `${h.last_fetched}Z`) < CACHE_TTL_MS;
    if (isFresh) {
      success++;
      continue;
    }

    const price = await fetchPrice(h.ticker);
    if (price !== null && h.id) {
      await updateHoldingPrice(h.id, price);
      success++;
    } else {
      failed++;
      if (h.current_price !== null) stale++;
    }
  }

  return { success, failed, stale };
}

export async function refreshSinglePrice(ticker: string, holdingId: number): Promise<number | null> {
  const price = await fetchPrice(ticker);
  if (price !== null) {
    await updateHoldingPrice(holdingId, price);
  }
  return price;
}
