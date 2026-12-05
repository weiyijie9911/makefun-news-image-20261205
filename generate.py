#!/usr/bin/env python3
"""Generate three candidate images summing up 5 December 2026 world news.

All news items were verified against public reporting on 2026-12-05
(AP, Reuters, WSJ, CNN, SCMP, The Straits Times, The Manila Times).
No network access is used here; the data below is baked in.
Output: 1024x1024 PNG files.

First drafts (v1/v2/v3) had layout overflow; these fixed versions
(v1f/v2f/v3f) shorten summaries/headlines so nothing is clipped or
overlapping. See README.md for the comparison.

QA round 2026-12-05 (independent re-check) found two more v2 defects
and fixed them here: the SPACE & SECURITY headline was silently cut
to two lines, dropping the word "test" (headline shortened so it
fits whole), and the 2x3 grid left the sixth cell empty (the ASIA
story now spans the full width of the third row). A fit_lines()
guard now fails loudly instead of silently truncating any text.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "candidates")
os.makedirs(OUT, exist_ok=True)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

DATE_LINE = "SATURDAY, 5 DECEMBER 2026"

# (tag, headline, summary, short summary (<= ~95 chars), source)
STORIES = [
    ("MIDDLE EAST", "F-16 down near Strait of Hormuz; pilot rescued by drone boat",
     "The US jet went down off Oman during the war with Iran. CENTCOM says the pilot "
     "is in good condition; the cause is under investigation and early signs point "
     "to a possible shoot-down.",
     "The jet went down off Oman; the pilot is safe. Cause under investigation.",
     "AP / WSJ / CNN"),
    ("DIPLOMACY", "Putin set to skip Trump-hosted G20 summit in Florida",
     "Trump said he does not expect the Russian leader at this month's summit; "
     "Moscow is set to send a top official instead.",
     "Trump doesn't expect him in Florida; Moscow sends a top official.",
     "AP / Straits Times"),
    ("SPACE & SECURITY", "China fired satellite weapon at missile in unprecedented test",
     "Beijing attempted to shoot down a missile launched from Earth with a weapon "
     "fired from an orbiting satellite in October, sources say — a first.",
     "Beijing tried to down a missile with an orbital weapon in October.",
     "Reuters"),
    ("ECONOMY", "Christine Lagarde named next World Economic Forum chair",
     "The outgoing European Central Bank president will take over as chief of the "
     "Davos forum, the WEF announced.",
     "The outgoing ECB chief takes over the Davos forum.",
     "SCMP / Straits Times"),
    ("RUSSIA", "Five dead after fire at Russian nuclear arms research centre",
     "The blast at the nuclear weapons research facility killed five people, "
     "authorities said.",
     "Blast at the nuclear weapons site killed five, officials said.",
     "SCMP"),
    ("ASIA", "Riots over Papua self-rule kill 62 in Indonesia",
     "Unrest over self-rule in Papua left 62 people dead, officials reported.",
     "Unrest over self-rule left 62 dead, officials said.",
     "Manila Times"),
]

# short headlines for tight columns (v1)
HEAD_SHORT = [
    "F-16 down near Strait of Hormuz; pilot rescued by drone boat",
    "Putin to skip Trump-hosted G20 in Florida",
    "China tested a satellite weapon on a missile",
    "Lagarde named next WEF chair",
    "Five dead in blast at Russian nuclear centre",
    "Papua self-rule riots kill 62 in Indonesia",
]

ALSO = [
    "Warren Buffett buried in a small private ceremony on Dec 3, his son told AP.",
    "Kim Jong-un returns to North Korea after a trip to China; Xi says ties will tighten.",
    "US economy shed 6,000 jobs in November, missing expectations.",
]

FOOTER = "Sources: AP, Reuters, WSJ, CNN, SCMP, The Straits Times, The Manila Times"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def fit_lines(draw, text, fnt, max_w, max_lines, what):
    """Wrap text; fail loudly if it needs more than max_lines lines.

    Silent truncation (slicing wrapped lines) once dropped the word
    'test' from a headline in v2f. Never slice again.
    """
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise ValueError(f"{what} needs {len(lines)} lines (max {max_lines}): {text!r}")
    return lines


# ---------------------------------------------------------------- V1 fixed: Front page
def render_v1():
    W = H = 1024
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    mx = 52
    d.text((mx, 30), "THE WORLD IN BRIEF", font=font(SERIF, 54), fill="black")
    d.text((mx, 100), DATE_LINE, font=font(SANS_B, 23), fill="#B00000")
    d.rectangle([mx, 140, W - mx, 146], fill="black")
    d.rectangle([mx, 150, W - mx, 154], fill="#B00000")

    y = 172
    tag, head, summ, short, src = STORIES[0]
    d.text((mx, y), "LEAD  ·  " + tag, font=font(SANS_B, 20), fill="#B00000")
    y += 32
    hl = wrap(d, head, font(SERIF, 40), W - 2 * mx)
    y = draw_lines(d, mx, y, hl, font(SERIF, 40), "black", 49)
    y += 6
    sl = wrap(d, summ, font(SANS, 23), W - 2 * mx)
    y = draw_lines(d, mx, y, sl, font(SANS, 23), "#222222", 30)
    y += 4
    d.text((mx, y), "— " + src, font=font(SANS, 19), fill="#666666")
    y += 36
    d.line([mx, y, W - mx, y], fill="#999999", width=2)
    y += 22

    col_w = (W - 2 * mx - 36) // 2
    tops = []
    for ci, idxs in enumerate(((1, 2, 3), (4, 5))):
        cx = mx + ci * (col_w + 36)
        cy = y
        for i in idxs:
            tag, head, summ, short, src = STORIES[i]
            d.text((cx, cy), tag, font=font(SANS_B, 17), fill="#B00000")
            cy += 24
            hl = wrap(d, HEAD_SHORT[i], font(SANS_B, 24), col_w)
            cy = draw_lines(d, cx, cy, hl, font(SANS_B, 24), "black", 29)
            cy += 3
            sl = wrap(d, short, font(SANS, 19), col_w)
            cy = draw_lines(d, cx, cy, sl, font(SANS, 19), "#333333", 24)
            cy += 16
        tops.append(cy)
    y = max(tops) + 6
    d.line([mx, y, W - mx, y], fill="#999999", width=2)
    y += 16
    d.text((mx, y), "ALSO:  Buffett buried Dec 3  ·  Kim returns from China  ·  "
           "US jobs −6,000 in Nov.", font=font(SANS_B, 19), fill="black")
    d.rectangle([mx, H - 58, W - mx, H - 56], fill="#999999")
    d.text((mx, H - 46), FOOTER, font=font(SANS, 16), fill="#666666")
    img.save(os.path.join(OUT, "v1f_frontpage.png"))
    print("v1f saved")


# ---------------------------------------------------------------- V2 fixed: Bold dark grid
def render_v2():
    W = H = 1024
    NAVY = "#0D1B2E"
    AMBER = "#F5A623"
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    mx = 44
    d.text((mx, 30), "WORLD NEWS", font=font(SANS_B, 66), fill="white")
    d.text((mx, 108), DATE_LINE + "  ·  THE DAY IN ONE IMAGE",
           font=font(SANS_B, 22), fill=AMBER)
    d.rectangle([mx, 152, W - mx, 156], fill=AMBER)

    y = 176
    d.rounded_rectangle([mx, y, W - mx, y + 234], radius=18, fill="#1B2F4A",
                        outline=AMBER, width=3)
    tag, head, summ, short, src = STORIES[0]
    d.text((mx + 28, y + 18), "LEAD  ·  " + tag, font=font(SANS_B, 20), fill=AMBER)
    hl = fit_lines(d, head, font(SANS_B, 34), W - 2 * mx - 56, 2, "lead headline")
    yy = draw_lines(d, mx + 28, y + 48, hl, font(SANS_B, 34), "white", 42)
    sl = fit_lines(d, summ, font(SANS, 21), W - 2 * mx - 56, 3, "lead summary")
    draw_lines(d, mx + 28, yy + 6, sl, font(SANS, 21), "#C9D4E3", 27)

    gy = y + 234 + 22
    gw = (W - 2 * mx - 20) // 2
    gh = 148
    colors = ["#E5484D", "#2F80ED", "#9B51E0", "#27AE60", "#F2994A"]
    # First four stories in a 2x2 grid; the fifth (ASIA) spans the full
    # width of the third row, so no grid cell is left empty.
    for i, (tag, head, summ, short, src) in enumerate(STORIES[1:5]):
        r, c = divmod(i, 2)
        x = mx + c * (gw + 20)
        yy0 = gy + r * (gh + 16)
        d.rounded_rectangle([x, yy0, x + gw, yy0 + gh], radius=14, fill="#16273D")
        d.rectangle([x, yy0, x + 8, yy0 + gh], fill=colors[i])
        d.text((x + 24, yy0 + 14), tag, font=font(SANS_B, 17), fill=colors[i])
        hl = fit_lines(d, head, font(SANS_B, 23), gw - 48, 2, f"card {i+1} headline")
        y_h = draw_lines(d, x + 24, yy0 + 40, hl, font(SANS_B, 23), "white", 28)
        sl = fit_lines(d, short, font(SANS, 17), gw - 48, 2, f"card {i+1} summary")
        draw_lines(d, x + 24, y_h + 6, sl, font(SANS, 17), "#C9D4E3", 22)
    # Full-width ASIA card (row 3) with the fuller verified toll detail.
    tag, head, summ, short, src = STORIES[5]
    yy0 = gy + 2 * (gh + 16)
    d.rounded_rectangle([mx, yy0, W - mx, yy0 + gh], radius=14, fill="#16273D")
    d.rectangle([mx, yy0, mx + 8, yy0 + gh], fill=colors[4])
    d.text((mx + 24, yy0 + 14), tag, font=font(SANS_B, 17), fill=colors[4])
    hl = fit_lines(d, head, font(SANS_B, 23), W - 2 * mx - 48, 1, "ASIA headline")
    draw_lines(d, mx + 24, yy0 + 40, hl, font(SANS_B, 23), "white", 28)
    wide_summ = ("Unrest over self-rule in Papua left 62 people dead, officials "
                 "reported; another 69 were injured and 11,000+ evacuated.")
    sl = fit_lines(d, wide_summ, font(SANS, 17), W - 2 * mx - 48, 2, "ASIA summary")
    draw_lines(d, mx + 24, yy0 + 74, sl, font(SANS, 17), "#C9D4E3", 22)
    ay = gy + 3 * (gh + 16) + 4
    d.text((mx, ay), "ALSO:  " + "   ·   ".join(
        ["Buffett buried Dec 3", "Kim returns from China", "US jobs −6,000 in Nov"]),
        font=font(SANS_B, 19), fill=AMBER)
    d.text((mx, H - 44), FOOTER, font=font(SANS, 15), fill="#7C8DA6")
    img.save(os.path.join(OUT, "v2f_boldgrid.png"))
    print("v2f saved")


# ---------------------------------------------------------------- V3 fixed: Clean brief
def render_v3():
    W = H = 1024
    BG = "#FAF7F0"
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 56
    d.rectangle([0, 0, W, 10], fill="#111111")
    d.text((mx, 28), "The day in world news", font=font(SERIF, 44), fill="#111111")
    d.text((mx, 88), DATE_LINE, font=font(SANS_B, 21), fill="#8A6D00")
    d.text((W - mx - 200, 88), "6 STORIES", font=font(SANS_B, 21), fill="#111111")
    d.line([mx, 126, W - mx, 126], fill="#111111", width=3)

    colors = ["#B00000", "#1D4ED8", "#6D28D9", "#047857", "#B45309", "#0E7490"]
    y = 146
    for i, (tag, head, summ, short, src) in enumerate(STORIES):
        d.ellipse([mx, y + 4, mx + 44, y + 48], fill=colors[i])
        d.text((mx + 15, y + 11), str(i + 1), font=font(SANS_B, 23), fill="white")
        x = mx + 62
        d.text((x, y), tag, font=font(SANS_B, 16), fill=colors[i])
        hl = wrap(d, head, font(SANS_B, 26), W - mx - x)
        yy = draw_lines(d, x, y + 22, hl, font(SANS_B, 26), "#111111", 31)
        sl = wrap(d, short, font(SANS, 19), W - mx - x)
        draw_lines(d, x, yy + 2, sl[:1], font(SANS, 19), "#444444", 24)
        y += 118
        if i < len(STORIES) - 1:
            d.line([mx, y - 12, W - mx, y - 12], fill="#D8D2C4", width=2)
    d.line([mx, y - 4, W - mx, y - 4], fill="#111111", width=3)
    y += 16
    d.text((mx, y), "Also: Buffett buried in a small ceremony · Kim returns from China · "
           "US jobs −6,000 in Nov.", font=font(SANS, 18), fill="#555555")
    d.text((mx, H - 44), FOOTER, font=font(SANS, 15), fill="#888888")
    img.save(os.path.join(OUT, "v3f_cleanbrief.png"))
    print("v3f saved")


if __name__ == "__main__":
    render_v1()
    render_v2()
    render_v3()
