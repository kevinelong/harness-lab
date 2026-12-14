# Every link the dashboard renders points at a file that exists

Row `the-dashboard-links-resolve`, 2026-12-04. Branch `plan/the-dashboard-links-resolve`.

## What changed

`tools/check-dashboard-links.py` (new): reads the generated page, resolves every `href`/`src` that is a local file
claim (`file:///` URL or relative path, percent-decoded, fragment/query dropped), and fails naming each link whose
target does not exist. `http(s)`, `mailto`, `javascript`, `data` and `tel` links are not file claims and are skipped.

The gate also plants one dead link in a temporary copy beside the page - same directory, so relative links resolve
identically - and requires its own check to report it. `--seed` runs only that half and exits 1, which is how the
failure path is demonstrated without touching the real page. Default mode runs both halves in one process and exits 0
only if the real page is clean *and* the planted link was caught.

Why a gate rather than a fix to the generator: `tools/worker-dashboard.ps1` already tests each path before emitting a
link, but the page is a snapshot. A project file renamed or deleted after generation leaves a link that renders exactly
like a live one until clicked, and nothing in the repository reads `dashboard.html` (`docs/DASHBOARD.md`). `dashboard.html`
is generated and git-ignored, so the durable artifact is the check that runs against it, not the page.

## Evidence

Generated the page with the repository's own tool, into this worktree (2.3 s, 11 projects discovered):

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/worker-dashboard.ps1 \
    -Out "C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/dashboard.html"
dashboard: C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/dashboard.html (11 projects, 9996 bytes)
```

Acceptance, clean page plus the self-test in the same run:

```
$ python tools/check-dashboard-links.py
dashboard-links: 23 local link(s) in C:\Users\kevin\harness-lab-work\the-dashboard-links-resolve\dashboard.html
dashboard-links: ok
dashboard-links: self-test planted file:///C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md among 24 local link(s): rejected
rc=0
```

Seeded dead link, exiting 1:

```
$ python tools/check-dashboard-links.py --seed
dashboard-links: 24 local link(s) in C:\Users\kevin\harness-lab-work\the-dashboard-links-resolve\.check-dashboard-links.ro73jg1n.html
  DEAD file:///C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md -> C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md
dashboard-links: seeded dead link detected
rc=1
```

No temporary copy was left behind (`ls -a | grep check-dashboard` returned nothing).

Relative-link resolution, fragment stripping and the non-file skip, on a throwaway page
(`ok.md`, `missing.md#x`, `https://example.invalid/x`): 2 local links, the fragment resolved to `missing.md` and
reported dead, the https link skipped, `rc=1`.

Document gate:

```
$ python tools/check-docs.py --root .
check-docs: 108 markdown file(s) under C:\Users\kevin\harness-lab-work\the-dashboard-links-resolve
check-docs: ok
rc=0
```

## Limitation

The checker fails ("no dashboard at …") when the page has not been generated; it does not generate one itself, because
a gate that manufactures the thing it checks could pass a page the generator no longer would. Generation is the one
documented command above, and `docs/DASHBOARD.md` already names it.

## Re-verified and tightened, 2026-12-13

The first landing merged as `7696a27`; the row was dispatched again at 20:58, so this turn re-ran the acceptance against
a freshly generated page and probed link forms the original regex mishandled. Two were real defects, both fixed in
`tools/check-dashboard-links.py`:

- **Scheme-relative links were reported dead.** `href="//example.invalid/x"` is an http(s) reference; the gate joined it
  to the page directory and named it DEAD (measured: `DEAD //example.invalid/x -> \\example.invalid\x`, rc=1). `//` now
  returns "not a file claim", as the docstring already promised for http(s).
- **Unquoted attribute values were never read.** `<a href=missing-unquoted.md>` is followed by every browser, but the
  quoted-only regex did not match it, so a dead link in that form passed. The regex now accepts `"…"`, `'…'` and bare
  values, and requires the attribute name not be a suffix of another (`data-href` is not a link).

Both halves of the acceptance on the same generated page (regenerated with `tools/worker-dashboard.ps1`, 11 projects,
13777 bytes, 2.5 s):

```
$ python tools/check-dashboard-links.py
dashboard-links: 32 local link(s) in C:\Users\kevin\harness-lab-work\the-dashboard-links-resolve\dashboard.html
dashboard-links: ok
dashboard-links: self-test planted file:///C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md among 33 local link(s): rejected
rc=0

$ python tools/check-dashboard-links.py --seed
dashboard-links: 33 local link(s) in ...\.check-dashboard-links.u1ikmo2p.html
  DEAD file:///C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md -> C:/Users/kevin/harness-lab-work/the-dashboard-links-resolve/__seeded-dead-link__.md
dashboard-links: seeded dead link detected
rc=1
```

The new forms, on a throwaway page (`//example.invalid/x`, `href=missing-unquoted.md`, `href="live.md"`,
`data-href="not-a-link.md"`): 2 local links, the unquoted dead one named DEAD, the scheme-relative and `data-href`
values skipped, rc=1. A second page with `'gone.md'`, `src="gone.png#f"` and `FILE:///…/na.md`: 3 local links, all
three named DEAD (single quotes, fragment stripped, scheme case-insensitive), rc=1.

Document gate after the edits:

```
$ python tools/check-docs.py --root .
check-docs: 168 markdown file(s) under C:\Users\kevin\harness-lab-work\the-dashboard-links-resolve
check-docs: ok
rc=0
```

No temporary copy left behind. The page itself is unchanged and still carries 32 local links, all live.
