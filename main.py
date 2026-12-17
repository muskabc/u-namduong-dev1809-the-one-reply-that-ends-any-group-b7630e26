#!/usr/bin/env python3
"""Write one reply that ends a heated group chat to /output/entry.txt.

Draft pool (judged against the brief: must actually stop the chat,
funny, relatable, original, punchy within 25 words):

 1. Quick reminder: this argument is now eligible to be screenshotted
    and sent to everyone you just mentioned.
 2. Pausing for a ruling: whoever types next is buying dinner for
    the entire chat. Proceed accordingly.
 3. Official ruling: you are both right, both wrong, and both buying
    snacks. Meeting adjourned.
 4. Congratulations, you've unlocked the screenshot round. Anything
    you type next may be forwarded without context.
 5. New rule: next person to argue has to explain this whole thread
    to a grandma, out loud.
 6. Breaking: local group chat discovers nobody is changing their
    mind, sources confirm. Weather next.
 7. I have read every message and reached a verdict: we all need
    snacks and a nap.
 8. Motion to table this until someone brings receipts, snacks, or a
    better topic. All in favor say nothing.
 9. Per group-chat law, this debate is now a potluck sign-up sheet.
    Who's bringing what?
10. Screenshot saved. Continue if you'd like this read aloud at the
    next family dinner.
11. As referee, I declare a tie, award zero points, and sentence
    everyone to touching grass.
12. Plot twist: the real winner is whoever stops typing first and
    goes to bed.
13. This thread has been promoted to a meeting. Cameras on, names
    please, snacks mandatory.
14. Friendly reminder that "per my last message" is legally binding
    in this chat and nobody wants that.
15. Verdict: nobody wins, everybody eats. Drop your order or forever
    hold your peace.
16. Attention: argument paused for a mandatory vibe check. React
    with your dinner order to continue.

Winner: the dinner-ruling line. It is the only draft that gives every
person in the chat a concrete reason to stop typing right now (the
next message costs money), takes no side, and the silence clause
turns doing nothing into the punchline. A plain "Ruling:" opening was
tested first (17 words); "Effective immediately:" won the refinement
pass because the mock-official register is funnier and makes the
threat feel already in force, at a cost of one word.
"""

import os
import stat
import sys

ENTRY = (
    "Effective immediately: whoever types next buys dinner for the "
    "whole chat. Silence means you all agree with me."
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(text):
    words = text.split()
    if not text.strip():
        raise ValueError("entry is empty")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, limit is {MAX_WORDS}")
    payload = text + "\n"
    if not 1 <= len(payload) <= MAX_CHARS:
        raise ValueError(f"entry is {len(payload)} chars, limit is {MAX_CHARS}")
    payload.encode("utf-8")  # raises if not encodable
    return payload


def main():
    payload = validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    # Write without ever deleting the output directory or file first;
    # the scorer may pre-create /output owned by another user.
    data = payload.encode("utf-8")
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    try:
        os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass  # best effort: file may be owned by the scorer
    return 0


if __name__ == "__main__":
    sys.exit(main())
