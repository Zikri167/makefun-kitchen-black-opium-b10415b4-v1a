#!/usr/bin/env python3
"""Write an original inspired-by kitchen perfumery recipe."""

import os

RECIPE = """BLACK OPIUM-INSPIRED PERFUME (original DIY, not proprietary)
30.0g batch, ~18% concentrate. Weigh on 0.01g scale.
TOP 0.50g: pear accord 0.30; pink pepper oil 10% in DPG 0.20.
HEART 0.90g: jasmine absolute 10% in DPG 0.50; orange blossom absolute 10% in DPG 0.40.
BASE 4.00g: coffee CO2 extract 2.00; vanilla oleoresin 1.00; patchouli oil 0.50; cedarwood oil 0.50.
Concentrate 5.40g + perfumer's alcohol (96%) 24.60g = 30.00g.
Warm oleoresin in hand until pourable. Tare amber bottle; mix base, swirl; add heart, then top. Add alcohol slowly, cap, shake 30s, label/date. Coffee leads: dark, bitter, roasted; vanilla only rounds edges, never sweetens into dessert. Restrained pear/florals; patchouli/cedar ground without swallowing coffee.
Macerate dark/cool 3 weeks: shake daily week 1, then every 3 days. Rest 3 days, chill 2h, paper-filter if cloudy; rest 48h.
Patch test inner elbow; wait 24-48h; stop if redness/itch/burning. Flammable; avoid eyes/broken skin."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
