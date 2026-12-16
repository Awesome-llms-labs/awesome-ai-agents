#!/usr/bin/env python3
"""Check that README.md entries and data/agents.json stay in sync.

Every list entry in the catalog sections of README.md (from the first
section after "Contents" up to "Guides") must have a data/agents.json
object with the same name and URL, and every agents.json object must
appear in README.md.
"""
import json
import re
import sys

README = "README.md"
DATA = "data/agents.json"
START_AFTER = "## Contents"
STOP_AT = "## Guides"
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)")


def readme_entries(path):
    entries, in_catalog, seen_contents = [], False, False
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            s = line.rstrip("\n")
            if s.startswith("## "):
                if s.startswith(START_AFTER):
                    seen_contents = True
                    in_catalog = False
                    continue
                if s.startswith(STOP_AT):
                    break
                in_catalog = seen_contents
                continue
            if in_catalog:
                m = ENTRY.match(s)
                if m:
                    entries.append((m["name"].strip(), m["url"].strip(), lineno))
    return entries


def norm(url):
    return url.rstrip("/")


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    readme = readme_entries(README)
    json_pairs = {(e["name"].strip(), norm(e["url"])) for e in data}
    readme_pairs = {(n, norm(u)) for n, u, _ in readme}
    errors = []
    for n, u, ln in readme:
        if (n, norm(u)) not in json_pairs:
            errors.append(f"README.md:{ln}: '{n}' ({u}) has no matching name+url in {DATA}")
    for e in data:
        if (e["name"].strip(), norm(e["url"])) not in readme_pairs:
            errors.append(f"{DATA}: '{e['name']}' ({e['url']}) has no matching README.md entry")
    if errors:
        print("README.md and data/agents.json are out of sync:")
        for err in errors:
            print("  - " + err)
        sys.exit(1)
    print(f"OK: {len(readme)} README entries ({len(readme_pairs)} unique) match {len(data)} agents.json entries")


if __name__ == "__main__":
    main()
