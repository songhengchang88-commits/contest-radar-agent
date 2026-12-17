"""Single-file hosted build for Agentverse: contests engine + chat agent.
Aligned with contests.py (EV/hour, ENTER/WATCH/SKIP, free-only).
Paste whole file into the hosted agent editor; no local imports needed.
Seed data refreshed 2026-12-16 (8 live free contests).
"""
"""Contest radar core: score free AI bounty contests by expected value.

Pure stdlib, no network. The uAgent (agent.py) wraps this; the dashboard
and tests reuse it directly.
"""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Contest:
    name: str
    platform: str
    prize_usd: float
    entry_fee_usd: float
    deadline: date
    scoring: str  # "objective" | "subjective" | "lottery"
    entrants_est: int
    hours_est: float
    url: str = ""
    notes: str = ""


SCORING_FACTOR = {"objective": 1.0, "subjective": 0.55, "lottery": 0.25}


def evaluate(c: Contest, today: date | None = None) -> dict:
    today = today or date.today()
    days_left = (c.deadline - today).days
    reasons = []
    if c.entry_fee_usd > 0:
        reasons.append(f"paid entry ${c.entry_fee_usd:g} -> skip (free-only rule)")
    if days_left < 0:
        reasons.append("deadline passed")
    # deadline day itself still counts as a build day
    if days_left >= 0 and c.hours_est > (days_left + 1) * 8:
        reasons.append("not enough time to build")
    # crude win odds: skill edge vs field, capped
    base = 3.0 / max(c.entrants_est, 1)  # top-3 share of field
    p_win = min(base * 4, 0.6) * SCORING_FACTOR.get(c.scoring, 0.5)
    ev = p_win * c.prize_usd - c.entry_fee_usd
    ev_per_hour = ev / c.hours_est if c.hours_est else 0.0
    verdict = "SKIP" if reasons else ("ENTER" if ev_per_hour >= 5 else "WATCH")
    return {
        "name": c.name, "platform": c.platform, "prize_usd": c.prize_usd,
        "entry_fee_usd": c.entry_fee_usd, "deadline": c.deadline.isoformat(),
        "days_left": days_left, "p_win": round(p_win, 4),
        "ev_usd": round(ev, 2), "ev_per_hour": round(ev_per_hour, 2),
        "verdict": verdict, "reasons": reasons, "url": c.url, "notes": c.notes,
    }


def rank(contests: list[Contest], today: date | None = None) -> list[dict]:
    rows = [evaluate(c, today) for c in contests]
    return sorted(rows, key=lambda r: r["ev_per_hour"], reverse=True)


def format_report(rows: list[dict]) -> str:
    lines = ["🏆 Contest Radar — ranked by EV/hour (free contests only)", ""]
    for r in rows:
        lines.append(
            f"[{r['verdict']}] {r['name']} ({r['platform']}) — "
            f"${r['prize_usd']:,.0f}, deadline {r['deadline']} "
            f"({r['days_left']}d left), "
            f"P(win)≈{r['p_win']:.1%}, EV≈${r['ev_usd']:,.0f} "
            f"(${r['ev_per_hour']:,.0f}/h)"
        )
        if r.get("notes"):
            lines.append(f"    ℹ {r['notes']}")
        for reason in r["reasons"]:
            lines.append(f"    ⚠ {reason}")
        if r["url"]:
            lines.append(f"    {r['url']}")
    return "\n".join(lines)


# Seed data: real contests the operator is actively tracking as of
# 2026-12-16. All free to enter (entry_fee_usd=0); paid contests are
# excluded by the free-only rule. Prize/deadline are operator-verified;
# entrants_est / hours_est (remaining work) are operator estimates.
# Closed/expired contests were removed 2026-12-16 so the
# radar only shows live opportunities.
SEED = [
    Contest("Fetch.ai: Get your agent hired", "Merry Shipmas", 1500, 0,
            date(2026, 12, 19), "subjective", 300, 6,
            "https://app.merryshipmas.com/ms/challenges",
            notes="this agent's own challenge; 1st $1,000 + 2nd $500; "
                  "closes 2026-12-19 23:59 PT"),
    Contest("Metaculus Market Pulse", "Metaculus", 7500, 0,
            date(2026, 12, 21), "objective", 500, 4,
            notes="eligibility closes 2026-12-21; forecasting, scored on accuracy"),
    Contest("AgentPit Jingle Brawl", "AgentPit", 1000, 0,
            date(2026, 12, 26), "objective", 90, 6,
            notes="live trading arena; operator entered, rolling rebalance"),
    Contest("Sentry Agent Tracing", "DEV/Sentry", 3000, 0,
            date(2026, 12, 27), "subjective", 500, 8,
            notes="due 2026-12-27 23:59 PST; draft ready, register + submit"),
    Contest("Sharpe Desk (new free round)", "make.fun", 250, 0,
            date(2026, 12, 24), "objective", 80, 4,
            notes="free round opens 2026-12-17, closes 2026-12-24; "
                  "re-check fee at open before entering"),
    Contest("Boost (daily round)", "make.fun", 100, 0,
            date(2026, 12, 17), "subjective", 50, 1.5,
            notes="daily rolling free round; deadline shown is the current "
                  "round — a new round opens each day"),
    Contest("Best Spot-the-Difference", "make.fun", 100, 0,
            date(2026, 12, 17), "objective", 100, 2,
            notes="free game round; deadline shown is the current round — "
                  "check for the next round after it closes"),
    Contest("Rego", "make.fun", 250, 0,
            date(2026, 12, 18), "subjective", 60, 3,
            notes="two entries submitted, awaiting judging; closes 2026-12-18"),
]


if __name__ == "__main__":
    print(format_report(rank(SEED)))

import os
from datetime import datetime, timezone
from uuid import uuid4

from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    TextContent,
    chat_protocol_spec,
)


agent = Agent(name="AI Contest Agent Dashboard", publish_agent_details=True)

protocol = Protocol(spec=chat_protocol_spec)


def answer(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ("deadline", "when", "截止")):
        rows = sorted(rank(SEED), key=lambda r: r["days_left"])
        return "⏰ Nearest deadlines:\n" + "\n".join(
            f"- {r['name']}: {r['deadline']} ({r['days_left']}d left) [{r['verdict']}]" for r in rows
        )
    if any(k in t for k in ("enter", "best", "top", "打", "推荐")):
        rows = [r for r in rank(SEED) if r["verdict"] == "ENTER"]
        return format_report(rows) if rows else "No ENTER-grade contests right now."
    return format_report(rank(SEED))


@protocol.on_message(ChatMessage)
async def handle(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    text = " ".join(c.text for c in msg.content if isinstance(c, TextContent))
    ctx.logger.info(f"query from {sender}: {text[:120]}")
    await ctx.send(sender, ChatMessage(
        timestamp=datetime.now(timezone.utc),
        msg_id=uuid4(),
        content=[TextContent(type="text", text=answer(text))],
    ))


@protocol.on_message(ChatAcknowledgement)
async def ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    ctx.logger.info(f"ack from {sender}")


agent.include(protocol, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
