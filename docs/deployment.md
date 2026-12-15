# Deploying Flexora on GitHub Pages

- [Starting state](#starting-state)
- [Configure the repository](#configure-the-repository)
- [Validate and deploy](#validate-and-deploy)
- [Check the published site](#check-the-published-site)
- [Recover from a failed deployment](#recover-from-a-failed-deployment)

## Starting state

This workspace targets `brajesh31-dev/Flexora` on `main`. The deployed public URL is [Flexora on GitHub Pages](https://brajesh31-dev.github.io/Flexora/). The imported code, images and derived screenshots require public redistribution clearance. The existing deployment is scoped to the maintainer’s authorization recorded in [NOTICE.md](../NOTICE.md). Check new or replaced materials against that notice before pushing them publicly; purely documentary edits do not renew or extend permission.

## Configure the repository

Use these settings when rebuilding or auditing the existing configuration. Do not change a working deployment for a documentation-only edit:

1. In repository settings, set the description to **Mobile-first responsive web design study in HTML, CSS and SCSS**.
2. Set the website URL to the target Pages URL and use topics such as `responsive-design`, `responsive-website`, `web-development`, `frontend-development`, `mobile-first`, `html`, `css`, `scss`, `flexora`, `brajesh31` and `brajesh31-dev`.
3. Upload [the 1200×630 social image](../brand/social.png) under the repository's social preview setting.
4. Under **Settings → Pages**, choose **GitHub Actions** as the source.
5. Under **Settings → Secrets and variables → Actions → Variables**, set `PAGES_PUBLICATION_CLEARED` to `true` only after review.
6. Push the authorized commits to `main`, or dispatch the deployment workflow after the branch already exists.

[GitHub Pages custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Validate and deploy

```mermaid
flowchart LR
    Commit["Authorized main commit"] --> Checks["Validate paths and stage .pages"]
    Checks --> Upload["Upload Pages artifact"]
    Upload --> Deploy["Deploy to github-pages environment"]
    Deploy --> Health["Check homepage and assets over HTTPS"]
```

The stage command copies 14 explicitly named files without a Jekyll or Sass rebuild. Repository text, screenshots, Git data and scripts are outside the artifact. The deployment job has Pages write and OIDC token permissions. The artifact job reads repository contents.

## Check the published site

- Confirm the homepage fetches over HTTPS at the project prefix.
- Compare the deployed title, canonical and visible footer with the expected commit.
- Fetch CSS, the four images, favicon, sitemap and social card. The workflow checks asset responses and the homepage title.
- Verify a nonexistent URL returns the custom 404 under the project prefix and that its home link resolves.
- Inspect narrow, tablet and desktop layouts against [the browser matrix](testing.md).
- Check screenshot and license availability in the repository independently from site deployment.

## Recover from a failed deployment

Read the failed run, identify the exact stage and preserve the run URL. For staging failures, check the allowlist and exact casing. For permission errors, verify the source setting, environment policy and clearance variable. If affected by a bad source change, revert the identified change on main after reviewing the worktree, then redeploy and verify the resulting response. Keep main history intact.
