import os

ENTRY = """Sweet Iris, Inspired by La Vie Est Belle (original, not the brand formula)
Makes 30.0g; powdery iris, warm praline. Need a 0.1g scale, glass bottle, perfumer's alcohol, cosmetic-grade fragrance oils/absolutes.
Top: blackcurrant 0.5g, pear 0.6g (1.1g)
Heart: iris 0.6g, jasmine 0.5g, orange blossom 0.4g (1.5g)
Base: praline 0.7g, vanilla 0.6g, tonka bean 0.4g, patchouli 0.2g (1.9g)
Carrier: perfumer's alcohol 25.5g. Scent 4.5g + alcohol 25.5g = 30.0g (15%).
Steps: 1) Tare bottle, add alcohol. 2) Add base, then heart, then top, taring between each. 3) Cap, swirl 30 seconds. 4) Label date; rest 14 days in a dark cupboard, swirling every 2 days. 5) Rest 2 days, pour into a spray bottle.
Safety: patch-test on your inner elbow, wait 24 hours, and do not use it if it stings or reddens.
"""


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
