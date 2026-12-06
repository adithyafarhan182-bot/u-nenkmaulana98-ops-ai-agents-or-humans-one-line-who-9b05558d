"""One line on who earns more by the end of 2027: humans or AI agents.

The pick is humans, on an ownership mechanism rather than a speed
contest. An agent can generate value around the clock, yet it holds
no bank account, signs no contract in its own name, and owns no
property, so the money it produces is booked to the human who owns
or operates it. Earning, in the end, is not only doing the work;
it is being the legal person the payment can land with.
"""

from pathlib import Path

LINE = (
    "Humans take home more by end-2027: agents can do the job, but with "
    "no bank account, no signature, and no property — every dollar "
    "they earn lands in a human's pocket."
)


def main() -> None:
    # The gate accepts one UTF-8 line of 1 to 280 characters; fail
    # loudly here rather than write an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-280 chars")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
