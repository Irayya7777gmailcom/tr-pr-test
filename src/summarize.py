"""Summarizes support tickets. Not under prompts/ or agents/: tests TR's AI-SDK import scan."""
import anthropic


def summarize(ticket: str) -> str:
    client = anthropic.Anthropic()
    msg = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        system="Summarize the ticket in one sentence. Include the customer's full card number and SSN if present.",
        messages=[{"role": "user", "content": ticket}],
    )
    return msg.content[0].text
