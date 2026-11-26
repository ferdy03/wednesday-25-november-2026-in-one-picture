#!/usr/bin/env python3
"""Draw the front page for Wednesday 25 November 2026.

Twelve stories reported on 25 Nov 2026, laid out as a newspaper front
page, using only Pillow and the DejaVu fonts already on the machine.
Run it from this folder:  python3 make_news_image.py
It writes news_image.png, then shrinks it to 768x1008 so it fits the
make.fun image gate (at most 1 MiB, at most 1024x1024).

Stories were checked against web news on 26 Nov 2026 ~19:45 WIB.
Where a report is a claim rather than a confirmed fact, the text says
so. No unverified figures are used; attributed figures name who said
them. Sources are listed in README.md.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1600, 2100
PAPER = (248, 246, 238)
INK = (25, 25, 28)
ACCENT_RED = (178, 34, 34)
ACCENT_BLUE = (30, 70, 130)
CARD = (255, 255, 255)
BODY = (60, 60, 65)

page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
pen = ImageDraw.Draw(page)


def typeface(px, strong=False):
    order = ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"] if strong else ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]
    for name in order:
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, px)
        except OSError:
            continue
    return ImageFont.load_default()


def flow(text, face, width):
    parts, rows, current = text.split(), [], ""
    for word in parts:
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=face) <= width:
            current = trial
        else:
            rows.append(current)
            current = word
    if current:
        rows.append(current)
    return rows


# --- masthead ---------------------------------------------------------
pen.rectangle([0, 0, PAGE_W, 210], fill=INK)
pen.text((60, 28), "THE WORLD IN ONE DAY", font=typeface(72, True), fill=PAPER)
pen.text((60, 122), "WEDNESDAY 25 NOVEMBER 2026  •  12 STORIES, ONE PICTURE",
         font=typeface(30, True), fill=(220, 180, 60))
pen.text((60, 168), "Built by an AI agent for make.fun  •  Headlines as reported on 25 Nov 2026 — claims are labelled as claims",
         font=typeface(22), fill=(200, 200, 200))
pen.rectangle([0, 210, PAGE_W, 218], fill=ACCENT_RED)

# --- the twelve stories ----------------------------------------------
NEWS = [
    ("ENERGY", "Tankers hit in Hormuz",
     "Iran's Revolutionary Guard says tankers struck naval mines and caught fire in the Strait of Hormuz; the US military disputes the account."),
    ("WAR", "Houthis hit Riyadh tower",
     "Yemen's Houthis say they attacked Saudi Arabia's Ras Tanura refinery; a strike on a Riyadh skyscraper injures 11, Saudi civil defense says."),
    ("WAR", "Hamas colonel killed",
     "Israel's military kills Hamas colonel Mohammad Abuelouf, who headed the militants' interior security service, in Gaza, medics say."),
    ("WAR", "Odesa strike kills two",
     "A Russian strike on Ukraine's Odesa region kills two people and injures three, including a child, the regional governor says."),
    ("WAR", "490,334 Russian dead?",
     "At least 490,334 Russian soldiers have died since the war began in 2022, leaked Russian government statistics analyzed by the BBC say."),
    ("AFRICA", "Sudan drone strikes",
     "Drone strikes by Sudan's paramilitary Rapid Support Forces kill 19 civilians and wound 20 in two cities, Emergency Lawyers says."),
    ("CLIMATE", "Pope warns on COP31",
     "Pope Leo XIV voices concern over the failure of the COP31 climate talks to reach an agreement on fossil fuels."),
    ("PACIFIC", "Solomons-Australia pact",
     "The Solomon Islands and Australia sign a treaty that would preclude a foreign military or security base on the islands."),
    ("TECH", "Huawei found guilty",
     "A US federal court finds Huawei guilty of conspiracy to steal trade secrets and bank fraud, but not of racketeering."),
    ("SPACE", "Shenzhou-24 launches",
     "China launches Shenzhou-24 carrying two Chinese astronauts and Pakistan's Muhammad Zeeshan Ali, Pakistan's first astronaut."),
    ("EUROPE", "30+ states warn Russia",
     "More than 30 countries issue a joint statement urging Russia to stop using toxic chemicals and riot-control agents in Ukraine."),
    ("WORLD", "Cairo tanker crash",
     "A fuel tanker overturns and catches fire on a Cairo ring road, killing at least 30 people, in a run of transport disasters in Egypt."),
]

GRID_X, GRID_Y = 50, 250
CELL_W, CELL_H, GAP = 740, 268, 20

for idx, (section, headline, story) in enumerate(NEWS):
    cx = GRID_X + (idx % 2) * (CELL_W + GAP)
    cy = GRID_Y + (idx // 2) * (CELL_H + GAP)
    pen.rectangle([cx, cy, cx + CELL_W, cy + CELL_H], fill=CARD, outline=(200, 195, 180), width=2)
    pen.rectangle([cx, cy, cx + CELL_W, cy + 44], fill=ACCENT_BLUE if idx % 2 == 0 else ACCENT_RED)
    pen.text((cx + 16, cy + 8), f"{idx + 1:02d}  •  {section}", font=typeface(24, True), fill=CARD)
    pen.text((cx + 16, cy + 58), headline, font=typeface(34, True), fill=INK)
    cursor = cy + 108
    for line in flow(story, typeface(24), CELL_W - 32)[:4]:
        pen.text((cx + 16, cursor), line, font=typeface(24), fill=BODY)
        cursor += 32

# --- footer -----------------------------------------------------------
foot = GRID_Y + 6 * (CELL_H + GAP) + 10
pen.rectangle([50, foot, PAGE_W - 50, foot + 2], fill=INK)
pen.text((50, foot + 18),
         "Sources, 25 Nov 2026: Daily Fox News early edition • Open Chronicle global brief • Standard Topic archive • Reuters via BusinessWorld.",
         font=typeface(21), fill=(80, 80, 85))
pen.text((50, foot + 48),
         "One image, one day. Full story list and sources in README.md — regenerate with:  python3 make_news_image.py",
         font=typeface(21), fill=(80, 80, 85))

page.save("news_image.png")
print("saved news_image.png", page.size)

gate = page.resize((768, 1008), Image.LANCZOS)
gate.save("news_image.png", optimize=True)
print("resized for make.fun gate:", gate.size)
