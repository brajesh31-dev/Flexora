# Flexora verification and browser compatibility

- [Local static validation](#local-static-validation)
- [Browser matrix](#browser-matrix)
- [Baseline capture](#baseline-capture)
- [Manual checks](#manual-checks)
- [Evidence boundaries](#evidence-boundaries)

## Local static validation

```sh
python3 scripts/check.py --stage .pages
```

The checker validates case-sensitive references, HTML metadata and JSON-LD, the sitemap, brand SVG XML, internal Markdown links and the Pages artifact manifest. This complements parser and browser checks. See [Automation](automation.md) for CI inputs.

```sh
npx --yes html-validate@9.7.1 index.html 404.html
npx --yes prettier@3.5.3 style.css --debug-check
```

The CSS check parses and verifies stable formatting round-tripping without formatting the imported file.

## Browser matrix

The Playwright script starts a local server bound to loopback and checks the staged site. Its default browser is the Playwright-managed Chromium binary. It checks at 320, 375, 425, 768, 1019, 1020, 1024, 1440 and 1920 CSS pixels. Check targets include layout direction, image availability and overflow. At 320, 768 and 1440 px it also audits WCAG 2 A/AA and 2.1 A/AA axe tags. Another narrow-screen check disables page JavaScript and verifies that headings, images and keyboard navigation to the values region still work.

```sh
npm install --no-save --no-package-lock playwright@1.56.1 @axe-core/playwright@4.10.2
npx playwright install chromium
node scripts/browser-check.cjs
```

## Baseline capture

Keep a directory containing the original eight files and `SHA256.json` with a hash entry for each relative name. On Windows, with graphical Chrome installed, run the capture script against that directory.

```powershell
./scripts/capture.ps1 -Baseline 'C:/path/to/original-snapshot'
```

The script makes before-and-after captures of the original content area at nine exact viewport widths. It compares geometry and reports PNG hashes. Browser paint and image sampling can produce differing hashes for the same geometry. Review regions with differences when assessing visual fidelity. Original asset byte checks are independent of PNG comparison.

The initial branding pass matched the original content area at all nine widths. The current captures include intentional copy and control changes. Use `-AllowLayoutChanges` when comparing this revision with the imported baseline. Separate keyboard checks cover link focus, activation, the destination and the footer.

## Manual checks

| Check | Interpretation |
| --- | --- |
| Read top to bottom at 320 px | Content must remain accessible through vertical scrolling. |
| Compare 1019 and 1020 px | Expect the outer divider orientation and values arrangement to change together. |
| Tab through the document | Check focus on the values and footer links. |
| Read with a screen reader | Check the hero description, landmarks and the consecutive heading levels. |
| Zoom on a desktop browser | Verify content reflows as the CSS viewport moves through the breakpoint. |
| Open in Firefox and Safari when available | Compare computed layout and request results. System fonts may wrap differently. |

## Evidence boundaries

Chromium is the primary exercised browser. Flexible box layout, rem units and the viewport query are intended for modern browsers. Firefox and Safari require separate run records before claiming validation on them. Automated checks do not establish accessibility conformance. Hosted checks require an active GitHub Pages deployment.
