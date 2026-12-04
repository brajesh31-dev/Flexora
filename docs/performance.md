# Loading and performance

The baseline is a static HTML page, one linked stylesheet and four in-page images. The favicon is local. The social PNG is consumed by preview crawlers through metadata. The HTML contains JSON-LD but executes no application script.

## Asset behavior

| Resource | How it is used | Measure |
| --- | --- | --- |
| Hero WebP | Main visual above the values section | Transfer size, decode timing and rendered dimensions |
| Three PNGs | Decorative values illustrations | Transfer size and delivery without errors |
| CSS | Controls layout before painting | Request timing and exact local path |
| System fonts | Use installed font faces | Check computed fonts and wrapping on the tested OS |
| Social card | External preview image | Confirm 1200×630 pixels and an HTTPS response after publish |

## Repeatable measurement

1. Run the [artifact preview](../INSTALLATION.md#preview-the-deployment-artifact).
2. In DevTools Network, turn off cache and reload at the same viewport.
3. Record server URL, device profile, throttling, requests and transfer size.
4. In a Performance recording, locate the hero image on the rendering timeline.
5. Repeat with the same browser and conditions after an approved asset change.
6. Record distributions or repeat observations before treating a single load as representative.

The original hero has no explicit intrinsic dimension attributes in HTML. If a later visual fix adds them, verify the exact aspect ratio and compare screenshots. Keep the original image until a candidate meets both permission and visual-fidelity requirements. See [Asset provenance](../THIRD_PARTY_LICENSES.md).
