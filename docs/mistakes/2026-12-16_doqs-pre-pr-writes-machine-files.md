<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-16 — `doqs.sh pre-pr` wrote machine-repository files into qolab

## What happened

Before a pull request, an agent ran `bash doqs.sh pre-pr`, as the "finish work" line in `AGENTS.md` says. The command failed on the licence checks, and it had also written files that this repository must not have: a changed `LICENSE`, `LICENSES/` (hardware and software licence texts), `TRADEMARKS.md`, `docs/LICENSE`, `bom/bom.csv` and `graph/usage-graph.json`. The agent removed them before committing, because none existed before the run.

## Why it went wrong

`doqs pre-pr` treats every repository as a machine repository: it expects `okh.toml`, a bill of materials and hardware licences, and its "save" step creates them. qolab is a token-system repository. Its profile forbids DOQS machine folders unless that scope is asked for (`.agents-local/rules/repo.md`), and its `LICENSE` is a proprietary notice, not the open-hardware set. The generic `AGENTS.md` line does not know that.

## Prevention rule

In qolab, do not run `doqs.sh pre-pr` or `doqs.sh check`; they write machine files and fail on licences by design. Before a pull request, check links and anchors in the changed Markdown files and run `python3 .agents/scripts/mistakes_index.py --check`. If you ran `pre-pr` anyway, run `git status` and remove every file it created before you commit.

## Related

- `.agents-local/rules/repo.md` (no DOQS machine folders)
- `AGENTS.md`, table line "finish work before a pull request"
