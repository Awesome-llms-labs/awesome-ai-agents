# Contributing

Thanks for helping keep this list current — the agent ecosystem moves fast, and PRs are the only way this list stays honest.

## What makes a good entry

- **Notable**: a real product, framework, protocol, or benchmark with genuine usage or influence — not a weekend demo. As a rough guide, an open-source project should have a few hundred GitHub stars, or clear real-world adoption (production users, independent write-ups, a widely used integration). Brand-new, preview, or single-maintainer projects are usually better resubmitted once they have users.
- **A verified official URL**: the project's own site, docs, or repository. Links must resolve for humans (not just bots).
- **Clean links**: no tracking, referral, or campaign parameters (`utm_*`, `ref=`, `source=`, `via=`, affiliate codes). Use the same URL in `README.md` and `data/agents.json`.
- **Disclose self-submissions**: if you build, work on, or are paid to promote the project, say so in the PR description. Self-submissions are welcome, but undisclosed ones will be closed.
- **A one-line description**: what it is and why it matters, in plain language.
- **No marketing metrics**: no star counts, ARR figures, "most popular", or vendor-reported benchmark scores unless independently verifiable. If a vendor claim is worth mentioning, label it as vendor-reported.
- **A status tag when it's not plain active**: `(beta)`, `(legacy)`, `(archived)`, `(deprecated)`, `(sunsetting)`, `(maintenance)`, or `acquired by X` — with the detail logged in [docs/status-changes.md](docs/status-changes.md).

## Checklist for a PR

**One tool per PR.** Keep each PR to a single entry (or a single update), and don't reformat, re-sort, or re-escape unrelated parts of the files — it makes review slow and conflicts with other PRs.

1. Add the entry to the right section of `README.md`, keeping alphabetical-ish grouping sensible (sections are roughly ordered by prominence, not strictly alphabetical). Use the format ``- [Name](url) - `OSS` `(status)` Description.``: link, a plain dash, any tags, then a description that starts with a capital letter and ends with a period. List each tool once in the README, in its main section; extra sections go in its `categories` in `data/agents.json`. Run `npx awesome-lint` before opening the PR.
2. Add the matching object to `data/agents.json` (**both files are required** — a README-only or JSON-only PR fails CI) with fields: `id` (slug), `name`, `url`, `github` (or `null`), `license` (or `null` — never guess), `status`, `categories` (array of section slugs), `description`.
3. If the entry changes a status (deprecation, acquisition, shutdown), update `docs/status-changes.md` too.
4. Make sure CI passes: JSON validation, the README ↔ `data/agents.json` sync check (`python3 scripts/check_readme_sync.py`), and the lychee link check on the links your PR adds or changes (existing dead links don't block PRs; a weekly scan tracks them in one "Dead links report" issue).
5. Fill in the pull request template checklist.

## Updating or removing entries

Entries that shut down, get acquired, or enter maintenance mode should be **updated, not deleted** — the status log is part of the list's value. Only remove entries that were never real (dead on arrival, renamed with a redirect in place).

## License of contributions

This list is dedicated to the public domain under [CC0 1.0 Universal](LICENSE). By contributing, you agree to release your contributions under CC0 as well.
