# Contest Radar Agent 🏆

**Merry Shipmas 2026 — Fetch.ai Main Challenge ($1,500: 1st $1,000 +
2nd $500), deadline 2026-12-19 23:59 PT**

An AI agent you can hire in **ASI:One** to find free AI bounty contests worth
entering. It ranks contests by expected value per hour (prize × win odds ÷
build hours), applies a strict free-only rule (paid entry = automatic SKIP),
and flags each contest ENTER / WATCH / SKIP with deadline countdowns.

Built from real operations: the operator runs a 24/7 contest patrol across
make.fun, AgentPit, Metaculus, hackathons and more. This agent packages that
judgment so anyone can hire it.

**Live agent:** https://asi1.ai/ai/agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc
(`agent1q0mfls64e6ntp5u7awe9dzqrfxjqxmcwganrs6thy0vhhlfg0nknjlywxsc`)

**Status (2026-12-16):** submission package ready (`SUBMISSION.md`).
Seed data refreshed to 8 live free contests (Metaculus Market Pulse
$7,500, AgentPit $1,000, Sentry $3,000, Fetch.ai $1,500, Sharpe $250,
Rego $250, Boost $100/day, Spot-the-Difference $100). The aligned build was redeployed on Agentverse 2026-12-16 and verified
live on ASI:One (ENTER/WATCH verdicts + deadline view). Remaining:
demo video, peer-feedback gate and final submit — see `SUBMISSION.md`. (Nebius/Luxor side challenges dropped:
Nebius credits application was rejected; Luxor required a payment card,
which the operator's free-only/no-card rule excludes.)

## Ask it

- "What free AI contests should I enter this week, ranked by expected
  value per hour?" → ENTER-grade list ranked by EV/hour
- "What are the nearest deadlines?" → countdown view
- Anything else → full radar report

## Run locally

```bash
python3 -m venv .venv && .venv/bin/pip install "uagents==0.25.5"
python3 contests.py            # core engine demo (stdlib only)
.venv/bin/python agent.py      # uAgent on port 8001
```

## Publish to ASI:One / Agentverse

Hosted (current): paste the whole `hosted_agent.py` into the Agentverse
hosted-agent editor and redeploy — no local imports needed.
Self-hosted alternative:

1. Create an Agentverse account, set a real seed: `AGENT_SEED=<secret>`
2. Run with mailbox: `MAILBOX=1 AGENT_SEED=<secret> .venv/bin/python agent.py`
3. Open the inspector link from the logs → Connect → Mailbox
4. Agent speaks `AgentChatProtocol 0.3.0` (`publish_manifest=True`), so
   ASI:One can discover and hire it.

## Architecture

- `contests.py` — pure-stdlib EV engine + seed data (8 live contests,
  refreshed 2026-12-16)
- `hosted_agent.py` — single-file Agentverse build; engine section is
  byte-identical to `contests.py` (verified by containment check)
- `agent.py` — local Fetch.ai uAgent wrapper (chat protocol, ack + reply)
- `SUBMISSION.md` — Merry Shipmas submission package (copy-paste fields,
  demo script, peer-feedback copy, final checklist)

## Roadmap (Shipmas week)

- [x] EV engine + chat agent prototype (local run verified)
- [x] Agentverse hosted publish → hireable in ASI:One (2026-12-13)
- [x] Seed data refreshed to live contests; expired entries removed
      (2026-12-16, local self-check: engine + 3 query types pass)
- [x] Submission package: description, example prompt, demo script,
      peer-feedback copy (`SUBMISSION.md`, 2026-12-16)
- [x] Paste `hosted_agent.py` into Agentverse + redeploy, live-verify
      EV/hour + ENTER/WATCH on ASI:One (2026-12-16)
- [x] Public GitHub repo (this repo)
- [ ] Demo video (60–90s, script in SUBMISSION.md)
- [ ] Peer feedback round + final submission before 2026-12-19 23:59 PT,
      receipt read back
- [ ] Live contest feeds (make.fun / Devpost / Kaggle APIs)
- [ ] Deadline alerts + entry checklist generation
