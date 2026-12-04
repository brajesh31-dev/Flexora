# Flexora security policy

## Scope

The deployed application is a static document. It has no login, server-side input handling, database, form submissions or runtime JavaScript. The main security surfaces are hosted static responses, repository write access, Actions permissions and tool dependencies.

| Surface | Current handling |
| --- | --- |
| Browser dependencies | Styles and images are same-site. No external script or font CDN. |
| External destinations | Maintainer links use HTTPS and navigate explicitly when activated. |
| Actions | Pinned action revisions, job-specific permissions and separated staging and deployment. |
| Developer tooling | CI tools are development-only. Review package disclosures and action updates before adoption. |
| Secrets | The site needs none. The README workflow uses an ephemeral Actions token. |

GitHub Pages controls platform response headers. The site repository does not configure server-side headers. A link destination can change independently of Flexora.

## Reporting privately

Use GitHub private vulnerability reporting if available on the [Flexora security page](https://github.com/brajesh31-dev/Flexora/security). If unavailable, request a private channel using the official [maintainer profile](https://github.com/brajesh31-dev). Keep credentials and potentially sensitive reproductions out of public issues. Report the affected commit or URL, relevant file, observed impact, and enough verified detail to reproduce safely. Maintainership details are listed in [Maintainers](MAINTAINERS.md).

Ordinary HTML or layout defects belong in [Support](SUPPORT.md). For a suspected workflow issue, specify the job and permissions involved without sharing token values.
