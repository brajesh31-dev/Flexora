# Flexora presentation and viva guide

- [Demonstration](#demonstration)
- [Foundations](#foundations)
- [Implementation](#implementation)
- [Verification and operations](#verification-and-operations)
- [Glossary](#glossary)

## Demonstration

Open the page from the local HTTP preview and show 375 px, 768 px and 1440 px. Emphasize that the 768 px case uses the same base layout as 375 px. Compare 1019 and 1020 px directly. Inspect `.view-2` and its separators in DevTools. End by showing the checks and the publication prerequisite in the report.

## Foundations

**What is Flexora?** A static creative-studio composition that demonstrates responsive layout with HTML and CSS.

**Is there a JavaScript frontend?** The browser executes no app script. JSON-LD is metadata present in the HTML.

**What appears in the page?** A hero with text and a photograph, followed by the values introduction and Vision, Innovation and Connection blocks.

**What does mobile-first mean here?** The column layout is declared in the base CSS. A min-width media query supplies the wider override.

**What is the tablet breakpoint?** Flexora has one breakpoint. The tablet example uses the base column layout at 768 px.

**Why are there two stylesheet forms?** SCSS supports authoring with nesting and mixins. The browser consumes the compiled CSS.

## Implementation

**Why can the document preserve reading order at desktop width?** Flexbox changes the visual orientation of direct children without reordering the source.

**Why do inside dividers stay horizontal?** Inside the wide media query a selector targeting `.bottom .line` overrides the general divider dimensions.

**What do the 60% and 40% values mean?** They specify nominal column widths. Flex sizing, gaps and other children also participate in the used layout.

**What changes between 1019 and 1020 px?** At 1020 px, the values layout switches to a row, the outer divider becomes vertical, two headings increase in size and main padding switches to the wide value.

**Why might the page wrap text differently on another computer?** System font selection and browser layout metrics affect glyph measurement.

**What happens when Our Values is activated?** The native link jumps to the values list and moves keyboard focus there.

**How do you find the original SCSS from browser styles?** Open the generated stylesheet in DevTools with source maps enabled and confirm `style.css.map` is available.

## Verification and operations

**How would you detect horizontal overflow?** Compare `document.documentElement.scrollWidth` against the intended viewport width.

**Why test the exact boundary?** A single wide and narrow screenshot can miss an off-by-one assumption or a mismatch between code and documentation.

**Why does the social image use PNG and the favicon use SVG?** The raster social asset serves preview clients, while the SVG favicon scales in the browser tab.

**Why can a screenshot hash change with the same source?** Browser rendering and image decoding can produce raster-level differences. Check layout metrics, compare pixels, and verify asset byte hashes independently.

**How does Pages avoid serving repository files?** The workflow uploads an explicit artifact assembled from a list of public site files.

**What does the README updater do when status is unchanged?** It exits without a commit after comparing the new status block with the one already present.

**What makes a licensing claim verifiable?** Evidence must tie the file to its rights holder and grant the specific distribution or hosting rights needed.

## Glossary

| Term | Meaning in Flexora |
| --- | --- |
| Breakpoint | CSS viewport threshold that turns on the wide overrides. |
| Canonical URL | Preferred address in site metadata and the sitemap. |
| CSS pixel | Logical viewport unit used for the media query. |
| Flex container | Element whose immediate children participate in Flexbox sizing. |
| Source map | Mapping from generated CSS positions to authoring source. |
| Artifact | Set of static files passed from the package job to Pages. |
| Structured data | JSON-LD containing machine-readable website, code and person information. |
