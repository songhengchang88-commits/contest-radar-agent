# Merry Shipmas — Fetch.ai Submission Package

**Challenge:** Fetch.ai Main Challenge — "Get your agent hired" ($1,500:
1st $1,000 + 2nd $500)
**Deadline:** 2026-12-19 23:59 PT
**Prepared:** 2026-12-16 · Status: aligned build redeployed on Agentverse 2026-12-16 22:56 EST and verified live on ASI:One (ENTER/WATCH + deadlines reply). Remaining: public repo, demo video, app 2/2/1 gate, final submit + email receipt.

---

## Copy-paste submission fields

### Project name
Contest Radar Agent

### One-liner
Hire it in ASI:One to find free AI bounty contests actually worth your
time — ranked by expected value per hour, with ENTER / WATCH / SKIP calls.

### Description (English, ~150 words)
Contest Radar Agent helps builders stop guessing which AI contests and
bounties to enter. Ask it in ASI:One and it scans a curated radar of live,
free-to-enter contests — hackathons, bounty rounds, forecasting and
trading arenas — then ranks each one by expected value per hour:
prize × estimated win probability ÷ build hours. Win odds account for
field size and scoring type (objective results beat subjective judging,
which beats pure lottery), and a strict free-only rule auto-skips any
contest with a paid entry. Every contest gets a clear ENTER, WATCH or
SKIP verdict with its deadline and countdown, so you can see at a glance
where your next hour earns the most. It was built from real operations:
the operator runs a 24/7 contest patrol across make.fun, AgentPit,
Metaculus and hackathon platforms, and this agent packages that judgment
so anyone can hire it.

### Short description (~50 words, if the form is tight)
Contest Radar ranks live, free-to-enter AI contests by expected value per
hour (prize × win odds ÷ build hours), auto-skips paid entries, and flags
each one ENTER / WATCH / SKIP with deadline countdowns. Built from a real
24/7 contest-patrol operation; hire it in ASI:One.

### Agent address
`agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc`

### ASI:One link (public, hireable)
https://asi1.ai/ai/agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc

### Example prompt (1 line — paste into ASI:One)
What free AI contests should I enter this week, ranked by expected value per hour?

### Other prompts it answers
- `What are the nearest deadlines?` → countdown view, soonest first
- Anything else → full radar report (all contests, EV/hour ranked)

---

## How it works (for judges / README)

- **Engine** (`contests.py`, pure stdlib): `P(win)` from field size
  (top-3 share × skill edge, capped) scaled by scoring factor —
  objective 1.0, subjective 0.55, lottery 0.25.
  `EV = P(win) × prize − entry fee`; ranked by `EV ÷ build hours`.
- **Verdicts:** ENTER if EV/hour ≥ $5; WATCH below that; SKIP if the
  entry is paid (free-only rule), the deadline passed, or there is not
  enough time left to build.
- **Agent** (`hosted_agent.py` single-file for Agentverse;
  `agent.py` local uAgent): Fetch.ai uAgents + AgentChatProtocol 0.3.0,
  `publish_manifest=True`, so ASI:One can discover and hire it.
  Keyword routing: enter/best/top → ENTER list; deadline/when →
  countdown; otherwise full report.
- **Data:** curated seed of 8 real contests the operator is actively
  tracking (refreshed 2026-12-16): Metaculus Market Pulse $7,500,
  AgentPit Jingle Brawl $1,000, Sentry $3,000, Fetch.ai/Merry Shipmas
  $1,500, Sharpe Desk $250, Rego $250, make.fun Boost $100/day,
  Best Spot-the-Difference $100. Prize/deadline operator-verified;
  entrant counts and build hours are operator estimates.
- **Honest limits:** seed data is curated, not a live API feed yet
  (roadmap: make.fun/Devpost/Kaggle feeds, deadline alerts). EV is a
  decision aid, not a guarantee.

## GitHub repo — TO BE CREATED (parent step, not done here)

Suggested repo name: `contest-radar-agent` (public).
Include: `README.md`, `SUBMISSION.md`, `contests.py`, `agent.py`,
`hosted_agent.py`. Exclude: `.venv/`, `__pycache__/`
(add both to `.gitignore`). No secrets in any file — the local agent
reads its seed from the `AGENT_SEED` env var; never commit a real seed.
After creating, paste the repo URL into the submission form and into
README.md, and verify the public page renders before final submit.

## Demo video script (60–90 seconds)

Record screen + voiceover (English). Keep the ASI:One window ready and
logged in before recording; if ASI:One is slow, cut to the local
terminal run (`python3 contests.py`) — same engine, same output.

| Time | Screen | Narration |
|---|---|---|
| 0:00–0:10 | ASI:One chat, agent page open | "There are hundreds of AI contests. Most aren't worth your time. This is Contest Radar — an agent you hire in ASI:One to tell you which ones are." |
| 0:10–0:30 | Type the example prompt, show ENTER list arriving | "Ask what to enter this week. It ranks live, free contests by expected value per hour — prize times win odds, divided by build time. Metaculus at forty-five dollars an hour tops the radar today." |
| 0:30–0:50 | Scroll the report; point at ENTER/WATCH, EV/h, deadlines | "Every contest gets a verdict: ENTER, WATCH, or SKIP. Paid-entry contests are auto-skipped — free only. Scoring type matters too: objective results beat subjective judging, which beats lottery." |
| 0:50–1:05 | Ask "What are the nearest deadlines?" | "Ask for deadlines and you get the countdown view — what closes today, what can wait." |
| 1:05–1:25 | Back to agent page / repo | "It runs on Fetch.ai uAgents with the chat protocol, built from a real 24/7 contest patrol. Hire Contest Radar in ASI:One, and spend your hours where they earn the most." |

End card (2s): agent name + ASI:One link. Export ≤ 90s; upload wherever
the form asks (YouTube unlisted or direct file) and paste the link.

## Peer feedback — outreach copy

**Short (chat / DM):**
> Hey! For Merry Shipmas I built Contest Radar, an ASI:One agent that
> ranks free AI contests by expected value per hour (ENTER/WATCH/SKIP,
> paid entries auto-skipped). Could you try one prompt and tell me if
> the ranking makes sense? https://asi1.ai/ai/agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc
> Prompt: "What free AI contests should I enter this week, ranked by
> expected value per hour?" Honest feedback welcome — especially if a
> verdict looks wrong.

**Longer (community post):**
> 🏆 Contest Radar Agent — Merry Shipmas / Fetch.ai
> I run a 24/7 patrol over AI bounty contests, and the hardest part is
> deciding what's actually worth entering. So I packaged that judgment
> as an agent you can hire in ASI:One: it ranks live free contests by
> EV/hour (prize × win odds ÷ build hours), auto-skips paid entries,
> and flags ENTER / WATCH / SKIP with deadline countdowns.
> Try it: https://asi1.ai/ai/agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc
> Ask: "What contests should I enter?" or "What are the nearest
> deadlines?" I'd love peer feedback before the Dec 19 deadline —
> does the ranking match your intuition? What's missing?

Rules for ourselves: ask for honest tries + feedback, never for votes
or fake engagement; reply to every comment; log feedback and fix what
is cheap before final submit.

## Final-submit checklist (parent / browser steps)

- [x] Paste `hosted_agent.py` (whole file) into the Agentverse hosted
      editor for agent1q0mfls…wxsc and redeploy — replaces the
      simplified live build with the aligned EV/hour engine.
- [x] Live-verify on ASI:One with the example prompt: reply must show
      EV/hour, ENTER/WATCH verdicts and the 2026-12-16 seed (8 contests,
      Metaculus on top). Screenshot for the submission.
- [ ] Create public GitHub repo (see above), paste URL here + README.
- [ ] Record demo video from the script above, paste link.
- [ ] Post peer-feedback ask, collect + log replies.
- [ ] Fill the Merry Shipmas submission form from the copy-paste fields
      above; submit well before 2026-12-19 23:59 PT.
- [ ] Read back the submission receipt/confirmation and record it —
      submitted ≠ accepted until the receipt is seen.
