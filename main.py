"""Bitcoin next-Friday prediction: one number, one reason.

Revised thesis: the first draft overweighted squeeze momentum. After an
eleven percent weekly climb back above the forty-eight thousand area
while sentiment still sits in extreme fear, the more durable driver is
under-positioned spot demand rather than another violent short squeeze.
Sellers who capitulated into fear leave thin offers overhead, but buyers
who missed the reclaim are likely to defend dips instead of chasing
vertically, so the forecast is trimmed to a steadier grind higher with
flows absorbing profit-taking on the way into next Friday.
"""

import os

PRICE = "$50,850"
REASON = (
    "under-positioned spot buyers defending the reclaim while extreme "
    "fear keeps sellers exhausted should let steady inflows absorb "
    "profit-taking and grind price higher into next Friday"
)


def build_line() -> str:
    """Combine the single predicted price with its single reason."""
    return f"Bitcoin will trade at {PRICE} next Friday because {REASON}."


def main() -> None:
    """Write the one-line entry to the output directory and print it."""
    line = build_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(output_path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
