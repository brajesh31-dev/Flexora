# GitHub Actions and README automation

- [Workflow triggers](#workflow-triggers)
- [Permissions](#permissions)
- [README update graph](#readme-update-graph)
- [Failure and recovery](#failure-and-recovery)

## Workflow triggers

| Workflow | Triggers | Output |
| --- | --- | --- |
| [Validate Flexora](../.github/workflows/ci.yml) | Main pushes, pull requests and manual dispatch | Static files, metadata, docs and Chromium checks |
| [Deploy Pages](../.github/workflows/deploy-pages.yml) | Relevant main pushes and manual dispatch | Validated Pages artifact, deployment URL and HTTP smoke test |
| [Refresh README status](../.github/workflows/readme-update.yml) | Daily at `03:30` and `15:30` UTC, plus manual dispatch | README status block, with a commit only for a changed block |

The cron expressions are `30 3 * * *` and `30 15 * * *`, which correspond to 09:00 and 21:00 IST. Scheduled jobs target the default branch. GitHub can delay schedules, and inactivity can disable scheduled workflows in public repositories. [GitHub Actions schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## Permissions

CI checks out with read-only contents and without persisted credentials. The Pages workflow grants write permission and OIDC only to the deploy job. The README job needs contents write for a commit, actions read for CI status and deployments read for environment history. Its built-in token suppresses normal push-triggered recursion. GitHub action references pin commit SHAs and Dependabot tracks their ecosystem.

## README update graph

```mermaid
flowchart TD
    Event["Schedule or manual dispatch"] --> Query["Read repository, CI and deployment state"]
    Query --> Docs["Count technical Markdown guides"]
    Docs --> Replace["Replace the marked README block"]
    Replace --> Changed{"README diff?"}
    Changed -->|No| Done["Exit without a commit"]
    Changed -->|Yes| Push["Commit README and push to main"]
```

The updater displays stars, forks, documentation count, the latest completed CI conclusion and the latest recorded Pages deployment status. It has no generated timestamp. API failure aborts before writing, missing records use explicit statuses and malformed marker boundaries fail validation.

## Failure and recovery

If GitHub rejects the bot's push because main advanced, dispatch again to regenerate from current metadata. If the bot is disallowed from direct pushes by repository policy, keep that policy and inspect the automation's authorized path. If the CI or Pages API returns a permissions error, check the workflow token scope before altering it. For new action versions, review the resolved commit and run the validation workflow.

## Maintain the validation surface

For a pinned checkout update, verify static staging and the full Chromium matrix on the proposed head. Pages and README statistics are separate jobs; a change to CI alone cannot demonstrate a deployment. Keep site changes independent from the bot-written README status block. A published result should identify which source commit passed and which runtime files were actually served.
