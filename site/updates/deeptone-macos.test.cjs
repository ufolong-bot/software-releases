// Use an existing Playwright installation. Local mode intercepts every request.
// Live mode reads only the public site and never submits download statistics.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(process.env.PLAYWRIGHT_PATH || 'playwright');
const mac = require('../../products/deeptone/release-macos.json');
const win = require('../../products/deeptone/release.json');
const origin = 'https://software.piano.com.cn';
assert.equal(mac.hosting, new URL(origin).host);
const directory = new URL('./', mac.assets.app.url);
assert.equal(directory.origin, origin);
assert(directory.pathname.startsWith('/deeptone/downloads/'));
assert.equal(win.hosting, new URL(origin).host);
const assets = [...Object.values(mac.assets), ...Object.values(win.assets)];
assert.equal(new Set(assets.map(a => a.url)).size, assets.length);
for (const asset of assets) {
  assert.equal(asset.url, new URL(asset.name, directory).href);
}
const local = process.env.PUBLIC_DIR;
assert(local || process.env.CHECK_LIVE === '1', 'Set PUBLIC_DIR or CHECK_LIVE=1');
const products = ['deeptone', 'epaper-assistant', 'duodock', 'huiying', 'synco'];
const pages = ['/', ...products.flatMap(id => ['index', 'download', 'guide', 'copyright'].map(p => '/' + id + '/' + p + '.html'))];

async function run() {
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROME_PATH || undefined});
  try {
    const errors = [];
    let layouts = 0;
    for (const [system, ua] of [['mac', 'Macintosh; Intel Mac OS X 10_15_7'], ['windows', 'Windows NT 10.0; Win64; x64']]) {
      const page = await browser.newPage({userAgent:'Mozilla/5.0 ('+ua+') AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36', serviceWorkers:'block'});
      page.setDefaultTimeout(local ? 8000 : 30000);
      page.on('pageerror', e => errors.push(e.message));
      await page.route('**/*', route => {
        const request = route.request();
        const url = new URL(request.url());
        if (request.method() !== 'GET' || url.origin !== origin) return route.abort();
        if (url.pathname === '/synco/download-stats') return route.fulfill({json:{counts:{}}});
        if (!local) return route.continue();
        const file = path.resolve(local, '.'+url.pathname+(url.pathname.endsWith('/')?'index.html':''));
        if (!file.startsWith(path.resolve(local)+path.sep) || !fs.existsSync(file)) return route.abort();
        return route.fulfill({path:file});
      });
      const sizes = local && system === 'mac' ? [320,390,768,1024,1440] : [390,1440];
      for (const width of sizes) {
        await page.setViewportSize({width,height:900});
        const paths = local && system === 'mac' ? pages : pages.slice(0,6);
        for (const route of paths) {
          const resp = await page.goto(origin+route);
          assert(resp && resp.ok(),route);
          const state = await page.evaluate(async () => {
            await document.fonts.ready;
            const imgs = [...document.images];
            for (const img of imgs) img.loading = 'eager';
            await Promise.all(imgs.map(img => img.decode().catch(() => {})));
            return [document.documentElement.scrollWidth - innerWidth, imgs.filter(i=>!i.naturalWidth).map(i=>i.src)];
          });
          assert(state[0] <= 1 && !state[1].length, JSON.stringify({route,width,state}));
          ++layouts;
          if (route === '/') {
            await page.locator('[data-app="deeptone"] .primary').click();
            const dialog = page.locator('dialog[open]');
            const urls = await dialog.locator('.links a').evaluateAll(links => links.map(a=>a.href));
            const first = system === 'mac' ? mac.assets.app.url : win.assets.portable.url;
            assert.equal(urls[0],first);
            assert.deepEqual(urls.sort(), [mac.assets.app.url,win.assets.portable.url].sort());
            assert(await dialog.evaluate(d=>d.scrollWidth<=d.clientWidth+1));
            await page.keyboard.press('Escape');
            await page.locator('#filters button').filter({hasText:'macOS'}).click();
            assert(await page.locator('[data-app="deeptone"]').isVisible());
          }
          if (route === '/deeptone/index.html') {
            const link = page.locator('details[open] .read-full').first();
            assert.equal(await link.getAttribute('href'), 'guide.html');
          }
          if (route === '/deeptone/download.html') {
            assert.equal(await page.locator('.download-row').first().getAttribute('id'),system);
            for (const [key,item] of [['windows',win.assets.portable],['mac',mac.assets.app]]) {
              const a = page.locator('#'+key+' .download-option a');
              assert.equal(await a.getAttribute('href'),item.url);
              assert(await a.isVisible());
            }
            assert.equal(await page.locator('#windows .download-option a').getAttribute('data-download-target'),'deeptone-win-2026_12_29-preview-zip');
            for (const m of [mac,win]) assert.equal(await page.locator('a[href="'+m.assets.checksums.url+'"]').count(),1);
            assert.equal(await page.locator('a[href="'+win.assets.portable.mirror+'"]').count(),1);
            const text = await page.locator('#mac').innerText();
            for (const s of ['14.5','DMG','Apple Silicon','未公证',(mac.assets.app.bytes/1e6).toFixed(1)+' MB']) assert(text.includes(s),s);
            if (process.env.OUTPUT_DIR) await page.screenshot({path:path.join(process.env.OUTPUT_DIR,system+'-'+width+'.png'),fullPage:true});
          }
        }
      }
      await page.goto(origin+'/deeptone/download.html#mac');
      await page.locator('a[href="guide.html#mac"]').click();
      await page.waitForURL('**/deeptone/guide.html#mac');
      assert((await page.locator('#mac').innerText()).includes('推出磁盘镜像'));
      await page.close();
    }
    assert.deepEqual(errors,[]);
    console.log('PASS',layouts,'layouts, Mac and Windows direct and quick downloads, platform order, guide, checksums, no live tracking writes');
  } finally { await browser.close(); }
}
run().catch(e=>{console.error(e); process.exitCode=1;});
