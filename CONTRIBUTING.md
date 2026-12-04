# Contributing to Flexora

- [Set up and scope your change](#set-up-and-scope-your-change)
- [Reviewing a responsive change](#reviewing-a-responsive-change)
- [Git and documentation](#git-and-documentation)
- [Submit for review](#submit-for-review)

## Set up and scope your change

Use [Installation](INSTALLATION.md) to preview the static page. Read [Architecture](docs/architecture.md) before changing source. Keep the imported component hierarchy, selectors, images and design unless a requested change explicitly affects them. Supply a source and permission record for any image, text or code brought in from elsewhere.

## Reviewing a responsive change

- Retain base narrow styling and inspect the existing 1020 px rule before introducing an override.
- Use exact path casing and relative references for deployable assets.
- Change Sass and compiled CSS together when modifying a stylesheet rule. Review the map if regenerated.
- Test 320 px, 768 px and 1440 px, and compare 1019 with 1020 px when geometry changes.
- Verify keyboard focus and reading order when adjusting markup.
- Use the [testing guide](docs/testing.md) for local checks and record any browser limits.

## Git and documentation

Prefer one coherent changed file per conventional commit, for example `docs: clarify Pages prefix behavior`. Review staged content with `git diff --cached`. Keep actual author dates and preserve provenance records. Capture the original before a visual edit. Document the observable behavior, the exact file or selector, the verification command and any known limit.

## Submit for review

Use the template to describe the issue, the affected viewport and the evidence. For text updates, check internal links. For visual work include before and after captures when rights allow sharing them. For deployable changes confirm the artifact contents. Report failures openly and use [Security](SECURITY.md) for private vulnerability reports.
