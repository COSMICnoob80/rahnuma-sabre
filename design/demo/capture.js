// Drives the built web app (dist-web) in headless Chrome and screenshots each
// beat at phone resolution. Navigation uses the React fiber navigator because
// react-native-web tab anchors ignore synthetic .click() calls on this build.
const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME = process.env.CHROME_BIN || '/usr/bin/google-chrome';
const BASE = process.env.BASE_URL || 'http://localhost:8099/';
const OUT = process.env.OUT_DIR || path.join(__dirname, 'frames');
const W = 780, H = 1700;

fs.mkdirSync(OUT, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// Navigate via the React navigator instance found in the fiber tree.
// type: 'tab' targets the tab navigator; 'stack' targets any stack navigator.
async function nav(page, routeName, type = 'tab') {
  const ok = await page.evaluate((routeName, type) => {
    const root = document.getElementById('root');
    if (!root) return 'no-root';
    const k = Object.keys(root).find((x) => x.startsWith('__reactContainer') || x.startsWith('__reactFiber'));
    if (!k) return 'no-fiber';
    let f = root[k];
    const seen = new Set();
    const stack = [f];
    let count = 0;
    while (stack.length && count < 9000) {
      const n = stack.pop();
      if (!n || seen.has(n)) continue;
      seen.add(n);
      count++;
      const p = n.memoizedProps;
      if (p && p.navigation && typeof p.navigation.getState === 'function') {
        try {
          const st = p.navigation.getState();
          if (st.type === type) {
            p.navigation.navigate(routeName);
            return 'ok';
          }
        } catch (e) {}
      }
      if (n.child) stack.push(n.child);
      if (n.sibling) stack.push(n.sibling);
    }
    return 'nf';
  }, routeName, type);
  await sleep(1200);
  return ok;
}

async function shot(page, name) {
  await sleep(700);
  // top of the page for the active scene
  await page.evaluate(() => window.scrollTo(0, 0));
  await sleep(250);
  await page.screenshot({ path: path.join(OUT, `${name}.png`) });
  console.log('captured', name);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars', `--window-size=${W},${H}`],
    defaultViewport: { width: W, height: H, deviceScaleFactor: 1 },
  });
  const page = await browser.newPage();
  await page.goto(BASE, { waitUntil: 'networkidle0', timeout: 60000 });
  await sleep(2000);

  // --- PIN setup: two inputs + Set PIN button (native setters via DOM) ---
  await page.evaluate(() => {
    const set = (el, v) => {
      const s = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
      s.call(el, v);
      el.dispatchEvent(new Event('input', { bubbles: true }));
    };
    const i = document.querySelectorAll('input');
    if (i.length >= 2) { set(i[0], '4242'); set(i[1], '4242'); }
    const els = Array.from(document.querySelectorAll('div')).filter((x) => x.textContent.trim() === 'Set PIN');
    if (els.length) els[els.length - 1].click();
  });
  await sleep(2500);
  await shot(page, '00-lock');

  // --- Tab beats via fiber nav (navigate THEN shot) ---
  const tabs = [
    ['Dashboard', '01-dashboard'],
    ['Portfolio', '02-portfolio'],
    ['CommandCenter', '03-command'],
    ['Budget', '04-budget'],
    ['Settings', '05-settings'],
  ];
  for (const [route, name] of tabs) {
    await nav(page, route, 'tab');
    if (route === 'CommandCenter') await sleep(26000); // feeds need time to land or go stale
    await sleep(600);
    await shot(page, name);
  }

  // --- Stack screens (More hub children) ---
  const stacks = [
    ['More', '06-more'],
    ['Costs', '07-costs'],
    ['Calculators', '08-calculators'],
  ];
  for (const [route, name] of stacks) {
    const r = await nav(page, route, 'stack');
    if (r !== 'ok') console.log('miss stack', route, r);
    await shot(page, name);
    await nav(page, 'Tabs', 'stack');
  }

  await browser.close();
})().catch((e) => {
  console.error('CAPTURE FAILED:', e.message);
  process.exit(1);
});
