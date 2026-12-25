#!/usr/bin/env python3
"""Check Jekyll Pages canonical tags against the versioned content contract."""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://service36.github.io"

class Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.head = False
        self.canonicals = []
        self.links = []
        self.og_urls = []
        self.head_json_ld = []
        self._json_parts = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "head":
            self.head = True
        if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonicals.append((self.head, attrs.get("href")))
        if self.head and tag == "meta" and attrs.get("property", "").lower() == "og:url":
            self.og_urls.append(attrs.get("content"))
        if self.head and tag == "script" and attrs.get("type") == "application/ld+json":
            self._json_parts = []
        if tag == "a":
            self.links.append(attrs.get("href"))

    def handle_data(self, data):
        if self._json_parts is not None:
            self._json_parts.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json_parts is not None:
            self.head_json_ld.append(json.loads("".join(self._json_parts)))
            self._json_parts = None
        if tag == "head":
            self.head = False


def expected_rows():
    for collection in ("cases", "notes"):
        for path in sorted((ROOT / f"_{collection}").glob("*.md")):
            raw = path.read_text(encoding="utf-8")
            match = re.match(r"^---\n(.*?)\n---(?:\n|$)", raw, re.S)
            if not match:
                raise ValueError(f"{path}: missing front matter")
            fm = match.group(1)
            if re.search(r"^canonical\s*:", fm, re.M):
                raise ValueError(f"{path}: unsupported legacy canonical key")
            values = re.findall(r"^canonical_url:\s*(.+)$", fm, re.M)
            if len(values) > 1:
                raise ValueError(f"{path}: duplicate canonical_url")
            relative = f"/{collection}/{path.stem}/"
            canonical = values[0].strip().strip('"').strip("'") if values else BASE + relative
            if values and not canonical.startswith("https://service36.ru/blog/"):
                raise ValueError(f"{path}: unexpected source {canonical}")
            if values and re.search(r"^lang:\s*[\"']?en(?:[\"']|\s|$)", fm, re.M):
                raise ValueError(f"{path}: English translation must remain self-canonical")
            yield relative, canonical, bool(values)


def verify(row, site_dir=None):
    relative, canonical, external = row
    try:
        if site_dir is None:
            request = urllib.request.Request(BASE + relative, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=30) as response:
                if response.status != 200 or response.geturl() != BASE + relative:
                    raise ValueError(f"unexpected HTTP target {response.status} {response.geturl()}")
                source = response.read().decode("utf-8")
        else:
            source = (site_dir / relative.strip("/") / "index.html").read_text(encoding="utf-8")
        tags = Tags()
        tags.feed(source)
        if tags.canonicals != [(True, canonical)]:
            raise ValueError(f"expected exactly one canonical in head: {canonical}; got {tags.canonicals}")
        if tags.og_urls != [canonical]:
            raise ValueError(f"expected matching og:url: {canonical}; got {tags.og_urls}")
        seo_objects = [obj for obj in tags.head_json_ld if isinstance(obj, dict) and "url" in obj]
        if not seo_objects or any(obj["url"] != canonical for obj in seo_objects):
            raise ValueError(f"expected matching SEO JSON-LD url: {canonical}")
        for obj in seo_objects:
            entity = obj.get("mainEntityOfPage")
            if isinstance(entity, dict) and entity.get("@id") != canonical:
                raise ValueError(f"SEO mainEntityOfPage does not match canonical: {canonical}")
        if external and canonical not in tags.links:
            raise ValueError(f"visible source link missing: {canonical}")
        return relative, None
    except Exception as exc:
        return relative, str(exc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--site-dir", type=Path)
    mode.add_argument("--live", action="store_true")
    args = parser.parse_args()
    rows = list(expected_rows())
    with ThreadPoolExecutor(max_workers=4 if args.live else 1) as pool:
        results = list(pool.map(lambda row: verify(row, args.site_dir), rows))
    failures = [(relative, reason) for relative, reason in results if reason]
    for relative, reason in failures:
        print(f"FAIL {relative}: {reason}")
    print(f"{len(rows) - len(failures)}/{len(rows)} passed; {sum(row[2] for row in rows)} cross-domain canonical targets")
    return int(bool(failures))

if __name__ == "__main__":
    sys.exit(main())
