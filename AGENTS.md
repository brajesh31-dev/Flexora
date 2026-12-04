# Flexora workspace instructions

## Preserve the application

This repository contains the original Flexora responsive page. Keep its HTML component relationships, styling, authored and compiled stylesheet pair, artwork, source order and one-breakpoint layout. Use a minimal edit for requested corrections. Keep imported sources in place unless the task calls for a path change. Compare relevant viewports with a checksummed baseline before changing visual behavior.

## Verify changes

- Preview `index.html` directly or start a local HTTP server from the root.
- Run `python3 scripts/check.py --stage .pages` before shipping a site change.
- Use the [testing matrix](docs/testing.md), especially 1019 and 1020 CSS px.
- Keep HTML, Sass, compiled CSS and source maps coherent when styling changes.
- Describe only observable features. Keep documented browser results limited to the runs actually performed.

## Maintain publication records

Use the [deployment guide](docs/deployment.md) for the GitHub Pages configuration and [automation guide](docs/automation.md) for actions. Record exact file-level license evidence in [Notice](NOTICE.md) before public redistribution. Keep confidential evidence and authentication outside tracked files. Work according to the task's authorization and preserve history. Use meaningful single-file commits for this repository when committing changes.

## Maintain documentation

Write task-specific instructions and include expected results and common failure cases. Keep internal links relative and confirm exact filename case. Cross-link substantive guides through [the documentation index](docs/README.md). Record decisions and unresolved limitations in [Project handoff](PROJECT_HANDOFF.md).
