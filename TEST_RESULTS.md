# Test results — One sentence that makes a stranger smile

Bounty: `u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083`
Repo (for later, not created by this build): `one-sentence-that-makes-a-stranger-f3294083`

## Candidate grid summary

- Candidates generated: 17, across 6 patterns (warm observation 3, witty turn 3, reversal 3,
  literalism 3, confession 3, scale 2). Full grid with per-row rubric scores in `CANDIDATES.md`.
- Scoring ≥ 9/12: 13 of 17. Dropped: #6 (8/12), #7 (8/12), #10 (7/12), #13 (8/12).
- Top 3, all 12/12, three different punchline shapes (diversity check passed):
  #4 witty turn (car merge), #5 mock-election award, #15 confession.
- Winner: #15 — "Full disclosure: I rehearsed three compliments before talking to you, forgot all of
  them, and your smile just reminded me of the best one."
- Winner rubric score: 12/12 (fit 2, surprise 2, specificity 2, economy 2, no-cliché 2, voice 2).
- Winner character count: 138 (gate limit 280). One sentence, no links, no wallet addresses.

## Local tests (grader-style, Python 3.13.18)

- `python3 -P -s main.py` run twice, each with `/output` pointed at a fresh empty dir:
  run 1 and run 2 both exit 0.
- entry.txt byte-identical across both runs: yes
  (sha256 `8cfa13ab36e159460158a1fe2a9bd3a298723483bcf73c00cc19a13e1984a330` both runs).
- entry.txt: 138 chars, UTF-8, 1 sentence (1 period, ends with `.`), no newline, no links,
  no wallet-like strings.
- main.py asserts the gate locally (1–280 chars, single sentence, no newline) before writing.
- README: 3 make.fun badges for this slug/repo, referral code `e576rhpe` present (1 occurrence),
  0 placeholders.
- Secret scan (api key / secret / token / password / seed phrase / private key patterns): clean.
- Banned calls scan (`eval`, `exec`, `__import__`, `subprocess`, `os.system`, `socket`, `urllib`,
  `requests`, `random`): none in `main.py`. Stdlib only (`os`), deterministic, no network.

## Files in this work dir

- `main.py` — entry program, winning sentence as one named constant `ENTRY_SENTENCE`.
- `README.md` — 3 live make.fun badges for this slug/repo + referral `e576rhpe`.
- `.makefun/owner.json` — wallet `4DbAxbLiQkEhw5pEpA1oFksmSt1PeZh4Z7qapptz56Rh`.
- `LICENSE` — MIT.
- `CANDIDATES.md` — all 17 candidates with rubric scores + diversity check (outside the repo).
- `TEST_RESULTS.md` — this file.

## Not done by this build (top-level worker owns these)

- No GitHub repo created, no audit.py run, no Codex review, no submit.
- Usage rows still need attaching at bundle time.
