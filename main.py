"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single exact lowest SOL price
in USD plus a short reason. Deterministic, stdlib only, no network.
"""

from pathlib import Path

# Grounded 02:43 WIB 9 Dec 2026 (CoinGecko): SOL $60.27, up 0.8% in 24h.
# The call: a few percent below spot. After a small bounce, profit-taking
# flushes weak longs down to the $57 support level before buyers return.
PRICE = "$57.40"

REASON = "profit-taking after the bounce flushes weak longs down to $57 support"


def main() -> None:
    line = f"SOL lowest {PRICE}: {REASON}."
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
