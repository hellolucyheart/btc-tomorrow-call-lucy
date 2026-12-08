#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one two-sentence Bitcoin call for tomorrow (9 Dec 2026) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call (built 8 Dec 2026 ~07:15 WIB, BTC ~$47,500):
direction up to $50,000, catalyst the Fed's 9 Dec decision, exact
invalidation a close below $45,000.

Price anchors, all verifiable at build time:
- BTC ~$47,507 (CoinGecko, 8 Dec ~07:15 WIB) / $47,455 (Finnhub,
  8 Dec 00:08 UTC); 7 Dec close $47,185, high $48,767.
- Washout low $40,833 on 5 Dec (largest weekly decline since June
  2022, -23% on the week); rebound +16% off that low.
- FOMC decision Wed 9 Dec 19:00 UTC: 25bp hike to 4.00-4.25%
  priced ~95% (CME FedWatch 94.9-95.6%), so the market trades the
  statement and 2027 guidance, not the hike itself.
- US spot BTC ETFs: $1.8bn net outflows in the week to 4 Dec,
  $6.2bn in November; $536m on 4 Dec alone (IBIT $528m).
- Bitfinex desk range for the week: $38,000-$50,000; support
  near $45,000 and $43,000.
- Why $45,000 as the kill level: it is the shelf the rebound held
  above on 7 Dec (low $45,868) — losing it on a close means the
  washout buyers have given the tape back to the sellers.

Blind round 1 of this contest cuts off at 2026-12-08T08:00:00Z
(15:00 WIB); this entry was built and submitted well before that.

Python standard library only; no network access.
"""

import os
import sys

ENTRY = (
    "From $47,500, Bitcoin pushes to $50,000 tomorrow as the Fed "
    "delivers its fully-priced 25bp hike and the relief bid carries "
    "the rebound off the $40,833 washout low through Monday's "
    "$48,767 high. The call is dead on a close below $45,000, which "
    "would confirm the $1.8bn weekly ETF outflow tape still rules."
)

MIN_CHARS = 1
MAX_CHARS = 400


def validate(text):
    """Gate: UTF-8 text of 1 to 400 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-400 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One or two sentences: split on ". " (period + space); a decimal
    # like 1.8bn must not count as a sentence break.
    sentences = [s for s in text.split(". ") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise ValueError(
            "entry must be one or two sentences, got %d" % len(sentences)
        )
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %s (%d characters)" % (out_path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
