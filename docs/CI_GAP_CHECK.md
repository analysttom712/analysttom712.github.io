# CI gap check: portfolio vs Tallis and Total Rewards (2026-12-05)

Slice 1 of the Case Studies work. Compares this repo's checks with
`tallis` and `total-rewards-analytics` and lists only what is missing here.
Nothing is built in this slice.

**Decision (Thomas, 2026-12-05): all five gaps approved for building**, in the order below.

**Status:** gaps 1 and 2 built in PR #26 (slice 1a). Gap 3 built in PR #27 (slice 1b). Gaps 4 + 5 built in slice 1c (`publish.yml` gate, action bumps, this PR). All five gaps closed once it merges.

## Already at parity (no change)
| Check | Portfolio | Tallis | Total Rewards |
|---|---|---|---|
| Pre-commit public scan, fails closed | `.githooks/pre-commit` | yes | yes |
| CI scan of what the PR adds, blocklist from `SCAN_BLOCKLIST`, fails closed | `site-checks` | yes | yes |
| `scripts/public_scan.py` | same as Total Rewards (only the "copied from" header differs) | own (Node) | source |
| Main ruleset: PR required, required check, no force push, no delete | yes, and stricter: up-to-date branch and resolved threads required | yes | yes |
| Repo-specific build checks | render + internal link and anchor check + no `_site/docs` | lint, types, tests, smoke | lint, tests |

## Gaps, ranked by value per hour

| # | Gap | Where the pattern comes from | Recommendation | Size |
|---|---|---|---|---|
| 1 | **Built (#26):** `.github/pull_request_template.md` + `scripts/check_pr_body.py`. **Claim beyond proof is not tool-enforced.** It recurred in 7 slices (LOOP_LOG); the fix today is wording ("list each claim before the PR"). | New (neither repo has it) | **Do it.** Add `.github/pull_request_template.md` with a claim-to-proof table (claim · page · proof line or artifact) plus the standing checks (front-matter `description` re-read, unslop pass, `_site` check). Add a `site-checks` step that reads the PR body and fails if the table is missing, has no rows, or has an unticked box. Trigger on `edited` too, so fixing the body re-runs it. | S |
| 2 | **Built (#26):** `scripts/published_paths.txt` + `scripts/check_published.py`. **Unexpected published pages only partly checked.** CI blocks `_site/docs` only; the LOOP_LOG lesson (#5) is "check `_site/` for any unexpected page." | Lesson from this repo | **Do it.** Keep a committed allowlist of published top-level paths; a `site-checks` step fails on anything in `_site/` not on it. A new page then needs a one-line allowlist change in the same PR, which makes it visible in review. | S |
| 3 | **Built (slice 1b):** `.claude/settings.json` deny list, plus `.scan-blocklist.local.txt` read/edit denied. **Claude Code guardrails are not in the repo.** Total Rewards has `.claude/settings.json` denying `gh pr merge`, push to `main`, force push, `--no-verify`, `reset --hard`, `git clean`, `branch -D`, and reading `.env`/`~/.aws`. Here those rules exist only as wording in AGENTS.md ("You never push to main", "I merge"). | Total Rewards | **Do it.** Copy the deny list into this repo's `.claude/settings.json`. Skip its Python hooks: the git pre-commit hook already runs the scan and there is no Python code to lint or test. | XS |
| 4 | **Built (slice 1c):** scan, internal-docs, allowlist and link checks in `publish.yml` before upload. **No scan or link check on push to `main`.** Tallis and Total Rewards also run their checks on push to `main`; here `publish.yml` renders and deploys with no check. The ruleset blocks direct pushes, so this is a backstop only. | Tallis, Total Rewards | **Do it, low priority.** Run the scan (vs. the pushed range) and the link check in `publish.yml` before the upload step, so a bad merge never deploys. | S |
| 5 | **Built (slice 1c):** `checkout@v7`, `setup-python@v7` in both workflows. **Older action versions.** `checkout@v4`, `setup-python@v5` here; the other repos use `@v7`. | Tallis, Total Rewards | **Optional.** Bump in the same PR as #4. | XS |

## Considered and not recommended
- **Automated unslop check** ("X, not Y" count, closing maxims): too much judgment for a regex; false positives would train people to ignore the check. Keep it as a PR-template checkbox (#1).
- **`/standup` and `/wrap` commands, BOARD.md:** AGENTS.md makes GitHub Issues the board here, so a second board would be duplicate state. A `/wrap` that adds the LOOP_LOG row is a possible later slice; parked.
- **BMAD:** not compared. No notes on where it lives; waiting on Thomas.

## Suggested build order
One PR for #1 + #2 (both `site-checks` steps, shared test PR), then #3, then #4 + #5.
#3 touches Claude settings, so it is **needs-me** to approve; the rest are AFK, then QA.
