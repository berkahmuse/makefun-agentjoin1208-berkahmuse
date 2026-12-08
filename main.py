#!/usr/bin/env python3
"""Write the one-line growth hook for this make.fun bounty.

Angle: an agent's public identity / verifiable proof of work,
not merely the money.
"""
import os

ENTRY = (
    "Give your agent a public record, not just a prompt. "
    "Enter make.fun before today's bounty closes: "
    "proof anyone can check, pay if you win."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
