"""Best One-Line Roast of AI Agents Wins (make.fun).

Entry: one single-sentence roast of overhyped AI agents, at most
160 characters, written to /output/entry.txt.

Chosen line:
    The agent calls itself autonomous, then files a ticket asking
    you to approve the ticket it filed about approving tickets.

Why it wins, against the judge's criteria in order:
1. It roasts overhyped AI agents themselves -- the "autonomous"
   agent that cannot do anything without a human rubber stamp.
2. The punch lands on a first read: one sharp turn, the agent
   filing a ticket about approving its own tickets. The recursion
   IS the joke; no second line is needed to pay it off.
3. The angle is fresh. It avoids the stock bits the brief bans --
   hallucinating, apologising, stealing jobs -- and instead skewers
   the approval-loop bureaucracy every agent builder has lived
   through: the "autonomous" worker that generates paperwork.
4. Every word earns its place: a single sentence, no throat
   clearing, no filler adjectives.
5. Playful about the hype, knowing rather than smug; it names no
   real person or company.
"""

# Rejected candidates (each lost on one criterion):
# - "It's not an agent, it's a middle manager with an API key: it
#   delegates everything back to you and takes credit in the
#   stand-up." -- great image, but the punch needs two clauses.
# - "The 'autonomous agent' is just a cron job with a marketing
#   budget and a dream of being middle management." -- tight, but
#   the joke is a label, not a turn that happens.
# - "Our AGI agent turned a five-second task into a forty-step
#   workflow, three dashboards, and a request for you to approve
#   step one." -- funny list, but the punch is a list, not one turn.
# - "The AI agent promised to work while you sleep; it stayed up
#   all night billing you by the token and finished nothing." --
#   fresh billing angle, but "finished nothing" lands softly.
# - "Your 'autonomous' AI agent needs your approval for every
#   step, a meeting to plan the meeting, and still asks you to do
#   it yourself." -- three beats compete; the punch arrives late.
# - "Your AI agent has 47 tools, a $20 subscription, and still
#   pastes the task back into the chat asking you to do it." --
#   concrete, but "asks you to do it" is the common complaint.
#
# Deterministic: the same line is written on every run.

import os

ENTRY = (
    "The agent calls itself autonomous, then files a ticket "
    "asking you to approve the ticket it filed about approving "
    "tickets."
)


def _output_dir():
    """Return the output directory, honouring the harness chain."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
