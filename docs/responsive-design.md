# Responsive design and breakpoints

- [Breakpoint contract](#breakpoint-contract)
- [Flexbox geometry](#flexbox-geometry)
- [Viewport checks](#viewport-checks)
- [Diagnose layout changes](#diagnose-layout-changes)

## Breakpoint contract

The base rules define a vertical composition. The only media query, `@media (min-width: 1020px)`, applies inclusively at 1020 CSS pixels. The `viewport` metadata asks mobile browsers to use device width as their starting viewport. Desktop zoom and scrollbars affect the number of CSS pixels available, so device marketing dimensions cannot predict the active rules.

```mermaid
flowchart TD
    A["Browser establishes CSS viewport width"] --> B{"At least 1020 CSS px?"}
    B -->|No| C["Column, horizontal outer divider"]
    B -->|Yes| D["Row, vertical outer divider"]
    C --> E["Values list stays in a column"]
    D --> E
```

| Test width | Expected values layout | Inspection focus |
| --- | --- | --- |
| 320 px | Column | Long words, CTA reachability and image fit |
| 375 px | Column | Heading wrap and spacing |
| 425 px | Column | Flex gaps and icon scaling |
| 768 px | Column | Roomier reading measure with the same rules |
| 1019 px | Column | Last integral width before the media rule |
| 1020 px | Row | First integral width with the horizontal split |
| 1024 px | Row | Large headline in the narrower wide-layout condition |
| 1440 px | Row | Column relationships and hero width |
| 1920 px | Row | Wide image and extended reading measure |

## Flexbox geometry

The hero stays a vertical flex container at all tested widths. Its image covers the width available inside `main`; the height follows the image's intrinsic proportions. A rounded clipping edge belongs to the image styling.

The values container uses `flex-direction: column` initially. Its introduction, divider and values list therefore consume successive vertical bands. At the wide breakpoint, the direction switches to row. The introduction and list carry 60% and 40% nominal widths and remain subject to Flexbox sizing, gaps, and intrinsic content constraints. Reading 60% and 40% as a measured pixel split can obscure how the original CSS resolves the row.

The wide `.line` rule turns the outside separator into a one-pixel vertical rule. The more specific `.bottom .line` rule restores horizontal dividers for the stacked list. The content position changes through CSS while the DOM order stays the same.

## Viewport checks

Open responsive mode, establish an exact CSS viewport width and test the logical transition with the DevTools console.

```js
({
  viewport: innerWidth,
  desktop: matchMedia('(min-width: 1020px)').matches,
  valuesDirection: getComputedStyle(document.querySelector('.view-2')).flexDirection,
  scrollingWidth: document.documentElement.scrollWidth
})
```

Compare the result with the table and [the layout diagram](../brand/layout.svg). Then scroll through the whole page. The small mobile captures are tall because the large headings wrap onto several lines. This is expected in the original composition.

## Diagnose layout changes

- A desktop window may have less than 1020 CSS pixels available at increased zoom or when DevTools is docked. Check `innerWidth` and the active media rule.
- If the outer divider has no height in wide mode, inspect the row alignment and whether the divider is still a direct child of `.view-2`.
- If a divider between values turns vertical, inspect the specificity of `.view-2 .bottom .line`.
- If a long word forces overflow after a copy change, isolate its minimum-content width before changing the breakpoint.
- Browser toolbar emulation changes available screen space. Compare viewport sizes and font settings when reproducing a report across browsers.

Use [Testing](testing.md) for the automated matrix and [CSS architecture](css-architecture.md) for the selector reference.
