const { chromium } = require('/Users/aboshifb/Desktop/Personal/Projects/abosh.io/instagram/toolkit/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/Users/aboshifb/Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell' });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/frames.html');
  await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  for (const id of ['A1','A2','B1','B2','C1','C2']) await (await p.$('#' + id)).screenshot({ path: __dirname + '/' + id + '.jpg', quality: 92, type: 'jpeg' });
  await b.close();
})();
