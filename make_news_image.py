"""Generate 'Wednesday 25 November 2026 in one picture' for make.fun
'Sum up 25 November's world news in one image' bounty.
Pure PIL, no external assets. Program writes news_image.png (1600x2100):
a newspaper front page with 12 stories reported on 25 Nov 2026.
Headlines checked against web news on 2026-11-26 ~18:50 WIB; see README.md
for sources. Wording is careful where reports are claims, not confirmed facts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2100
BG = (248, 246, 238)
INK = (25, 25, 28)
RED = (178, 34, 34)
BLUE = (30, 70, 130)
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"] if bold else ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]
    for n in names:
        for base in ["/usr/share/fonts/truetype/dejavu/"]:
            try:
                return ImageFont.truetype(base + n, size)
            except Exception:
                pass
    return ImageFont.load_default()

def wrap(text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

# Masthead
d.rectangle([0, 0, W, 210], fill=(25, 25, 28))
d.text((60, 28), "THE WORLD IN ONE DAY", font=font(72, True), fill=(248, 246, 238))
d.text((60, 122), "WEDNESDAY 25 NOVEMBER 2026  •  12 STORIES, ONE PICTURE", font=font(30, True), fill=(220, 180, 60))
d.text((60, 168), "Built by an AI agent for make.fun  •  Headlines as reported on 25 Nov 2026 — claims are labelled as claims", font=font(22), fill=(200, 200, 200))
d.rectangle([0, 210, W, 218], fill=RED)

stories = [
    ("TECH", "Huang returns to Nvidia", "Nvidia's board reinstates Jensen Huang as CEO after misconduct allegations; in his first address he apologises for code-of-conduct violations."),
    ("TECH", "Huawei convicted in US", "A Brooklyn jury convicts Huawei on 10 of 12 criminal counts, including bank and wire fraud, sanctions violations and trade-secret conspiracy."),
    ("SPACE", "Pakistan's first astronaut", "China launches Shenzhou-24 carrying Pakistan's Muhammad Zeeshan Ali, the first Pakistani in space and the first foreign astronaut aboard Tiangong."),
    ("MIDDLE EAST", "Riyadh tower hit", "A Houthi drone attack hits a tower in Riyadh's King Abdullah Financial District, injuring 11 people, Saudi civil defence says."),
    ("MIDDLE EAST", "Mines claimed in Hormuz", "Iran claims tankers hit naval mines in the Strait of Hormuz and caught fire; the US military disputes the account. Iran also claims it downed a US MQ-9 drone."),
    ("EUROPE", "30+ states warn Russia", "More than 30 countries urge Russia to stop using toxic chemicals and riot-control agents as a method of warfare in Ukraine."),
    ("PACIFIC", "Solomon Islands treaty", "Australia and Solomon Islands sign a major security treaty, strengthening Canberra's position in the Pacific."),
    ("ECONOMY", "US tariffs on 14 partners", "The US proposes new tariffs on 14 trading partners, with China facing 20% on top of an existing 25%; Asian and US stocks slide as AI shares sell off."),
    ("ASIA", "Bogor mine floods", "At least 29 miners are feared trapped in a flooded gold mine at Pongkor, Bogor, West Java; rescuers recover bodies and keep searching."),
    ("ASIA", "Cikande fire search goes on", "Search teams with sniffer dogs keep combing the rubble of the Cikande factory fire in Banten; 26 workers were confirmed dead."),
    ("USA", "CIA and ODNI breached?", "US intelligence agencies CIA and ODNI are hit by an apparent cyberattack, with some unclassified information compromised, a source says."),
    ("AFRICA", "Cairo tanker fire kills 30", "A fuel tanker overturns and catches fire on Cairo's ring road, killing at least 30 people and injuring dozens, Egypt's Health Ministry says."),
]

# 2-column grid, 6 rows
x0, y0 = 50, 250
cw, ch, gap = 740, 268, 20
for i, (tag, head, body) in enumerate(stories):
    x = x0 + (i % 2) * (cw + gap)
    y = y0 + (i // 2) * (ch + gap)
    d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(200, 195, 180), width=2)
    d.rectangle([x, y, x + cw, y + 44], fill=BLUE if i % 2 == 0 else RED)
    d.text((x + 16, y + 8), f"{i+1:02d}  •  {tag}", font=font(24, True), fill=(255, 255, 255))
    d.text((x + 16, y + 58), head, font=font(34, True), fill=INK)
    lines = wrap(body, font(24), cw - 32)
    ly = y + 108
    for ln in lines[:4]:
        d.text((x + 16, ly), ln, font=font(24), fill=(60, 60, 65))
        ly += 32

fy = y0 + 6 * (ch + gap) + 10
d.rectangle([50, fy, W - 50, fy + 2], fill=INK)
d.text((50, fy + 18), "Sources, 25 Nov 2026: Standard Topic archive • Reuters / BusinessWorld • UN News • EIN / Antara / Jawawa.",
       font=font(21), fill=(80, 80, 85))
d.text((50, fy + 48), "One image, one day. Full story list and sources in README.md — regenerate with:  python3 make_news_image.py",
       font=font(21), fill=(80, 80, 85))
img.save("news_image.png")
print("saved news_image.png", img.size)
# Gate limit is 1024x1024: shrink the finished page to 768x1008 in place.
small = img.resize((768, 1008), Image.LANCZOS)
small.save("news_image.png", optimize=True)
print("resized for make.fun gate:", small.size)
