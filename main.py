"""Rouge 540 homebrew: prints an original inspired-by home recipe.

The recipe is built only from the public note list (saffron, jasmine,
amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan, oakmoss).
It is not the commercial formula. Amounts are for one 30 ml bottle at
20% concentrate strength, and every millilitre figure adds up.
"""

from pathlib import Path

RECIPE = """ROUGE AT HOME (original inspired-by blend) - 30ml at 20%
Buy as 10% dilutions in DPG from a perfumery supplier: ambroxan, ethyl
maltol, jasmine sambac, saffron tincture, fir balsam, oakmoss,
synthetic ambergris; plus neat Iso E Super, Hedione, Atlas cedarwood,
perfumer's alcohol.
Concentrate (6.00ml): ambroxan 2.10, Iso E Super (amberwood) 1.20,
ethyl maltol (sugar sweetness) 0.60, Hedione 0.60, jasmine 0.30,
saffron 0.30, fir balsam 0.30, cedarwood 0.30, oakmoss 0.15,
ambergris 0.15.
In amber glass add base first (ambroxan, ambergris, oakmoss, fir,
cedar), then heart (Iso E, Hedione, jasmine), last saffron and ethyl
maltol. Swirl, rest 48h. Add 24ml perfumer's alcohol (6+24=30ml, 20%),
cap, macerate 4 weeks dark/cool, shaking daily in week 1. Settled when
a blotter gives one sweet amber cloud, saffron no longer medicinal;
if harsh, wait 2 wks more.
Patch-test 24h; 2 sprays max, ambroxan projects hard. Store dark, away
from heat/flame; never ingest, keep off broken skin. ~US$20/30ml."""


def main() -> None:
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
