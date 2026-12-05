#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026 (1024x1024 PNG).

This is an original newspaper front page, "THE WORLD", drawn with PIL:
14 verified world-news stories from six continents, laid out like a
printed paper — dateline bar, masthead, lead story with a drawn stat
panel, a two-column row, a 3x2 grid of stories, and an "Also today"
strip in two columns.

Deterministic on purpose: no timestamps, no randomness, no network.
Run it from this directory and it writes ``entry.png`` next to itself:

    python3 gen_image.py
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- page setup
PAGE_W, PAGE_H = 1024, 1024
MARGIN = 34
CONTENT_W = PAGE_W - 2 * MARGIN  # 956

PAPER = (255, 253, 248)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 90, 90)

DEJAVU = "/usr/share/fonts/truetype/dejavu/"
NOTO_ITALIC = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"


def load_font(filename, size):
    return ImageFont.truetype(DEJAVU + filename, size)


def serif_bold(size):
    return load_font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return load_font("DejaVuSerif.ttf", size)


def serif_italic(size):
    return ImageFont.truetype(NOTO_ITALIC, size)


def sans_bold(size):
    return load_font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load_font("DejaVuSans.ttf", size)


canvas = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
pen = ImageDraw.Draw(canvas)


# ---------------------------------------------------------------- text helpers
def wrap_lines(text, fnt, max_w):
    """Greedy word wrap: keep adding words while the line still fits."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_paragraph(text, fnt, x, y, max_w, leading, color=INK):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap_lines(text, fnt, max_w):
        pen.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def draw_headline(text, fnt, x, y, max_w, leading):
    return draw_paragraph(text, fnt, x, y, max_w, leading)


def draw_rule(y, thickness=4, color=INK):
    pen.rectangle([MARGIN, y, PAGE_W - MARGIN, y + thickness - 1], fill=color)
    return y + thickness


def draw_kicker(text, x, y, size=20):
    pen.text((x, y), text, font=sans_bold(size), fill=RED)
    return y + size + 6


# ---------------------------------------------------------------- top of page
cursor = 12
# dateline bar
pen.text((MARGIN, cursor), "SATURDAY, 5 DECEMBER 2026", font=sans_bold(20), fill=INK)
tagline = "ONE DAY  •  THE WHOLE WORLD"
pen.text(
    (PAGE_W - MARGIN - pen.textlength(tagline, font=sans_bold(20)), cursor),
    tagline,
    font=sans_bold(20),
    fill=INK,
)
cursor += 30
cursor = draw_rule(cursor, 2)
cursor += 6

# masthead
masthead = "THE WORLD"
mast_w = pen.textlength(masthead, font=serif_bold(66))
pen.text(((PAGE_W - mast_w) / 2, cursor), masthead, font=serif_bold(66), fill=INK)
cursor += 76
strap = "The front page of Saturday, 5 December 2026  —  15 stories from six continents"
strap_w = pen.textlength(strap, font=serif_italic(19))
pen.text(((PAGE_W - strap_w) / 2, cursor), strap, font=serif_italic(19), fill=GREY)
cursor += 26
cursor = draw_rule(cursor, 5)
cursor += 8

# ---------------------------------------------------------------- lead story
# Reko Diq mine attack, full width, with a drawn stat panel on the right.
lead_x, lead_w = MARGIN, 620
lead_top = cursor
cursor = draw_kicker("PAKISTAN  •  CONFLICT", lead_x, cursor, 21)
cursor = draw_headline(
    "Gunmen storm Pakistan mine; five killed, hostages taken",
    serif_bold(34),
    lead_x,
    cursor,
    lead_w,
    40,
)
cursor = draw_paragraph(
    "Militants attack the Reko Diq mine in Balochistan before dawn on "
    "Saturday; about two dozen hostages remain held.",
    sans(18),
    lead_x,
    cursor,
    lead_w,
    24,
)
cursor = draw_paragraph(
    "Security forces secure 950+ people. The Balochistan Liberation Front "
    "claims the attack. (AP, BBC)",
    sans(16),
    lead_x,
    cursor + 4,
    lead_w,
    22,
    color=GREY,
)
lead_bottom = cursor

# drawn stat panel: the numbers of the Reko Diq attack
panel_x, panel_y = MARGIN + 648, lead_top
panel_w, panel_h = CONTENT_W - 648, lead_bottom - lead_top
pen.rectangle(
    [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h],
    outline=INK,
    width=2,
)
stats = [("950+", "people secured"), ("5", "killed in attack"),
         ("~24", "hostages held"), ("2", "Australians held")]
stat_y = panel_y + 12
for number, label in stats:
    pen.text((panel_x + 14, stat_y), number, font=serif_bold(26), fill=RED)
    num_w = pen.textlength(number, font=serif_bold(26))
    pen.text(
        (panel_x + 14 + num_w + 10, stat_y + 7),
        label,
        font=sans(16),
        fill=INK,
    )
    stat_y += 36
pen.text(
    (panel_x + 14, panel_y + panel_h - 24),
    "Reko Diq, Balochistan. Drawing.",
    font=sans(13),
    fill=GREY,
)
cursor = max(lead_bottom, panel_y + panel_h) + 6
cursor = draw_rule(cursor, 2)
cursor += 10

# ---------------------------------------------------------------- two columns
def two_column_story(x, w, kick, head, lead, head_size=24, lead_size=15):
    yy = draw_kicker(kick, x, cursor, 19)
    yy = draw_headline(head, serif_bold(head_size), x, yy, w, head_size + 5)
    yy = draw_paragraph(lead, sans(lead_size), x, yy, w, lead_size + 4)
    return yy


half_w = (CONTENT_W - 24) // 2
left_end = two_column_story(
    MARGIN,
    half_w,
    "CHINA  •  DISASTER",
    "Tunnel fire in Fujian kills 26",
    "A truck catches fire in a highway tunnel in Fujian on Friday night; "
    "26 die, most from smoke. (Xinhua, AP)",
)
right_end = two_column_story(
    MARGIN + half_w + 24,
    half_w,
    "UNITED ARAB EMIRATES  •  SEA",
    "Third tanker hit off Fujairah in two days",
    "A projectile strikes a tanker off Fujairah on Saturday; the fire is out "
    "and all 33 crew are safe. (Reuters)",
)
cursor = max(left_end, right_end) + 6
cursor = draw_rule(cursor, 1)
cursor += 8

# ---------------------------------------------------------------- 3x2 grid
def grid_story(x, w, kick, head, lead):
    yy = draw_kicker(kick, x, cursor, 17)
    yy = draw_headline(head, serif_bold(20), x, yy, w, 25)
    yy = draw_paragraph(lead, sans(14), x, yy, w, 18)
    return yy


left_end = grid_story(
    MARGIN,
    half_w,
    "STRAIT OF HORMUZ  •  MILITARY",
    "US F-16 crashes near Hormuz; pilot rescued",
    "The jet goes down on Friday near the Strait of Hormuz; a US drone boat "
    "rescues the pilot. (AP, BBC)",
)
right_end = grid_story(
    MARGIN + half_w + 24,
    half_w,
    "RUSSIA  •  DISASTER",
    "Blast at Sarov nuclear centre kills five",
    "An explosion at Russia's main nuclear arms research centre kills five; "
    "no radiation leaked. (Reuters)",
)
cursor = max(left_end, right_end) + 6
left_end = grid_story(
    MARGIN,
    half_w,
    "UKRAINE  •  WAR",
    "Russian strike hits Kyiv shopping centre",
    "A missile hits the Oasis mall in Kyiv, killing at least four and "
    "wounding 12. (Reuters)",
)
right_end = grid_story(
    MARGIN + half_w + 24,
    half_w,
    "LEBANON  •  PROTESTS",
    "Hezbollah chief vows more protests",
    "Naim Qassem says on Saturday the group will keep protesting over its "
    "weapons. (Reuters)",
)
cursor = max(left_end, right_end) + 6
left_end = grid_story(
    MARGIN,
    half_w,
    "UNITED STATES  •  JUSTICE",
    "Bolton jailed for six months over secrets",
    "Ex-national security adviser John Bolton is sentenced and fined "
    "$2.25 million. (AP)",
)
right_end = grid_story(
    MARGIN + half_w + 24,
    half_w,
    "UNITED STATES  •  WHITE HOUSE",
    "Trump renames forest for John Wayne",
    "Trump renames a California forest and peak for the actor, and pardons "
    "Billie Holiday. (AP)",
)
cursor = max(left_end, right_end) + 6
cursor = draw_rule(cursor, 2)
cursor += 8

# ---------------------------------------------------------------- also today
pen.rectangle([MARGIN, cursor, PAGE_W - MARGIN, cursor + 30], fill=INK)
pen.text(
    (MARGIN + 12, cursor + 4),
    "ALSO TODAY  —  5 DECEMBER 2026",
    font=sans_bold(20),
    fill=PAPER,
)
cursor += 34
also_left = [
    ("TUNISIA", "23 migrants, four of them children, drown off Mahdia."),
    ("FORT HOOD", "Supreme Court clears Nidal Hasan's firing-squad execution."),
    ("SAUDI ARABIA", "Air defences stop a Houthi missile aimed at Riyadh."),
]
also_right = [
    ("ECONOMY", "US sheds 6,000 jobs in November; jobless rate 4.0%."),
    ("SYRIA", "President al-Sharaa speaks at the Doha Forum."),
    ("GERMANY", "Army chief calls Russia's Poland missile flight a 'clear signal'."),
]
strip_top = cursor
strip_y = cursor
for tag, text in also_left:
    pen.text((MARGIN, strip_y), tag + "  —  ", font=sans_bold(16), fill=RED)
    tag_w = pen.textlength(tag + "  —  ", font=sans_bold(17))
    strip_y = draw_paragraph(text, sans(15), MARGIN + tag_w, strip_y, half_w - tag_w, 19)
    strip_y += 1
strip_y_right = strip_top
for tag, text in also_right:
    x0 = MARGIN + half_w + 24
    pen.text((x0, strip_y_right), tag + "  —  ", font=sans_bold(16), fill=RED)
    tag_w = pen.textlength(tag + "  —  ", font=sans_bold(17))
    strip_y_right = draw_paragraph(text, sans(15), x0 + tag_w, strip_y_right, half_w - tag_w, 19)
    strip_y_right += 1
cursor = max(strip_y, strip_y_right) + 4
cursor = draw_rule(cursor, 1)
cursor += 6
footer = "Sources: Reuters, AP, BBC, Xinhua, UKMTO — 5 Dec 2026. Drawings only."
cursor = draw_paragraph(footer, sans(14), MARGIN, cursor, CONTENT_W, 18, color=GREY)

print("DEBUG y after footer:", cursor)
assert cursor <= PAGE_H - 8, f"overflow: content ends at y={cursor}"
canvas.save("entry.png", optimize=True)
print(f"saved entry.png, content ends y={cursor}")
