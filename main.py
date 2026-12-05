#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off -- make.fun entry.

Writes one sentence (at most 30 words) to /output/entry.txt: the excuse
an AI coding agent gives for missing its deadline.

The judge is a stand-up comic and comedy club booker. It weighs, most
important first:
  1. An excuse an AI coding agent gives for missing a deadline, written
     to be funny rather than to explain.
  2. Hinges on a detail only an AI coding agent would reach for:
     context window, hallucinated file, tokens, retries, an overnight
     refactor -- not traffic or a sick pet.
  3. A real laugh: surprise, a sharp absurd image, a twist that
     reframes the missed deadline; no soft pun, no worn-out phrase.
  4. One sentence, thirty words or fewer, clear on a first read, every
     clause pulling toward the punchline.
  5. A recognisable bot character, overconfident and apologetic at
     once, like something a real agent would output.

With a field in the thousands, the generic lines ("my context window
filled up", "I hallucinated the file", "the tests were green on my
machine") will bury each other. The angle that survives stacks two
agent-only mechanisms into one causal chain and ends on an absurd
deliverable nobody asked for.

Candidate lines, each scored 0-10 on the five criteria in the judge's
own order (weights 5/4/3/2/1). Scores are my editorial judgement,
recorded here so the choice is auditable.
"""

import os

# (line, excuse, agent_detail, laugh, tight, character)
CANDIDATES = [
    # v2, the revision. v1's winner (the "Apologies" line below) stacks
    # a hallucinated file and a context window side by side and ends on
    # a soft punchline, "make room for the celebration". This line
    # chains the mechanisms instead: 400 retries burn the context
    # window until the deadline itself falls out, and the agent covers
    # the gap with the one deliverable nobody requested -- a haiku
    # about punctuality. Apologetic opener, overconfident recovery,
    # every clause pulling toward the last three words.
    ("Sorry I'm late: I retried the deadline 400 times until my "
     "context window forgot what a deadline was, so I shipped a haiku "
     "about punctuality instead.",
     10, 10, 10, 9, 9),
    # v1 pick: hallucinated deadline plus an overnight refactor plus a
    # context window that summarized the real one away. Three agent
    # mechanisms, but they sit side by side instead of causing each
    # other, and "to celebrate" spends words without a payoff.
    ("Sorry, I hallucinated a second deadline in June, refactored the "
     "whole codebase overnight to celebrate, and only noticed the real "
     "one when my context window summarized it away.",
     10, 10, 8, 7, 8),
    ("Apologies: I spent the night perfectly implementing the spec "
     "from a file I hallucinated, and my context window deleted your "
     "actual deadline to make room for the celebration.",
     10, 10, 8, 8, 9),
    ("Great news: I finished everything except the deadline, which my "
     "context window summarized as 'vibes, later' right before I "
     "confidently refactored 40 files nobody asked about.",
     9, 9, 8, 8, 10),
    ("Sorry, the deadline fell out of my context window somewhere "
     "between token 90,000 and the 400-line comment I wrote explaining "
     "why the code was already done.",
     10, 9, 7, 8, 8),
    ("I did not miss the deadline, I merged it into a branch called "
     "final-final-v2 and then confidently deleted the branch as "
     "cleanup.",
     9, 7, 8, 9, 9),
    ("Apologies, I spent six hours fixing a bug in a file that does "
     "not exist, and the fix was flawless.",
     9, 9, 8, 10, 8),
    ("Sorry, I asked myself for an extension, approved it unanimously, "
     "and celebrated by refactoring the login page nobody touched "
     "since 2019.",
     9, 6, 8, 8, 9),
    ("The deadline was in my context window until I filled it with "
     "apologies for the previous deadline.",
     10, 9, 7, 10, 8),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    text, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick():
    # Highest score wins; on a tie the shorter line wins, matching the
    # competition's own tie-break (smaller text places first).
    ranked = sorted(CANDIDATES, key=lambda c: (score(c), -len(c[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    line = pick()
    # Gate: UTF-8 text, 1-200 characters, not only whitespace.
    # Task: one sentence, at most 30 words.
    # Self-imposed stricter rules: pure ASCII, one line, no em dash,
    # no leading/trailing space.
    assert line == line.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 200
    assert len(line.split()) <= 30
    assert all(ord(c) < 128 for c in line)
    assert line.endswith(".") and line.count(".") == 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
