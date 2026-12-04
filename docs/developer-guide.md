# Developer guide and maintenance

- [Set up the workspace](#set-up-the-workspace)
- [Choose the smallest edit](#choose-the-smallest-edit)
- [Validate and commit](#validate-and-commit)
- [Maintain the project](#maintain-the-project)

## Set up the workspace

Open the repository in VS Code and follow [Installation](../INSTALLATION.md). Use responsive mode before writing CSS. Establish a baseline at 375, 768 and 1440 px, plus both sides of the breakpoint when a layout change is contemplated.

## Choose the smallest edit

| Proposed change | Source | Follow-through |
| --- | --- | --- |
| Update maintainer details | Footer, HTML metadata, README and human-readable maintainer records | Verify the detail from an official profile and check all affected URLs. |
| Adjust page metadata | `index.html` | Validate JSON-LD and confirm the social image exists in the artifact. |
| Change a Sass declaration | `style.scss` | Generate and review `style.css` and its map, then check responsive behavior. |
| Add an authorized asset | Confirm and record source and permissions first | Use exact case, choose appropriate alt text and add the asset to the staging allowlist. |
| Update docs | Relevant topic file | Follow existing heading patterns, use relative links and state what was actually tested. |

The SCSS and generated CSS each remain meaningful. An edit to the output alone can be overwritten by the next compile. The repository snapshot does not establish the original Sass command. A candidate command for a deliberate future compiler migration is `npx sass --style=expanded style.scss style.css`; compare formatting, output declarations, source-map behavior and existing prefixes first.

## Validate and commit

1. Read the diff for unrelated formatting or generated changes.
2. Run `python3 scripts/check.py --stage .pages`.
3. Inspect the live preview and apply the [testing matrix](testing.md) relevant to the change.
4. Review links, copy and alt text for accuracy.
5. Stage only the intended file and write a meaningful conventional commit. Repeat for each changed file when following this repository's one-file commit convention.

## Maintain the project

```mermaid
flowchart LR
    Issue["Reproduce and record evidence"] --> Source["Locate the smallest source change"]
    Source --> Review["Check provenance and rendered behavior"]
    Review --> Verify["Run static and browser verification"]
    Verify --> Record["Update relevant technical guidance"]
    Record --> Publish["Publish after authorization"]
```

Review GitHub Actions update proposals with their upstream release notes. Keep tooling dependencies out of the shipped artifact. Revisit the known limitations when the project adds real functionality or targets new browsers. Tag no release as part of the GitHub Pages process.
