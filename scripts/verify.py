"""Check static links, anchors and file budgets without dependencies."""

import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "visualization"
BUDGETS = {".html": 24 * 1024, ".css": 12 * 1024, ".js": 4 * 1024}


class Page(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value and key in {"href", "src"}:
                self.links.append(value)
            if value and key == "id":
                self.anchors.add(value)


def main():
    errors = []
    files = sorted(path for path in SITE.rglob("*") if path.is_file())
    for suffix, limit in BUDGETS.items():
        matched = [path for path in files if path.suffix == suffix]
        if not matched:
            errors.append(f"Missing {suffix} files")
            continue
        for path in matched:
            size = path.stat().st_size
            if size > limit:
                errors.append(f"{path.name}: {size} bytes exceeds {limit}")
        print(f"{suffix}: {len(matched)} files, max {max(p.stat().st_size for p in matched)} bytes")

    if not (SITE / "index.html").is_file():
        errors.append("Missing index.html")

    docs = [ROOT / "README.md", *sorted((ROOT / "wiki").glob("*.md"))]
    for path in [*docs, *(file for file in files if file.suffix == ".html")]:
        content = path.read_text(encoding="utf-8")
        links = Page(content).links
        if path.suffix == ".md":
            links.extend(re.findall(r"\]\(([^\s)]+)\)", content))

        boundary = SITE if path.suffix == ".html" else ROOT
        for link in links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not target.is_relative_to(boundary) or not target.is_file():
                errors.append(f"{path.name}: broken link {link}")
            elif parts.fragment:
                anchors = Page(target.read_text(encoding="utf-8")).anchors
                if unquote(parts.fragment) not in anchors:
                    errors.append(f"{path.name}: unknown anchor {link}")

    if errors:
        raise SystemExit("\n".join(errors))
    print("Local links, anchors and file budgets OK")


if __name__ == "__main__":
    main()
