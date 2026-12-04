# Flexora architecture

- [System boundary](#system-boundary)
- [Document hierarchy](#document-hierarchy)
- [Rendering sequence](#rendering-sequence)
- [Navigation and interaction](#navigation-and-interaction)
- [Source-to-artifact boundaries](#source-to-artifact-boundaries)

## System boundary

Flexora is one static layout with styles and local raster artwork. A GitHub Pages request serves the same entry document at every viewport width. Each browser evaluates its own viewport against the media query. GitHub Actions prepares an allowlisted artifact and does not transform the main page.

| Component | Input | Output |
| --- | --- | --- |
| HTML | Page text, image paths and metadata | Landmarks, headings, image elements and links |
| CSS | Document structure and viewport | Spacing, fonts, Flexbox formatting and breakpoint-specific layout |
| SCSS | Editable authoring styles | Compiled browser stylesheet, generated separately |
| Raster assets | Four supplied local files | Hero photograph and three values illustrations |
| Branding assets | Flexora mark and repository graphics | Browser favicon and social imagery |
| Hosting | Explicit build artifact | Homepage, static resources and a custom 404 |

## Document hierarchy

```mermaid
flowchart TD
    HTML["html lang=en"] --> Head["head"]
    HTML --> Body["body"]
    Head --> SEO["Title, canonical and JSON-LD"]
    Head --> Stylesheet["style.css and favicon"]
    Body --> Main["main"]
    Body --> Footer["footer with maintainer links"]
    Main --> Hero["section.view-1"]
    Main --> Values["section.view-2"]
    Hero --> HeroContent["Eyebrow, hero heading and photo"]
    Values --> Intro[".top with value headline and button"]
    Values --> Line[".line divider"]
    Values --> List[".bottom"]
    List --> Elements["Vision, Innovation and Connection"]
```

The values introduction comes before the repeated elements in source order. The wide viewport moves the introduction left and the list right with a flex row. The list retains its column direction. Separators render as empty styled elements, so reading order follows text and headings.

## Rendering sequence

```mermaid
sequenceDiagram
    participant Browser
    participant Server as Static server
    Browser->>Server: GET /Flexora/
    Server-->>Browser: index.html
    Browser->>Server: Request style.css and local images
    Server-->>Browser: Static assets
    Browser->>Browser: Parse CSS and evaluate viewport
    Browser->>Browser: Resolve flex sizes and paint
```

The stylesheet is render-blocking because styles affect layout. Images can load and decode asynchronously. The source map is primarily for developer tools. SCSS is not evaluated by a browser request. For useful checks on loading order and asset sizes, see [Performance](performance.md).

## Navigation and interaction

The homepage has no navigation menu or routes. Read by scrolling or use **Our Values** to jump to the values list. The footer links out to GitHub and the portfolio using ordinary anchors. The 404 page has a single home link using the Pages repository prefix.

To inspect interaction, tab from the start of the page. Observe the button and then the two footer links. Press Enter on **Our Values** to reach the list, then on a footer link to verify normal navigation. Open the external URL in a new browser session during testing if you need to retain the local preview.

## Source-to-artifact boundaries

Repository documentation, screenshots and workflow scripts are maintained beside the site. Only files named in `PUBLIC_FILES` in [check.py](../scripts/check.py) enter the Pages artifact. Ensure the distinction between Pages artifact scope and public Git history during publication review. The repository itself would still expose committed documentation and artwork.

| Symptom | Inspect first |
| --- | --- |
| Intended style fails to appear | Network request for `style.css` and computed winning selector. |
| Desktop composition stays in a column | `matchMedia('(min-width: 1020px)').matches` and serving the correct stylesheet. |
| Image displays locally but fails on Pages | Exact case in HTML and membership in the deployment allowlist. |
| GitHub metadata links to the wrong URL | Canonical, Open Graph URL and sitemap together. |

See [CSS architecture](css-architecture.md), [Responsive design](responsive-design.md) and [Deployment](deployment.md) for source and operational details.
