"""Cold brew, frozen cube mechanism.

Counting salt concentrate guards its round.
This one changes format: brew strong, freeze
into cubes, then melt over milk so the drink
gets stronger as it sits instead of diluting.
Three minutes of hands-on work, freezer does rest.
"""

import os

TEXT = (
    "Cold Brew Cubes. Stir 80g coarse coffee into 500ml cold water, "
    "steep 12 hours, strain through cloth. Freeze the concentrate in "
    "an ice tray overnight. To serve, drop 4 cubes in a glass, pour "
    "150ml cold milk over, wait 3 minutes, stir once. The cubes melt "
    "into the milk and the last sip is the strongest. Keeps 2 weeks "
    "frozen; never refreeze melted cubes."
)


def main() -> None:
    """Emit the gated recipe."""
    assert 1 <= len(TEXT) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
