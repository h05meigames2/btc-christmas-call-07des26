"""Christmas Day Bitcoin Call entry.

Writes a short, reasoned Bitcoin outlook (baked-in text, no network)
to /output/entry.txt for make.fun bounty
u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.
"""

import os

ENTRY = """Bitcoin trades near $46,859, up 5.7% in 24 hours after a brutal month: $75,776 thirty days ago, $59,552 a week ago, a 38% drawdown to a 30-day low of $43,042. One green day does not erase a month of selling; this is a relief rally inside a downtrend, not a confirmed bottom.

What decides Christmas Day: first, spot ETF flows. A month of outflows drove the slide; sustained inflows are the fastest route above $55,000. Second, thin holiday liquidity amplifies moves both ways: losing $43,042 accelerates toward $38,000, while holding $46,000 keeps a grind toward $55,000 open.

Call: $52,000 on Christmas Day, range $44,000-$58,000, confidence 55%.

Assumes no new macro shock and easing ETF outflows. Wrong if BTC closes below $43,042 (expect $38,000) or above $60,000 (year-end risk rally)."""

def main():
    # The gate allows 1-800 UTF-8 characters; fail loudly instead of
    # shipping an entry the scorer would mark invalid.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"entry is {len(text)} characters, gate allows 1-800")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
