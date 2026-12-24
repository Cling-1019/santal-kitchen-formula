import os

TEXT = """Kitchen Santal, inspired-by formula (100 g concentrate)
Top: cardamom oil 6 g, violet leaf absolute 2 g, bergamot oil 4 g.
Heart: iris butter 8 g, papyrus oil 5 g, ambroxan 18 g.
Base: sandalwood oil 30 g, cedarwood oil 14 g, leather accord 6 g, musk ketone 7 g.
Dilution: blend 20 g concentrate into 80 g perfumer's alcohol for an eau de parfum.
Method: weigh the base first, stir in the heart, then the top; rest the sealed
bottle in a dark cupboard for 14 days, shaking gently every second day, then filter.
Safety: patch-test on the inner elbow for 24 hours before wearing; keep away
from eyes, broken skin, children and open flame; stop use if irritation appears."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
