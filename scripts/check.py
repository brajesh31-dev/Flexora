"""Validate Flexora and optionally stage its explicit Pages artifact."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import re
import shutil
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = "https://brajesh31-dev.github.io/Flexora/"
PUBLIC_FILES = (
    "index.html", "404.html", "style.css", "style.css.map", "style.scss",
    "shape.png", "target.png", "wedding-ring.png", "gMa1QTwfTREWorQeS8C1FpL4t8.webp",
    "robots.txt", "sitemap.xml", "humans.txt", "brand/logo.svg", "brand/social.png",
)
LINKS = re.compile(r"!?\[[^\]\n]+\]\(([^\s)]+)\)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact_file(directory, relative):
    for part in PurePosixPath(relative).parts:
        if part == "..":
            directory = directory.parent
        else:
            require(directory.is_dir() and part in {child.name for child in directory.iterdir()},
                    f"Missing path or incorrect letter case: {directory / part}")
            directory = directory / part
    return directory


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.metadata = {}
        self.link_relations = {}
        self.references = []
        self.ids = set()
        self.images = []
        self.structured_data = []
        self.in_structured_data = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta":
            self.metadata[attrs.get("name") or attrs.get("property")] = attrs.get("content")
        if tag == "link":
            self.link_relations[attrs["rel"]] = attrs["href"]
        if tag == "img":
            require("alt" in attrs, f"Missing alt attribute: {attrs.get('src')}")
            self.images.append(attrs["src"])
        self.in_structured_data |= tag == "script" and attrs.get("type") == "application/ld+json"
        self.references.extend(attrs[key] for key in ("href", "src") if key in attrs)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_structured_data = False

    def handle_data(self, data):
        if self.in_structured_data:
            self.structured_data.append(json.loads(data))


def validate_site():
    for path in PUBLIC_FILES:
        require(exact_file(ROOT, path).is_file(), f"Expected a deployable file: {path}")
    page = Page(ROOT / "index.html")
    error_page = Page(ROOT / "404.html")
    for document in (page, error_page):
        for reference in document.references:
            url = urlsplit(reference)
            if url.scheme:
                require(url.scheme == "https", f"Non-HTTPS reference: {reference}")
            elif url.path.startswith("/"):
                require(url.path == "/Flexora/", f"Unexpected root-relative path: {reference}")
            elif url.path:
                exact_file(ROOT, url.path)
            elif url.fragment:
                require(url.fragment in document.ids, f"Missing fragment target: {reference}")
    require(len(page.images) == 4, "Expected four original images")
    require(page.link_relations["canonical"] == CANONICAL, "Canonical URL mismatch")
    require(page.metadata["og:url"] == CANONICAL, "Open Graph URL mismatch")
    require(page.metadata["og:image"] == CANONICAL + "brand/social.png", "Social card URL mismatch")
    for key in ("description", "author", "viewport", "twitter:card", "og:title", "og:description"):
        require(page.metadata.get(key), f"Missing metadata: {key}")
    graph = {node["@type"]: node for node in page.structured_data[0]["@graph"]}
    require(graph["WebSite"]["url"] == CANONICAL, "Structured website URL mismatch")
    require(graph["SoftwareSourceCode"]["maintainer"]["@id"] == graph["Person"]["@id"],
            "Structured maintainer reference mismatch")
    require(set(graph["Person"]["alternateName"]) == {"brajesh31", "brajesh31-dev"},
            "Missing maintainer alias")
    require(error_page.metadata["robots"] == "noindex", "404 page should be excluded from indexing")
    sitemap = ElementTree.parse(ROOT / "sitemap.xml")
    require([loc.text for loc in sitemap.findall(".//{*}loc")] == [CANONICAL], "Unexpected sitemap locations")
    require(f"Sitemap: {CANONICAL}sitemap.xml" in (ROOT / "robots.txt").read_text(),
            "Robots sitemap directive mismatch")
    require((ROOT / "style.css").read_text().count("@media") == 1, "Check the breakpoint documentation")
    require("@media (min-width: 1020px)" in (ROOT / "style.css").read_text(), "Breakpoint mismatch")
    for path in (ROOT / "brand").glob("*.svg"):
        ElementTree.parse(path)


def anchors(path):
    headings = re.findall(r"^#{1,6}\s+(.+?)\s*$", path.read_text(encoding="utf-8"), re.M)
    return {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}


def validate_docs():
    documents = sorted(ROOT.glob("*.md")) + sorted((ROOT / "docs").rglob("*.md"))
    for path in documents:
        contents = path.read_text(encoding="utf-8")
        require(contents.startswith(("# ", "<")), f"Missing opening heading: {path}")
        require(len(re.findall(r"^```", contents, re.M)) % 2 == 0, f"Unclosed fence: {path}")
        for link in LINKS.findall(contents):
            split = urlsplit(link)
            if split.scheme or split.netloc:
                continue
            target = exact_file(path.parent, unquote(split.path)) if split.path else path
            if split.fragment and target.suffix == ".md":
                require(unquote(split.fragment) in anchors(target), f"Missing heading: {path.name} → {link}")
    return len(documents)


def verify_baseline(directory):
    records = json.loads((directory / "SHA256.json").read_text(encoding="utf-8-sig"))
    for record in records:
        name = record["File"]
        original = (directory / name).read_bytes()
        require(hashlib.sha256(original).hexdigest() == record["Hash"].lower(), f"Baseline copy corrupted: {name}")
        if Path(name).suffix in {".png", ".webp"}:
            require((ROOT / name).read_bytes() == original, f"Original source changed: {name}")
    old_main = (directory / "index.html").read_text(encoding="utf-8").split("<main>", 1)[1].split("</main>", 1)[0]
    new_main = (ROOT / "index.html").read_text(encoding="utf-8").split("<main>", 1)[1].split("</main>", 1)[0]
    require(old_main.count("<section") == new_main.count("<section"), "Original section count changed")


def stage(directory):
    require(directory.resolve() == ROOT / ".pages", "The only staging location is the repository .pages directory")
    for path in PUBLIC_FILES:
        target = directory / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, target)
    staged = {entry.relative_to(directory).as_posix() for entry in directory.rglob("*") if entry.is_file()}
    require(staged == set(PUBLIC_FILES), "Unexpected files in .pages. Inspect and clean the staging directory.")
    print(f"Staged {len(staged)} public files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=Path)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    validate_site()
    print(f"Validated site references, SEO and {validate_docs()} Markdown files.")
    if args.baseline:
        verify_baseline(args.baseline)
        print("Verified the baseline archive, original section count and four unchanged source images.")
    if args.stage:
        stage(args.stage.resolve())
