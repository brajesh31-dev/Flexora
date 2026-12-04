# Flexora accessibility statement

Flexora is a static responsive design study. The existing layout is preserved while maintainers review reading order, text alternatives, focus and reflow.

## Current behavior

| Area | Implementation and implications |
| --- | --- |
| Landmarks | A main landmark groups the studio content, with a separate footer. |
| Reading order | Values follow the hero in source order at every width. |
| Headings | One level-one heading introduces the studio, a level-two heading introduces the values, and each value uses a level-three heading. |
| Images | The hero has descriptive alternative text. The three decorative icons have empty alt attributes. |
| Keyboard | The values and footer links receive focus. Activating **Our Values** moves focus to the values list. |
| Contrast | Black and pale button colors provide visible separation. Light body text uses composited opacity, so inspect measured contrast against the actual background. |
| Motion | The page defines no animation. Test reduced motion if animated content is later added. |

## Review the page

Use a browser keyboard alone and check Tab, Shift+Tab and Enter. Read with a screen reader by landmark and heading. Zoom and inspect both sides of the breakpoint. For text contrast, use computed colors and compare the opacity-composited result. Use axe as a diagnostic aid and keep a manual record. [Technical review](docs/accessibility.md) · [Testing](docs/testing.md)

## Report a barrier

Include the requirement or task involved, browser, viewport, zoom and assistive technology. Describe which information or action was blocked. Follow [Support](SUPPORT.md). Accessibility results describe the tested cases and do not constitute conformance certification.
