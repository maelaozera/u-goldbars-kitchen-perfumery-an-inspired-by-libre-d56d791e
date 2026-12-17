import os

lines = [
    "Lavender After Light: one 30g bottle, an original inspired-by Libre blend, not the proprietary formula.",
    "Top: mandarin 0.60g, lavender 0.50g, blackcurrant 0.20g, petitgrain 0.30g.",
    "Heart: lavender 0.40g, orange blossom 0.70g, jasmine 0.50g.",
    "Base: musk 0.50g, vanilla 0.40g, cedar 0.30g, ambergris accord 0.10g.",
    "Carrier: perfumer's alcohol 25.50g. Total 30.00g. Use fragrance oils/absolutes.",
    "Mix: on a 0.01g scale, weigh base, heart, then top into a clean glass; add alcohol, swirl 1 minute, funnel into a spray bottle, shake gently.",
    "Macerate: cap, keep dark and cool 14 days, shake daily the first week, rest 2 days, then spray.",
    "Patch test: dab on inner elbow, wait 24 hours; do not use if red or itchy. Keep from eyes and flames.",
]

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
