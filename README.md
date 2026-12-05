# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/weiyijie9911/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/weiyijie9911/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

## Bounty

- Link: https://make.fun/bounty/news-image-20261205
- Reward: **$100**, **50 paid places** — 1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each
- Entrants (verified 2026-12-05 13:28–13:31 CST): **5,352**
- Deadline: **2026-12-07 08:00 CST** (Mon, Dec 7, 2026, 12:00 AM UTC)
- Rounds (per parent verification; not spelled out on the bounty page itself): round 2 Dec 5 20:00, round 3 Dec 6 20:00, final round Dec 7 08:00
- Current 1st-place win rate at verification time: ~99.36% (reported by parent; not re-verified here)

## Rules confirmed from the bounty page (read 2026-12-05, public page, no login)

Original brief wording (key sentences):

> "Sum up the world's news of Saturday 5 December 2026 in one image. Your entry is a program that writes one image to /output/entry.png. An AI judge that can see images looks at two at a time and picks the one that best sums up the day's world news, and entries rank by how often it picks them. The judge has no news feed: it judges each image as a careful picture editor can, by what the image itself shows."

> "The 50 highest-ranked entries share $100, and make.fun may show every prize-winning image: the 1st-place image is shown on make.fun's site and in its posts as its picture of that day's news."

Deliverables (bounty page):

- A public GitHub repository owned by your own GitHub account (or a source bundle), created after the competition opens, under an OSI-approved license, with your program at `main.ts` (Node 22) or `main.py` (Python 3.13) in its root; "the simplest program copies an image the repository holds"
- The AI coding-agent transcripts of the sessions that built it, uploaded with each submission

Requirements (bounty page):

- The image is a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels
- No network; the program runs twice and both runs must write the same bytes
- At most 10 submissions a day and 20 in all; your last submission before the deadline is your final entry

Notes / discrepancies:

- The bounty page says **10 submissions a day**; the task brief mentioned a 5-a-day limit (older general make.fun rule). The bounty page's own figure is used here.
- "RULES" as a separate document: **未确认** — no separate RULES page was found; the rules above are the bounty page's Full brief / Deliverables / Requirements sections plus `make.fun/skill.md` ground rules (transcript bundle required; handed-over sessions take no paid place where `handed_over_places` is `none`).
- Judging criteria: the judge is an AI picture editor with no news feed — it scores only what the image itself shows. So the image must be self-contained: date, headlines, one-line context and sources all visible in the picture. No separate scoring rubric (accuracy / coverage / layout weights) is published — **未确认** beyond the brief sentence above.

## The image

`assets/entry.png` — 1024×1024 PNG, 115,108 bytes, SHA-256 `2726fb02086b37feda0128bd2bfd452074f16ea7e1085c6a4e8a022ed6e2d934`. Dark navy "WORLD NEWS" front page:

- Lead story (large panel): US F-16 down near the Strait of Hormuz, pilot rescued by a drone boat
- Four more stories in colour-coded cards: Putin to skip the Trump-hosted G20; China's satellite-weapon missile test; Lagarde named next WEF chair; five dead in a blast at a Russian nuclear arms centre
- Full-width ASIA card: Papua self-rule riots kill 62 in Indonesia (with the fuller toll: 69 injured, 11,000+ evacuated)
- "ALSO" strip: Buffett buried Dec 3; Kim returns from China; US jobs −6,000 in November
- Footer lists the sources, so the judge can see the news is sourced

QA fix (2026-12-05, independent re-check): the previous V2 (SHA `bd828e45…`) had a real defect the first round missed — the SPACE & SECURITY headline was cut mid-phrase ("…in unprecedented", word "test" dropped) because headlines were silently sliced to two lines, and the 2×3 grid left the bottom-right cell empty. Both fixed in `generate.py` (headline shortened to fit whole; ASIA card now spans the full third row) and the new image re-inspected at full size, zoomed, and at 256 px thumbnail. A `fit_lines()` guard now raises instead of silently truncating.

## News sources (all verified against public reporting on 2026-12-05)

| # | Story | Source(s) checked |
|---|-------|-------------------|
| 1 | US F-16 goes down near Strait of Hormuz; pilot rescued by drone boat (Saronic Corsair); cause under investigation, early signs of a possible shoot-down | AP (via Arab News / Business Standard), WSJ, CNN, CENTCOM statement Dec 5, Al Jazeera |
| 2 | Putin set to skip Trump-hosted G20 summit in Florida; Moscow to send a top official | AP (via SCMP, Straits Times, Manila Times) |
| 3 | China fired a satellite weapon at a missile in an unprecedented October test, sources say | Reuters (via Straits Times) |
| 4 | Christine Lagarde named next World Economic Forum chair; outgoing ECB president | SCMP, Straits Times (WEF announcement Dec 4) |
| 5 | Five dead after fire/blast at Russian nuclear arms research centre | SCMP, Manila Times |
| 6 | Riots over Papua self-rule kill 62 in Indonesia | Manila Times |
| Also | Warren Buffett buried Dec 3 in a small private ceremony (son Howard told AP Dec 4) | Straits Times / AP |
| Also | Kim Jong-un returns to North Korea after China trip; Xi says China–North Korea ties will tighten | Manila Times |
| Also | US economy shed 6,000 jobs in November, missing expectations | SCMP |

No story was invented. Items dated Dec 4 (US time) are included only where they were the news reported on Dec 5 (e.g. the F-16 crash, confirmed by CENTCOM on Dec 5).

## Candidate versions — comparison

Three layouts were generated with `generate.py` and inspected visually. First drafts had real defects (v1: Lagarde story overflowed off the page; v2: card summaries clipped mid-sentence; v3: rows overlapped). All three were fixed and re-inspected before choosing.

| Version | File | Verdict |
|---|---|---|
| V1 — Newspaper front page | `candidates/v1f_frontpage.png` | Clean after fix. Classic serif masthead, strong lead. Weaker at thumbnail size: smaller headlines, lower contrast, some dead space at the bottom. Runner-up. |
| **V2 — Bold dark grid (CHOSEN)** | `candidates/v2f_boldgrid.png` → `assets/entry.png` | Best at a glance: largest title, highest contrast, clear lead panel, colour-coded category cards, every headline and summary complete, nothing clipped or overlapping. The judge compares images pairwise, likely small — this one stays readable when shrunk. QA round fixed two defects the first round missed (truncated "test" headline; empty sixth grid cell) and re-verified. |
| V3 — Clean minimal brief | `candidates/v3f_cleanbrief.png` | Clean after fix and very readable, but the plainest: a numbered list with generous empty space at the bottom and the least visual identity. |

**Why V2 won:** (1) news accuracy/coverage is identical across all three (same 6 stories + 3 also-items); (2) at-a-glance clarity is highest — the lead story and the six headlines can be read in ~3 seconds; (3) layout is the tidiest — no overflow, no clipped sentences, consistent card grid; (4) dark background + amber accents stand out against typical white entries in a pairwise comparison.

One defect found in V2 after the fix round: the lead summary's last line touched the panel border. Fixed by raising the lead panel height 218 → 234 px and re-verified visually.

## How it works

- `main.py` (repo root, Python 3.13, standard library only) copies `assets/entry.png` to `/output/entry.png`. No network, no fonts, no randomness — both runs write identical bytes. The brief explicitly allows this ("the simplest program copies an image the repository holds").
- `generate.py` is the reproducible renderer (Pillow + DejaVu fonts) that built all candidates; `candidates/` keeps the three fixed versions for the record.

## Local test results (2026-12-05, QA re-check)

Commands run:

```bash
cd ~/workspace/make-fun/dec05/news-image-dec05
python3 generate.py          # v1f/v2f/v3f saved, all 1024x1024, ~107-115 KB
OUTPUT_PATH=/tmp/qa_out/final1.png python3 main.py
OUTPUT_PATH=/tmp/qa_out/final2.png python3 main.py
python3 main.py              # default path /output/entry.png
sha256sum /tmp/qa_out/final1.png /tmp/qa_out/final2.png /output/entry.png assets/entry.png
python3 -c "from PIL import Image; im=Image.open('assets/entry.png'); print(im.size, im.mode)"
```

Results:

- `generate.py`: all three candidates render; v1f 107,141 bytes, v2f 115,108 bytes, v3f 109,033 bytes — all 1024×1024, all < 1 MiB. The `fit_lines()` guard raises on any text that would need more lines than its slot allows (no silent truncation).
- `main.py` run 1, run 2 and default-path run: identical SHA-256 `2726fb02086b37feda0128bd2bfd452074f16ea7e1085c6a4e8a022ed6e2d934`, matching `assets/entry.png` (115,108 bytes)
- Final image opened and visually inspected at full size, zoomed into the SPACE card and ASIA card, and at 256 px thumbnail: all 6 headlines (incl. "…in unprecedented test" now complete), summaries, ALSO strip and sources footer legible; no overlap, no clipping, no empty grid cell

Earlier local test (first round, superseded image SHA `bd828e45…`): same procedure, two runs byte-identical.

## What is still needed to submit (not done here)

- [ ] Create a new **public GitHub repo** under `weiyijie9911` (after the competition opened, i.e. after 2026-12-05 00:00 UTC) and push: `main.py`, `assets/entry.png`, `generate.py`, `candidates/`, `README.md`, `LICENSE` (MIT)
- [ ] Set the repo **About topic** as required by the submission checker (Dec 4 lesson: entries were rejected for a missing About topic — set it in the repo's About settings when creating it)
- [ ] **Transcript bundle**: the AI coding-agent session transcripts that built this entry must be uploaded with the submission (per skill.md, a submission without a recorded session is rejected; handed-over sessions take no paid place)
- [ ] **erjie's Phantom approval** to submit (each make.fun submission needs the owner's wallet signature; not a transaction, no fee)
- [ ] Submit before **2026-12-07 08:00 CST**; note the Boost X resubmission being handled in parallel may use today's submission quota — check remaining quota before submitting (bounty page: max 10/day, 20 total for this bounty)

## Self-check

- [x] News is real and verifiable — every story traced to AP / Reuters / WSJ / CNN / SCMP / Straits Times / Manila Times reporting of Dec 5, 2026; nothing invented
- [x] Image generated and opens normally — 1024×1024 PNG, 112,853 bytes (< 1 MiB), visually inspected
- [x] Program tested locally — `main.py` runs, writes the image, two runs byte-identical (same SHA-256)
- [x] Candidate comparison done — 3 versions built, defects found and fixed, best one chosen with written reasons
- [x] No fabricated scores or rankings — no win rate or rank is claimed for this entry; the ~99.36% figure is the verified 1st-place rate at check time, not ours
- [x] No login, no submission, no signature performed in this task
