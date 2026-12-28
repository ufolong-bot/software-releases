const { chromium } = require(process.env.PLAYWRIGHT_PATH || 'playwright');
const path = require('node:path');
const assert = require('node:assert/strict');
const origin = 'https://software.piano.com.cn';
const root = process.env.PUBLIC_DIR;
assert.ok(root, 'Set PUBLIC_DIR to the fully assembled static site.');
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const context = await browser.newContext();
    const page = await context.newPage();
    const errors = [], posts = [];
    page.on('pageerror', error => errors.push(error.message));
    await context.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (route.request().method() === 'POST') {
        posts.push(url.href);
        return route.fulfill({ json: { count: 0 } });
      }
      if (url.pathname === '/synco/download-stats') return route.fulfill({ json: { counts: {}, releases: {} } });
      if (url.origin !== origin) return route.fulfill({ status: 204 });
      const name = decodeURIComponent(url.pathname).replace(/^\//, '') + (url.pathname.endsWith('/') ? 'index.html' : '');
      return route.fulfill({ path: path.join(root, name) });
    });
    let checks = 0;
    for (const width of [320, 390, 768, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      for (const file of ['', 'epaper-assistant/', 'epaper-assistant/download.html', 'epaper-assistant/guide.html', 'epaper-assistant/copyright.html']) {
        await page.goto(origin + '/' + file);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), width + ':' + file);
        assert.equal(await page.locator('h1').count(), 1);
        checks++;
      }
      await page.goto(origin + '/');
      await page.click('[data-app="epaper-assistant"] .primary');
      const dialog = page.locator('dialog');
      assert.equal(await dialog.locator('section').count(), 4);
      assert.equal(await dialog.locator('a[href="https://apps.apple.com/us/app/id6840841343"]').count(), 1);
      assert.equal(await dialog.locator('a[href$="EPaperAssistant-phone-0.1.1-dev1.apk"]').count(), 1);
      assert.match(await dialog.innerText(), /中国大陆暂未提供/);
      assert.match(await dialog.innerText(), /未完成手机实测/);
      assert.ok(await page.evaluate(() => document.querySelector('dialog').scrollWidth <= document.querySelector('dialog').clientWidth));
      await page.keyboard.press('Escape');
      await page.click('#filters button:has-text("Android")');
      assert.equal(await page.locator('[data-app="epaper-assistant"]').count(), 1);
      await page.goto(origin + '/epaper-assistant/download.html');
      assert.equal(await page.locator('[data-download-target]').count(), 4, 'Desktop counter targets unchanged');
      assert.equal(await page.locator('#ios a.button').count(), 1);
      assert.equal(await page.locator('#android a.button').count(), 1);
      await page.locator('#android a[href="guide.html#android"]').click();
      assert.equal(new URL(page.url()).hash, '#android');
      assert.ok(await page.locator('h2:has-text("安卓测试版下载安装")').isVisible());
      if (width === 390) {
        await page.goto(origin + '/epaper-assistant/download.html');
        await page.screenshot({ path: path.join(process.env.OUTPUT_DIR || require('node:os').tmpdir(), 'mobile-downloads-390.png'), fullPage: true });
      }
    }
    assert.deepEqual(errors, []);
    assert.deepEqual(posts, [], 'No production analytics writes');
    console.log('PASS', checks, 'page/width checks; four-platform home dialog, Android filter, guide anchor, four old counter targets, zero JS errors and zero writes.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
