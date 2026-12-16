import os

ENTRY = """Kitchen Bleu, inspired by Bleu de Chanel (not the original). Makes 30.0g: 6.0g fragrance oils (20%) + 24.0g perfumer's alcohol.
Top: lemon 1.2g, mint 0.4g. Heart: grapefruit 1.0g, ginger 0.6g. Base: cedarwood 1.2g, sandalwood 1.0g, incense 0.6g. Oils total 6.0g.
On a 0.1g kitchen scale, weigh the base oils into a clean glass cup first, then the heart, then the top; swirl. Pour in the alcohol slowly, stirring. Funnel into a dark glass spray bottle, cap it, and label it with the date.
Macerate 14 days in a cool, dark cupboard. Shake gently once a day for the first week, then leave it alone. Store away from heat and sun.
Patch test: dab 1 drop inside your elbow and wait 24 hours; stop if it itches or reddens. Keep off eyes and broken skin.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
