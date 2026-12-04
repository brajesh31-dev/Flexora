# CSS architecture and visual design

- [Source and output](#source-and-output)
- [Selector responsibilities](#selector-responsibilities)
- [Typography and palette](#typography-and-palette)
- [Spacing and component flow](#spacing-and-component-flow)
- [Safe inspection](#safe-inspection)

## Source and output

The page loads [style.css](../style.css). Its authoring form is [style.scss](../style.scss), and [style.css.map](../style.css.map) maps generated rules back to their source. The map records mappings and file names. The imported baseline does not provide a Sass or prefixer version. Preserve the original CSS and source map when a change affects metadata or documentation only.

Sass nesting under `.view-2` compiles to descendant selectors. The mixin `light-wieght-font` sets font weight 200 and opacity 0.8 for the hero eyebrow, the values eyebrow and each values paragraph. Retain the original spelling in source references.

## Selector responsibilities

| Selector | Main behavior | Width-dependent override |
| --- | --- | --- |
| `*` | Clears default box margins and padding and enables border-box sizing | None |
| `body` | Adds 1 rem of padding | None |
| `main` | Sets a black 1 px frame and interior padding | Uniform 3 rem padding |
| `.view-1` | Stacks hero copy and photo with a 1.5 rem gap | Heading increases to 8 rem |
| `.view-1 img` | Uses full available width, cover and a 1 rem radius | None |
| `.view-2` | Stacks introduction, rule and list | Switches to a row |
| `.view-2 .top` | Stacks the values heading block and CTA | Uses 60% nominal width and distributes vertical space |
| `.view-2 .bottom` | Stacks three values and internal dividers | Uses 40% nominal width |
| `.view-2 .bottom .line` | Inherits narrow horizontal rule | Restores full-width horizontal rule inside the desktop list |
| `.view-2 .bottom .elem img` | Uses 4 rem width and a 1:1 aspect ratio | None |

## Typography and palette

The font stack begins with `system-ui` and falls back through common OS fonts to `sans-serif`. Local font availability and browser text rendering can affect line wraps or perceived weight.

| Role | Size on narrow screens | Size at 1020 px and wider | Weight |
| --- | --- | --- | --- |
| Hero heading | 3.8 rem | 8 rem | 300 |
| Values headline | 3 rem | 6 rem | 400 |
| Value titles | 2.5 rem | 2.5 rem | 400 |
| Eyebrows and values body | Browser default in the system stack | Same | 200 |

The black border, rules and values link connect the composition. The link text is `rgb(255, 248, 214)`. The photograph and illustrations supply imagery beyond those CSS colors. The page does not set up a separate custom-property palette or a dark theme.

## Spacing and component flow

The body padding and main frame form a consistent outer edge. Flex gaps separate immediate children. The `.top .text` wrapper groups paragraph and headline so the link can be spaced apart at wide widths. The hero heading limits its width to 70%, and the values headline uses 90%, so line breaks depend on font metrics and the available column width.

```mermaid
flowchart LR
    Reset["Reset and system fonts"] --> Frame["Body and main spacing"]
    Frame --> Hero["Hero stack"]
    Frame --> Values["Values flex layout"]
    Values --> Breakpoint["1020 px overrides"]
    Breakpoint --> Dividers["Vertical outer rule and horizontal inner rules"]
```

## Safe inspection

1. Use the browser Styles pane on a single element before editing source.
2. Change viewport width across 1019 and 1020 px in responsive mode.
3. Check computed `flex-direction`, padding and heading sizes.
4. If the fix requires SCSS, update both compiled CSS and source map using a documented toolchain and inspect the generated diff.
5. Re-run [Testing](testing.md) and check that the values icons stay square.

Flexora uses Flexbox and a single media query. There is no CSS Grid, custom animation or reduced-motion override. The [accessibility guide](accessibility.md) describes the motion check and why it remains useful for future edits.
