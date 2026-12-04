const assert = require('node:assert/strict');
const { spawn } = require('node:child_process');
const { chromium } = require('playwright');
const { AxeBuilder } = require('@axe-core/playwright');

async function check() {
    const base = 'http://127.0.0.1:8765';
    const server = spawn(process.env.FLEXORA_PYTHON || 'python3',
        ['-m', 'http.server', '8765', '--bind', '127.0.0.1', '--directory', '.pages']);
    let browser;
    try {
        let response;
        for (let attempt = 0; attempt < 30; attempt++) {
            response = await fetch(base).catch(() => null);
            if (response?.ok) break;
            await new Promise(resolve => setTimeout(resolve, 100));
        }
        assert.ok(response?.ok, 'Static preview did not start');
        browser = await chromium.launch({ executablePath: process.env.FLEXORA_CHROME });
        const context = await browser.newContext();
        const page = await context.newPage();
        for (const width of [320, 375, 425, 768, 1019, 1020, 1024, 1440, 1920]) {
            await page.setViewportSize({ width, height: 900 });
            await page.goto(base, { waitUntil: 'load' });
            const metrics = await page.evaluate(() => ({
                direction: getComputedStyle(document.querySelector('.view-2')).flexDirection,
                width: document.documentElement.scrollWidth,
                images: Array.from(document.images).every(image => image.complete && image.naturalWidth > 0)
            }));
            assert.equal(metrics.direction, width < 1020 ? 'column' : 'row');
            assert.ok(metrics.width <= width, `Horizontal overflow at ${width}px`);
            assert.ok(metrics.images, `Image failed to load at ${width}px`);
            if ([320, 768, 1440].includes(width)) {
                const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze();
                assert.deepEqual(results.violations.map(violation => violation.id), []);
            }
        }
        assert.equal(await page.locator('h1').count(), 1);
        assert.equal(await page.locator('.view-2 h2').count(), 1);
        assert.equal(await page.locator('#values h3').count(), 3);
        await page.keyboard.press('Tab');
        assert.equal(await page.locator(':focus').innerText(), 'Our Values');
        await page.keyboard.press('Enter');
        assert.equal(new URL(page.url()).hash, '#values');
        assert.equal(await page.locator(':focus').getAttribute('id'), 'values');
        await page.keyboard.press('Tab');
        assert.equal(await page.locator(':focus').getAttribute('href'), 'https://github.com/brajesh31-dev');
        await page.keyboard.press('Tab');
        assert.equal(await page.locator(':focus').getAttribute('href'), 'https://brajesh31.com/');
        await page.goto(base + '/404.html');
        assert.equal(await page.getByRole('link', { name: 'Return to Flexora' }).getAttribute('href'), '/Flexora/');
        console.log('Chromium checks passed at nine widths, including three axe audits, keyboard order and the 404 link.');
    } finally {
        if (browser) await browser.close();
        server.kill();
    }
}
check().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
