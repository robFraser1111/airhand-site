#!/usr/bin/env python3
"""One check for this static site: every local href/src in the HTML files points at a file in the repo.
External links are covered by the link-check workflow (lychee) when hosted CI runs."""
import pathlib, re, sys, urllib.parse
root = pathlib.Path(__file__).resolve().parent.parent
bad, count = [], 0
for page in sorted(root.rglob("*.html")):
    if ".git" in page.parts or "node_modules" in page.parts:
        continue
    html = page.read_text(encoding="utf-8", errors="ignore")
    for ref in re.findall(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', html):
        if re.match(r"^(https?:|mailto:|tel:|data:|javascript:|#|//)", ref):
            continue
        count += 1
        path = urllib.parse.unquote(ref.split("#")[0].split("?")[0])
        if not path:
            continue
        target = (root / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            bad.append(f"{page.relative_to(root)}: {ref}")
print(f"check: {count} local links/assets checked in {len(list(root.rglob('*.html')))} HTML files")
if bad:
    print("check: FAILED, missing targets:\n  " + "\n  ".join(bad))
    sys.exit(1)
print("check: PASSED")
