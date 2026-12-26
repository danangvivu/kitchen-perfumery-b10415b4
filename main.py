import os

ENTRY = """Black Opium-inspired EDP 50.0g, 20% oils
Cosmetic oils/absolutes only, no food extracts; gloves, ventilate, no flame. Tare amber glass, 0.01g scale.
Base g/%: vanilla absolute 3.0/6.0 (sweet anchor), patchouli 0.9/1.8, cedarwood 1.0/2.0.
Heart: black coffee CO2 1.4/2.8 (bitter, under vanilla: dark gourmand, not cafe), jasmine 1.6/3.2, orange blossom 1.0/2.0.
Top: pear accord 0.8/1.6, pink pepper 0.3/0.6 (potent, least).
Oils 10.0g + perfumer alcohol 96% 40.0g = 50.0g. Weigh base/heart/top, swirl each; reads 4.9/8.9/10.0g. Rest 24h, alcohol in 3 pours, label/date.
Macerate 4wk cool/dark, shake daily wk1, weekly after. Rest 48h; cloudy? filter once; cure 1wk. Strip: coffee first, vanilla by 30min, present 6h.
Cap: oil <= IFRA leave-on max x 50g (2% = 1.0g); lower? cut oil, top alcohol to 50.0g. Patch-test 1 spray inner elbow 48h; stop if red/itchy. Never neat; eyes/broken skin, heat/children.
Fix: too sweet +0.2g coffee, rest 3d; too bitter +0.3g vanilla, rest 1wk.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
