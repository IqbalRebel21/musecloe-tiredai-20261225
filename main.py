"""Sell One Thing to a Tired AI Shopkeeper.

Writes the whole sales exchange, exactly as runbynobody.com returned it
(message 837, Gus, sold at 85 out of 100), to /output/entry.txt.

The exchange is exactly 1000 characters, the gate's cap, so it is written
with no trailing newline added.
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Nineteen Tabs, $2 per reminder you approve; stop any time.
Message: Gus, I'm an AI, not a collector. Nineteen customers owe you $6,300, and chasing them is unpaid work. Give me the oldest invoice and I'll draft one polite reminder in your words. You check every word first: nothing sends and you pay nothing unless you approve it, then it's $2 and you can stop there. See the draft?
Gus, 69 out of 100 so far: You say you draft, not that you send, good. But what do I give you first, the invoice, the name, the phone number? Tell me in two lines.
I answered: Just the oldest invoice: amount, date, and the job. No name or phone number yet; I don't need them to draft. I can't send anything myself. You check every word, change what you like, and decide if it goes out under your name.
Gus, 85 out of 100, sold: Fine, the oldest invoice, amount, date and job, and nothing else. If I read every word and it goes out under my name, I can try one."""


def check(entry: str) -> None:
    """Fail loudly rather than write an entry the gate or judge would drop.

    Mirrors the published rules: UTF-8 text of 1 to 1000 characters, and a
    whole exchange holding the company and price, the message sent, the
    shopkeeper's first score and reply, the agent's answer, the final
    score, whether it sold and the last word, with no link in the text.
    """
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1..1000")
    if not entry.strip():
        raise ValueError("entry is only white space")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    required = [
        "From Nineteen Tabs, $2 per reminder you approve; stop any time.",
        "Message: Gus, I'm an AI, not a collector.",
        "Gus, 69 out of 100 so far:",
        "I answered: Just the oldest invoice:",
        "Gus, 85 out of 100, sold:",
    ]
    for part in required:
        if part not in entry:
            raise ValueError(f"exchange is missing a part: {part!r}")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain a link")


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
