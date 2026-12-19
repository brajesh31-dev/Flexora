# Flexora

![Flexora, a responsive web design study](brand/banner.svg)

![HTML, CSS and SCSS](https://img.shields.io/badge/runtime-HTML%20%2B%20CSS-171717) [![Validate Flexora](https://github.com/brajesh31-dev/Flexora/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/Flexora/actions/workflows/ci.yml)

[🌐 Live design study](https://brajesh31-dev.github.io/Flexora/) · [📷 Viewport gallery](#screenshots) · [🧪 Regression runbook](docs/responsive-regression.md) · [📚 Documentation](docs/README.md)

## Contents

Flexora is a mobile-first creative-studio page maintained by Brajesh Kumar. It demonstrates how an editorial hero and three values can share a single document order while the CSS changes the composition for wider screens.

- [Project scope](#project-scope)
- [Screenshots](#screenshots)
- [Run locally](#run-locally)
- [Architecture and source](#architecture-and-source)
- [Responsive design](#responsive-design)
- [Visual design and accessibility](#visual-design-and-accessibility)
- [Verify changes](#verify-changes)
- [Deployment and search](#deployment-and-search)
- [Maintenance reference](#maintenance-reference)
- [Repository status](#repository-status)
- [Maintainer and licensing](#maintainer-and-licensing)

## Project scope

A single fixed-width composition can force readers to zoom or scroll sideways on narrow screens. Flexora uses a column layout for narrow viewports and a split values layout for wide viewports. The project preserves the imported hero, imagery, copy and values while documenting how each piece responds to available space.

| Objective | Current implementation |
| --- | --- |
| Keep the reading order predictable | A single HTML document with a hero followed by the values section. |
| Adapt without a runtime dependency | Flexbox and a CSS media query at 1020 CSS pixels. |
| Make the project inspectable | Source SCSS, compiled CSS and a source map sit beside the HTML. |
| Support static hosting | Relative asset paths and a checked, explicit deployment artifact. |
| Give maintainers a reproducible handoff | Source, testing and publishing procedures live in the [documentation index](docs/README.md). |

The page is a design study. The **Our Values** link jumps to the three value descriptions. The footer links to the maintainer's GitHub profile and portfolio. The project has no JavaScript application, site menu, form, backend, CSS Grid or animation. JSON-LD is declarative metadata.

## Screenshots

Genuine Chromium captures show the original content area with the branding and metadata changes applied. The selection below uses scaled previews. Follow individual links for the full-height images. The footer sits below the area shown so these images can be compared against the imported page.

| Mobile at 375 px | Tablet at 768 px | Desktop at 1440 px |
| --- | --- | --- |
| [![375 px layout](docs/screenshots/375.png)](docs/screenshots/375.png) | [![768 px layout](docs/screenshots/768.png)](docs/screenshots/768.png) | [![1440 px layout](docs/screenshots/1440.png)](docs/screenshots/1440.png) |

Additional captures: [320 px](docs/screenshots/320.png), [425 px](docs/screenshots/425.png), [1019 px](docs/screenshots/1019.png), [1020 px](docs/screenshots/1020.png), [1024 px](docs/screenshots/1024.png) and [1920 px](docs/screenshots/1920.png). See the [verification guide](docs/testing.md) for the comparison procedure and limits.

## Run locally

Open `index.html` in a browser to inspect the design with no build step. To reproduce HTTP asset resolution, run this from the repository folder.

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

On Windows, use `py -3` or your installed Python executable in place of `python3`. Visit [the preview endpoint](http://127.0.0.1:8080/) while the command is running. See [Installation](INSTALLATION.md) for prerequisite and port checks.

## Architecture and source

```mermaid
flowchart LR
    SCSS["style.scss"] --> CSS["style.css"]
    CSS --> Map["style.css.map"]
    HTML["index.html"] --> CSS
    HTML --> Images["Local WebP and PNG assets"]
    HTML --> Meta["SEO and maintainer metadata"]
    HTML --> Footer["Maintainer links"]
    CSS --> Layout["Browser layout and paint"]
    Images --> Layout
```

| Location | Responsibility |
| --- | --- |
| `index.html` | Page structure, metadata, local image references and footer. |
| `style.scss` | Nested source selectors, typography mixin and breakpoint overrides. |
| `style.css` | Stylesheet loaded by the browser. Includes the flexible layout rules. |
| `style.css.map` | Original mapping from generated declarations to source. |
| Root raster files | Original hero photograph and decorative values artwork. |
| `brand/` | Flexora mark, documentation banner, social image and layout diagram. |
| `docs/` | Implementation, verification, publishing and academic documentation. |
| `scripts/` | Static validation, browser checks, capture and README maintenance. |
| `.github/` | CI, Pages, README automation and contributor configuration. |

The browser reads the compiled CSS directly. An SCSS edit alone has no effect on the preview. The image for each value belongs to its own `.elem`, and `.line` elements separate groups without introducing content into the document outline. See [Architecture](docs/architecture.md) and [CSS architecture](docs/css-architecture.md).

## Responsive design

| Width | Values section | Divider between values intro and list | Hero heading |
| --- | --- | --- | --- |
| Below 1020 px | Column, with intro before list | Horizontal | 3.8 rem |
| At least 1020 px | Row, with intro at left | Vertical | 8 rem |

The desktop row uses nominal 60% and 40% basis widths. Flexbox accounts for the gaps and divider when resolving available space. The dividers inside the list remain horizontal. There is no dedicated tablet rule. At 768 px the layout remains a column and the extra room changes wrapping.

![Diagram of Flexora below and above its breakpoint](brand/layout.svg)

Use [Responsive design](docs/responsive-design.md) for breakpoint mechanics, viewport inspection and mobile troubleshooting.

## Visual design and accessibility

The original design uses system typography, lightweight body copy, thin black rules and a rounded hero photo. The black button uses pale text (`rgb(255, 248, 214)`). The Flexora brand assets reuse those colors in the repository and browser tab.

The main landmark contains both sections. The hero photo has descriptive alternative text. The values icons have empty alternative text because the adjacent headings identify their purpose. One page heading introduces the studio, followed by the values heading and three subordinate headings. [Accessibility](ACCESSIBILITY.md) explains the manual reading-order and keyboard checks.

## Verify changes

From the repository root, run `python3 scripts/check.py --stage .pages` to check local paths, metadata, sitemap, internal documentation references and the artifact allowlist. Windows users can substitute their Python executable as above. Check 1019 and 1020 px next to one another in DevTools, then verify a narrow and wide sample after reloading.

A browser check is configured in CI. It checks image loading, layout direction and horizontal overflow at nine widths and runs axe at three widths. Manual checks remain important for judging image descriptions, the unchanged button and visual fidelity. See [Testing](docs/testing.md) for exact commands and [Troubleshooting](TROUBLESHOOTING.md) for symptoms.

## Deployment and search

The site is published through GitHub Pages at [Flexora](https://brajesh31-dev.github.io/Flexora/). The [provenance notice](NOTICE.md) records the maintainer's publication authorization and the scope of the license. [Deployment](docs/deployment.md) covers the Actions setting, artifact layout, verification and recovery. The homepage uses a canonical URL, Open Graph, social card and JSON-LD. The [SEO guide](docs/seo.md) covers sitemap submission and crawler validation.

## Repository status

<!-- repo-status:start -->
| GitHub metric | Latest recorded value |
| --- | --- |
| Stars | 3 |
| Forks | 0 |
| Technical guides and index | 14 |
| Latest completed main CI run | success |
| Latest Pages deployment status | success |
<!-- repo-status:end -->

The automation updates only this status section at 09:00 and 21:00 IST or when dispatched manually. It queries repository metrics and the latest recorded CI and Pages state. See [Automation](docs/automation.md).

## Maintenance reference

### Customize within the original structure

| Change | First source to inspect | Regression check |
| --- | --- | --- |
| Update an authorized project link | Footer in `index.html`, then [maintainer records](MAINTAINERS.md) | Tab to the link and inspect its destination. |
| Update search copy | Head of `index.html` | Check the title, description, canonical and shared social image. |
| Correct a style rule | `style.scss` plus compiled output | Review rules and map, then compare the layout above and below 1020 px. |
| Replace an authorized photograph | Current photo path and HTML alternative text | Verify permission, dimensions, readability and the staged response. |
| Change technical documentation | [Documentation index](docs/README.md) and the affected guide | Follow the index to the updated topic and run the internal link checker. |

### Read the page as a visitor

Scroll through the introduction, photograph and values. At desktop widths the values headline and details can be seen beside one another. At narrow widths the relationship is sequential. Use **Our Values** to jump to the descriptions or follow the maintainer links at the end. See the [FAQ](FAQ.md) for common questions.

### Diagnose a missing asset

Open the Network pane and reload without cache. If the stylesheet or an image returns HTML instead of its expected file, inspect the request URL and filename case. The original paths are relative to the HTML document. The custom fallback is the one place where a root-relative link intentionally includes the `/Flexora/` project prefix.

### Interpret test evidence

The screenshot script compares the main area's rendering with the preserved local input. The tests check geometry and image loading at nine widths. Axes of change such as different system fonts, particular screen readers and production response headers need their own observations. See the [verification guide](docs/testing.md) for the expected assertions and how to collect evidence.

### Security and privacy

The page requires no secrets, cookies, application storage or third-party browser scripts. Host access logs and outgoing navigation follow the relevant providers' practices. The README workflow has narrowly specified GitHub token permissions. Use [Privacy](PRIVACY.md) for data handling and [Security](SECURITY.md) to report a possible vulnerability.

## Maintainer and licensing

Brajesh Kumar maintains Flexora under the current GitHub username `brajesh31-dev` and previously used `brajesh31`. His GitHub bio identifies AI engineering and full-stack development as his professional focus. Find the verified profiles in [Maintainers](MAINTAINERS.md).

See [Contributing](CONTRIBUTING.md) for changes, [Support](SUPPORT.md) for reproducible issues and the [Roadmap](ROADMAP.md) for proposed work. The standard [MIT license](LICENSE) applies to newly authored repository material contributed under it. The [provenance notice](NOTICE.md) and [asset inventory](THIRD_PARTY_LICENSES.md) describe the unresolved legacy files and screenshot rights.
