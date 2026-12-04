# Running Flexora locally

- [Prerequisites](#prerequisites)
- [Open without a server](#open-without-a-server)
- [Serve over HTTP](#serve-over-http)
- [Preview the deployment artifact](#preview-the-deployment-artifact)
- [Verify the result](#verify-the-result)

## Prerequisites

Keep `index.html`, `style.css`, `brand/` and the four root images in their original relative locations. A current graphical browser is enough for the direct preview. Python 3 is required for the HTTP server and static checks. Node is used for optional automated browser and lint checks.

## Open without a server

Open [index.html](index.html) from your file manager or drag it into a browser tab. The hero image should appear between the main heading and the values section. If the browser blocks some local developer-tool requests, use the HTTP preview.

## Serve over HTTP

In PowerShell, use the Python launcher if installed.

```powershell
py -3 -m http.server 8080 --bind 127.0.0.1
```

On macOS or Linux, use the Python 3 executable from your PATH.

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

Keep the terminal open and visit [http://127.0.0.1:8080/](http://127.0.0.1:8080/). Stop the server with Ctrl+C. If the address is in use, choose another local port and update the URL. If Windows launches the Store instead of printing a Python version, use the full path to an installed `python.exe` or install Python from [Python.org](https://www.python.org/downloads/).

## Preview the deployment artifact

```sh
python3 scripts/check.py --stage .pages
python3 -m http.server 8080 --bind 127.0.0.1 --directory .pages
```

The artifact contains the homepage and assets. The standard Python server has its own 404 response. To see the custom page locally, open `/404.html` directly. The home link uses the intended GitHub Pages project prefix.

## Verify the result

1. Confirm that the browser tab title includes Flexora.
2. Check the Network panel for `style.css` and all four image responses.
3. Inspect the values section at 375 px and 1440 px.
4. Compare 1019 and 1020 px to identify the exact transition.
5. Follow a maintainer link from the footer.

Use [Troubleshooting](TROUBLESHOOTING.md) for failures and [Testing](docs/testing.md) for broader coverage.
