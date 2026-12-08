import os

# Christmas Day 2026 BTC call: fear washout, ETF flows, thin holiday book.
TEXT = (
    "BTC trades near $47,200 after a fearful washout, sentiment in single "
    "digits: that usually marks seller exhaustion, not a fresh leg down. "
    "Into Christmas 2026, three drivers matter. Spot-ETF flows: tax-loss "
    "selling fades while allocators rebalance, so modest net inflows meet "
    "a thin holiday book. Supply: post-halving issuance is low and "
    "exchange balances keep drifting down, leaving little coin for sale "
    "near support. Macro: a soft inflation print pulling real yields "
    "lower gives risk assets room, and BTC is its highest-beta expression. "
    "The bear case is hot inflation lifting yields and breaking $44,000. "
    "Base case: fear unwinds in a grinding recovery. My call: BTC closes "
    "Christmas Day 2026 at $54,500, range $49,000-$61,000, confidence 55%."
)


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
