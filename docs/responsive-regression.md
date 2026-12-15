# Diagnose a Flexora layout or deployment regression

Use this runbook when the live page abruptly becomes wide, a value disappears, or an image works on a local checkout but not on Pages. It compares the same page at adjacent widths and checks the deployed copy independently. No Sass rebuild or browser extension is needed to follow it.

## Reproduce at the breakpoint

Serve your checkout using the [local preview instructions](../README.md#run-locally). Open the same route on the [Pages site](https://brajesh31-dev.github.io/Flexora/). Use the same browser, zoom and CSS viewport height for both. At each width, record the computed direction of `.view-2`, document scroll width, and whether all four content images loaded.

| Width | Expected observation |
| --- | --- |
| 320 CSS px | Values follow the introduction in a column; the page scrolls down but not sideways. |
| 1019 CSS px | The outer divider still runs horizontally and the values remain stacked. |
| 1020 CSS px | The outer divider becomes vertical and the introduction and list sit side by side. Internal separators remain horizontal. |
| 1440 CSS px | The same wide rule applies. The hero still precedes the values in reading order. |

Use the [1019 px](screenshots/1019.png) and [1020 px](screenshots/1020.png) repository captures as reference evidence, not as an exact pixel contract across operating systems. To separate layout from fonts, first compare the computed direction and document width, then inspect text wrapping and spacing.

## Discriminate layout, keyboard and delivery failures

1. If local and live both fail at the same width, check the effective CSS viewport, active media query and the computed Flexbox direction. See [responsive design](responsive-design.md#diagnose-layout-changes). If the row is correct but a divider is not, check whether it is the outer divider or one inside the list.
2. If a pointer can activate **Our Values** but a keyboard cannot, Tab to the link and press Enter. The address should gain `#values`; the focus destination is the values region. Press Tab again and expect the first footer link. Distinguish a focus error from the browser positioning the scroll at a different pixel.
3. If only live fails, use the Network panel for `style.css` and the first missing image. The request should be rooted under `/Flexora/`, should use the exact case in [index.html](../index.html), and should return the right resource rather than a successful HTML error response. Run the local staging checker before considering any publishing action.

```mermaid
flowchart TD
  Report["Reported layout, focus or missing asset"] --> Same["Compare local and Pages with the same CSS viewport"]
  Same --> Both{"Same symptom on both?"}
  Both -->|Yes| Local["Inspect media rule, computed geometry or focus"]
  Both -->|No| Remote["Check project prefix, filenames and deployed resource"]
  Local --> Verify["Run staging and browser checks"]
  Remote --> Verify
  Verify --> Close["Record exact width, result and revision"]
```

## Compare a deployed file to staging

From the checkout under review, stage the exact release files. Compare actual response bytes for CSS or an image. A matching CSS hash does not by itself prove the HTML or all assets are current; compare the corresponding files when relevant.

```sh
python3 scripts/check.py --stage .pages
live_css="$(mktemp)"
curl -fsSL https://brajesh31-dev.github.io/Flexora/style.css -o "$live_css"
cmp .pages/style.css "$live_css"
```

If the comparison differs, identify the last successful [Pages deployment](https://github.com/brajesh31-dev/Flexora/actions/workflows/deploy-pages.yml) and compare its source commit. A documentation-only update does not normally redeploy Pages. Do not alter clearance variables or trigger a publication to hide a diagnostic difference. [Deployment guide](deployment.md#check-the-published-site) · [Browser verification](testing.md#browser-matrix)

## Capture enough evidence to fix the problem

In a [bug](../.github/ISSUE_TEMPLATE/bug.md) or [accessibility report](../.github/ISSUE_TEMPLATE/accessibility.md), include the exact source or live route, CSS viewport, zoom, browser, expected and actual behavior, and whether the local preview differs. For an accessibility issue, name the user task and where focus or information was lost. For an asset issue, supply the relative path, status and content type, not private browser or session data. A screenshot is most useful when it shows the actual failing width and the affected element.
