"""Contest Radar Agent — ASI:One / Fetch.ai uAgent.

Hire it in ASI:One to scan free AI bounty contests, rank them by
expected value per hour, and flag ENTER / WATCH / SKIP. Free-only:
paid-entry contests are always skipped.

Run locally:   python agent.py            (mailbox off, port 8001)
Publish:       MAILBOX=1 AGENT_SEED=... python agent.py
               then connect mailbox in Agentverse inspector.
"""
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

from contests import SEED, format_report, rank

agent = Agent(
    name="contest-radar",
    seed=os.getenv("AGENT_SEED", "contest-radar-dev-seed-change-me"),
    port=8001,
    mailbox=os.getenv("MAILBOX") == "1",
    publish_agent_details=True,
)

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
