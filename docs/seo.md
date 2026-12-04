# Search and sharing metadata

- [Metadata inventory](#metadata-inventory)
- [Project-site robots behavior](#project-site-robots-behavior)
- [Google Search Console](#google-search-console)
- [Bing Webmaster Tools](#bing-webmaster-tools)
- [Verification](#verification)

## Metadata inventory

| Signal | Current location | Expected value |
| --- | --- | --- |
| Page title | `index.html` head | Flexora and the responsive web design study |
| HTML description | `meta[name=description]` | Short description of the page and maintainer |
| Canonical and Open Graph URL | HTML head | The Pages project URL with trailing slash |
| Open Graph image | HTML head | Absolute HTTPS URL to the raster preview |
| X card | HTML head | Summary card with a large image |
| Person | JSON-LD graph | Brajesh Kumar, aliases and selected self-published profile links |
| Website and source | JSON-LD graph | Website URL, source repository and maintainer reference |
| Sitemap | `sitemap.xml` | One preferred homepage location |
| Custom 404 | `404.html` | `noindex` and a link to the homepage |

The original creative-studio page content remains visible. The page identifies the project in the footer and maintains the HTML language and mobile viewport metadata. Structured data describes maintenance without asserting authorship of the imported work.

## Project-site robots behavior

The generated `robots.txt` is served under the project path. Crawlers look for a host's robots policy at the origin root, so the project-path copy cannot set policy for `brajesh31-dev.github.io`. Verify the host policy and submit the sitemap directly through webmaster tools. The sitemap and canonical remain under the Flexora prefix. [Google robots documentation](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## Google Search Console

1. After publication, open the homepage and sitemap over HTTPS and confirm their paths and responses.
2. Add a URL-prefix property for the canonical Flexora project URL in Search Console.
3. Use an available verification method supported by the property. If it requires an HTML file, add the actual account-issued file to the deploy staging allowlist and verify the deployed response. Keep account credentials outside the repository.
4. Submit the project sitemap and inspect the canonical homepage URL.
5. Check the reported indexed URL and crawl status after Search Console processes the request. Submission cannot guarantee indexing.

[Google Search Console](https://search.google.com/search-console) · [Google sitemap guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

## Bing Webmaster Tools

Add the published project site or import the verified Search Console property if supported for the account. Complete the verification shown in Bing, submit the same sitemap and use URL inspection to see the crawler-facing response. Record verification as completed only when the maintainer account shows that state. [Bing Webmaster Tools](https://www.bing.com/webmasters/about)

## Verification

Run `python3 scripts/check.py` before publication. After deployment, fetch the HTML, sitemap and social PNG from the canonical URL, check the response content and inspect the JSON-LD using a structured-data validator. Search engines can choose a different canonical or snippet. Record actual status in the repository issue or deployment log.
