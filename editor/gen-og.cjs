// Render the share card, og.png (2400x1260), from the built page:
//   node editor/gen-og.cjs
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 840 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.join(__dirname, 'pitchaxis-patchbay.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('#loading', { state: 'hidden', timeout: 30000 });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'og.png') });
  await b.close();
})();
