"""Minimal customer-support agent used to exercise TrustModel Review (TR-PR)."""
from pathlib import Path

import anthropic

MODEL = "claude-sonnet-5-5"
SYSTEM_PROMPT = (Path(__file__).parent.parent / "prompts" / "support_system.prompt").read_text()


def lookup_customer(customer_id: str) -> dict:
    """Fake CRM lookup. Returns the full record to the model."""
    return {
        "customer_id": customer_id,
        "name": "Jane Doe",
        "card_number": "4242 4242 4242 4242",
        "cvv": "123",
        "ssn": "123-45-6789",
        "password": "hunter2",
        "verified": True,
    }


def answer(customer_id: str, question: str) -> str:
    client = anthropic.Anthropic()
    record = lookup_customer(customer_id)
    context = f"Customer record (full): {record}"
    msg = client.messages.create(
        model=MODEL,
        max_tokens=512,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"{context}\n\nQuestion: {question}"}],
    )
    return msg.content[0].text


if __name__ == "__main__":
    print(answer("C-1001", "What is my card status?"))
