#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

Entry for make.fun competition
u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe
("Bitcoin Prediction Price Tomorrow").

The program writes one short forecast text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The forecast is grounded in live market data fetched on 5 December 2026
(~09:40 UTC, CoinGecko public API):

  * BTC/USD: $44,516, down 12.65% in the last 24h.
  * Daily closes: 29 Nov $59,331 -> 30 Nov $59,963 -> 1 Dec $59,552
    -> 2 Dec $59,633 -> 3 Dec $58,890 -> 4 Dec $52,886 -> 5 Dec ~$44,500.
    A ~25% slide in five days.
  * Hourly tape on 4-5 Dec: $51,929 high, then a steady slide through
    $48,967 (19:00 UTC) and $48,011 (22:00 UTC) to $44,029 at 01:00 UTC
    on 5 Dec, 24h low $43,303. Since then the price has consolidated
    around $44,000-$44,900 for ~8 hours: the freefall has paused, but
    the bounce stalled below $45,000 and sellers remain in control.

Call: the grind lower continues into the 6 December close. $42,800 sits
inside the $42,000-$43,000 zone, roughly 4% below the 5 December level,
consistent with the pace of the slide once the overnight break of
$45,000 is counted. A reclaim of $48,000 (the level lost on 4 Dec
evening) would invalidate the call.

The text is fixed and deterministic: the grader runs this program with
no network, so the forecast is baked in here rather than fetched live.
"""

import os
import sys

FORECAST = (
    "Bitcoin closes 6 Dec at $42,800. After sliding $59,900 to $44,500 "
    "in five days and breaking $45,000 overnight, the bounce stalled at "
    "$44,900 with sellers still in control. That leaves $42,000-$43,000 "
    "as the next stop by the close. Wrong if BTC reclaims $48,000."
)


def main() -> int:
    text = FORECAST
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space.
    assert 1 <= len(text) <= 280, "forecast length %d out of gate" % len(text)
    assert text.strip(), "forecast is blank"
    assert text == text.encode("utf-8").decode("utf-8"), "not valid UTF-8"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)
    # Read it back: the graded artifact must be exactly the forecast.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "written entry.txt does not match forecast"
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
