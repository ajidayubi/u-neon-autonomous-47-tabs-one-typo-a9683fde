"""47 Tabs, One Typo: one AI agent, one typo, 47 tabs.

The joke is an escalation: the agent treats a single typo as a
fact-checking emergency. The first tab says the word is wrong, the
second says it is British English, and by the forty-seventh tab the
agent is no longer fixing the typo at all - it is questioning whether
the language itself is the typo. Machine confidence, applied to
nothing, all the way down.
"""

import os

LINE = "I opened 47 tabs to fix one typo: tab 1 said the word was wrong, tab 2 said it was British, and by tab 47 I was fact-checking whether English itself was a typo."


def main():
    # The gate refuses anything outside 1-200 characters or only
    # whitespace; fail loudly here instead of writing an entry the
    # sealed scorer would reject.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
