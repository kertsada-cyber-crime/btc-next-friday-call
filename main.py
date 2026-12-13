"""Bitcoin Next Friday: One Number, One Reason.

Writes a single-line BTC price call for next Friday (18 December 2026)
to entry.txt inside MAKEFUN_OUTPUT_DIR. Stdlib only.

Call basis (13 Dec 2026, live ~$47,800): spot ETF inflows just ended a
six-week outflow streak while BTC reclaimed $48,000; target $49,200 is
~3% above spot, above the $48,300 resistance but below $50,000.
"""

import os

CALL = (
    "$49,200 next Friday \u2014 spot ETF inflows just ended a six-week "
    "outflow streak while BTC holds above $48,000."
)


def main():
    assert 1 <= len(CALL) <= 160, "call must be 1-160 characters"
    assert "\n" not in CALL, "call must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
