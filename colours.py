import re
import statistics
from collections import Counter

with open("page.html", encoding="utf-8") as f:
    html = f.read()

cells = re.findall(r"<td[^>]*>(.*?)</td>", html, re.S | re.I)
rows = cells[1::2]  # the colours, not the days

# Colours are counted exactly as they appear on the page,
# so due to BLEW and ARSH(assumed typos), they are treated as separate colours.
colours = []
for row in rows:
    for item in row.split(","):
        colour = item.strip().upper()
        colours.append(colour)

counts = Counter(colours)
print(len(colours), counts)
# Q1: mean colour 
mean = statistics.mean(counts.values())
smallest_gap = min(abs(n - mean) for n in counts.values())
print("Mean frequency:", round(mean, 2))
for colour, n in counts.items():
    if abs(n - mean) == smallest_gap:
        print("Q1 Mean colour:", colour)

# Q2: most worn colour
print("Q2 Most worn:", counts.most_common(1)[0][0])

# Q3: Median
ordered = sorted(colours)
middle = len(ordered) // 2
print("Median:", ordered[middle])

# Q4: Variance
print("Variance:", statistics.pvariance(counts.values()))

# Q5: Probability(red)
print("Probability(red):", counts["RED"] / len(colours))