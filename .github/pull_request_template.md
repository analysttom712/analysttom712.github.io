## What this changes

<!-- One or two lines. -->

## Claim-to-proof table

<!--
One row per claim this PR adds or changes on the site: a skill, a number,
a result, "built", "tested", "automated". Proof is the line on the same page
or the artifact (repo file, PR, screenshot, demo) that backs it.
A claim with no proof gets cut or softened before the PR.
site-checks fails if this table is missing, or has no filled row unless
"No claims added" is ticked below.
-->

| Claim | Page | Proof (line or artifact) |
|---|---|---|
| <claim> | <page> | <proof> |

## Standing checks

<!-- site-checks fails on any unticked box, except "No claims added". -->

- [ ] Front-matter `description` re-read on every changed page (and `_quarto.yml` searched when cutting a phrase)
- [ ] Unslop pass: at most one "X, not Y" per page, no closing maxim
- [ ] `_site/` checked for unexpected pages (`scripts/published_paths.txt` updated if a page was added or removed)

## No claims

<!-- Tick only if this PR adds no claims to the site (docs or CI only). Leave the table's placeholder row as is. -->

- [ ] No claims added
