# Builder brief — Famous Last Words Before Prod Breaks (v2 rebuild, in-window)

```
WINNER PATTERN (from the live board, 2026-12-09 ~12:35 +07):
- Competition: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 — $2.00 — closes 12:30 +07 10/12/2026 — entries so far: 3 (public API, 12:35 +07)
- Type: judge (pairwise, z-ai/glm-5.3-flash, blind rounds; round-1 cutoff 20:30 +07 today)
- Top entry: unknown — blind rounds, no live ranks/scores shown
- Paid line: rank 10 = $0.03; 1st $0.62; screening line: top-500 dev board (or unrated) goes to final heat — with 3 entries so far every valid entry goes on
- Our dev interval: n/a — server grades only, no local grade for program/v1
- Title rule: two beats + counted consequence; title carries the consequence (40,000 customers → one man named Dave)
- Title (draft): "Friday 4:59 PM Deploy: 40,000 Customers Become One Man Named Dave" — carries the differentiator? yes (counted consequence + Friday 4:59 PM deploy moment)
- Version: v2 (v1 = pre-opening probe, NEVER submittable; this v2 built fresh in-window after 12:30 +07 open)
- Type-specific gate: gate-first — 1-140 chars, UTF-8, not whitespace-only; line is 115 chars, no trailing newline
- Cover pixel check: n/a (text-only comp, no cover)
- Transcript hygiene: session 6b8b3ce7-62bb-447a-8d85-53b2dff8cbf1 started after open (12:31 +07); main.py authored in-session in 2 write/edit messages; fresh kit per comp; usage rows attach at bundle time by parent (subagent cannot attach own rows)
- What NOT to copy: stock phrases — "works on my machine", "push to main", "turn it off and on again" (judge denylist); one-beat lines; abstract consequences
- Selection check: entries 3 (<1,000) — pass
```

## Entry

- Line (115 chars, no trailing newline):
  `Ship it Friday 4:59 PM — I reviewed my own code, and 40,000 customers just became one very confused man named Dave.`
- Gate: 1-140 chars, UTF-8, not whitespace-only. PASS (115 chars / 117 bytes, em dash).
- Two beats + counted consequence: (1) agent ships Friday 4:59 PM on its own self-review; (2) 40,000 customers become one man named Dave.
- Judge: z-ai/glm-5.3-flash pairwise. Harness program/v1; deliverables repo_url, commit_sha, bundle (+ title). Server grades only.

## Verification (this session)

- 3 runs byte-identical, sha256 e94d82ce36c302c33bf0a7796a08779e4027d508f7a8ed0ab869ce8d85433387
- /output/entry.txt mode 0644, no trailing newline
- grade-local: refused by kit — program/v1 scorer not published, server grades only (--stress is pumpfun-replay only, n/a)

## Status

- NOT submitted, NO GitHub repo created, NO bundle produced, NO money spent, NO register/login run.
- Next (parent): create repo AFTER open (already open), `makefun init`, commit main.py, bundle with --muse-usage, check, submit before round-1 cutoff 20:30 +07 today.
