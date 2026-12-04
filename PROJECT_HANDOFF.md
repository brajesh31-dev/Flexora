# Flexora project handoff

## What runs today

Flexora is a static, responsive study. The production entry point is `index.html` and the runtime stylesheet is `style.css`. The original `style.scss`, stylesheet map and four raster files remain available for maintenance. The only layout breakpoint is 1020 CSS px. No JavaScript build is needed to render the page.

## Local maintenance

1. Open the local workspace and read [Architecture](docs/architecture.md).
2. Open the page from disk or use [Installation](INSTALLATION.md) to run HTTP.
3. Confirm unchanged desktop and narrow layouts with [Testing](docs/testing.md). If a local baseline is available, pass its path to `scripts/check.py --baseline`.
4. Stage only intended files and review changes before committing.
5. Update relevant documentation around the same behavior and record any verification limit.

## Publishing handoff

The remote target is `brajesh31-dev/Flexora` and branch `main`. The [deployment guide](docs/deployment.md) contains exact settings and the health sequence. Establish redistribution clearance with the rights holder for the imported work and derivative screenshots. The root license scope and evidence inventory are in [Notice](NOTICE.md). Check available admin privileges and the actual remote head before pushing.

## Known constraints

The page uses a single primary heading with nested values headings. **Our Values** jumps to the values list. Preserve the layout and this keyboard behavior when handling unrelated requests. Verify on other browser engines separately if needed. [Roadmap](ROADMAP.md) tracks these open items.
