# Troubleshooting Flexora

- [Start with the response](#start-with-the-response)
- [Responsive and visual issues](#responsive-and-visual-issues)
- [Pages and Actions issues](#pages-and-actions-issues)
- [Collect evidence](#collect-evidence)

## Start with the response

Reload with DevTools open, disable the browser cache during the test and inspect the first failed request. Compare a direct file preview with the HTTP artifact preview in [Installation](INSTALLATION.md).

| Symptom | Likely explanation | Check |
| --- | --- | --- |
| Bare HTML | Stylesheet missing or responding as HTML | Inspect URL, status, Content-Type and response body for `style.css`. |
| Single broken image | Case mismatch, move or omission from artifact | Compare the HTML path with the exact disk spelling and run the static check. |
| Sass edit has no effect | Browser uses the compiled stylesheet | Inspect `style.css` and compare its declarations with `style.scss`. |
| Styles pane shows stale rules | Cached CSS or wrong server directory | Reload with cache disabled and inspect the response text. |
| Local 404 home link misses root | Preview server uses a different prefix | Open the homepage at its local root, or serve a directory with a Flexora subdirectory for a prefix test. |

## Responsive and visual issues

- For an unexpected column, inspect `innerWidth` and the media query result, then test at 1019 and 1020 px.
- For a vertical separator between values, check the nested divider selector in computed styles.
- For overflow, record the viewport and document scroll width. Look for a long copy string, growing image, or unexpected flex-item minimum size.
- For different line breaks across platforms, record the font used in the Fonts or Computed pane and the zoom level. Flexora uses an OS-dependent font stack.
- For an apparently unresponsive **Our Service** button, see [FAQ](FAQ.md). The original demonstration button has no destination.

## Pages and Actions issues

| Signal | Diagnostic action |
| --- | --- |
| Pages job skipped | Check whether the branch is `main` and the clearance variable is set after documented authorization. |
| Configure Pages action fails | Check the repository's Pages source setting and the Actions log. |
| Static checker rejects staging | Inspect `.pages` for stale or unexpected files. Re-stage in a clean checkout or clear only the generated directory. |
| Packaged deployment succeeds but site is stale | Compare the deployment run SHA and the actual public response. Confirm that the Pages URL is the project URL. |
| README workflow is a no-op | Compare the current marked block against live repository metrics and status. |
| README push rejects a newer remote head | Re-run against current main. Keep the remote history and let the updater recompute. |

## Collect evidence

Record the commit, URL, browser and OS, viewport in CSS pixels, expected outcome and observed outcome. Attach a screenshot when layout is involved. Remove personal and credential data from network captures. For failed Actions, provide the run link and failed step. See [Support](SUPPORT.md) and [Deployment](docs/deployment.md).
