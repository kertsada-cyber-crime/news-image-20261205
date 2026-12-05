"""Generate the front page of THE WORLD for Saturday 5 December 2026.

A single deterministic 1024x1024 PNG newspaper front page, drawn with PIL.
All fifteen stories were verified against at least two trusted sources.
No network access, no randomness, no timestamps: running this twice
yields byte-identical PNGs.
"""

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 30
CONTENT = WIDTH - 2 * MARGIN

INK = (18, 18, 18)
PAPER = (252, 250, 244)
RULE = (18, 18, 18)
GREY = (90, 88, 82)
RED = (158, 28, 24)
SKY_TOP = (176, 208, 226)
SKY_LOW = (232, 222, 190)
HILL = (122, 102, 74)
HILL_FAR = (150, 138, 112)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill=INK, leading=1.28):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def rule(draw, x, y, width, thickness=2):
    draw.rectangle([x, y, x + width, y + thickness - 1], fill=RULE)


def kicker(draw, x, y, text, size=14):
    fnt = font(SANS_BOLD, size)
    draw.text((x, y), text.upper(), font=fnt, fill=RED)
    return y + int(size * 1.5)


def headline(draw, x, y, text, size, max_width, leading=1.08):
    fnt = font(SERIF_BOLD, size)
    return draw_wrapped(draw, x, y, text, fnt, max_width, leading=leading)


def body(draw, x, y, text, size, max_width, leading=1.32):
    fnt = font(SERIF, size)
    return draw_wrapped(draw, x, y, text, fnt, max_width, leading=leading)


def draw_mine_scene(draw, x, y, w, h):
    """A small drawn illustration: a copper-gold mine camp at dawn."""
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    inner_left, inner_top = x + 2, y + 2
    inner_right, inner_bottom = x + w - 2, y + h - 2
    # Dawn sky, two flat bands.
    mid = y + int(h * 0.45)
    draw.rectangle([inner_left, inner_top, inner_right, mid], fill=SKY_TOP)
    draw.rectangle([inner_left, mid, inner_right, inner_bottom], fill=SKY_LOW)
    # Low sun.
    sun_cx, sun_cy, sun_r = x + int(w * 0.78), y + int(h * 0.24), 26
    draw.ellipse([sun_cx - sun_r, sun_cy - sun_r,
                  sun_cx + sun_r, sun_cy + sun_r], fill=(224, 148, 52))
    # Far ridge and near ridge.
    draw.polygon([(inner_left, mid + 34), (x + int(w * 0.30), y + int(h * 0.16)),
                  (x + int(w * 0.55), mid + 30), (inner_right, y + int(h * 0.28)),
                  (inner_right, inner_bottom), (inner_left, inner_bottom)],
                 fill=HILL_FAR)
    draw.polygon([(inner_left, inner_bottom - 58),
                  (x + int(w * 0.28), y + int(h * 0.52)),
                  (x + int(w * 0.62), inner_bottom - 46),
                  (inner_right, inner_bottom - 70),
                  (inner_right, inner_bottom), (inner_left, inner_bottom)],
                 fill=HILL)
    # Mine headframe: a tapered tower with cross braces.
    base_y = inner_bottom
    tx, tw = x + int(w * 0.20), 74
    top_y = y + int(h * 0.30)
    draw.polygon([(tx, base_y), (tx + tw, base_y),
                  (tx + tw - 16, top_y), (tx + 16, top_y)], fill=(64, 58, 50))
    for i in range(4):
        yy = top_y + i * (base_y - top_y) // 4
        step = (base_y - top_y) // 4
        draw.line([(tx + 8 + i * 3, yy), (tx + tw - 8 - i * 3, yy + step)],
                  fill=(240, 236, 224), width=3)
        draw.line([(tx + tw - 8 - i * 3, yy), (tx + 8 + i * 3, yy + step)],
                  fill=(240, 236, 224), width=3)
    draw.rectangle([tx + 16, top_y - 14, tx + tw - 16, top_y], fill=(64, 58, 50))
    # Camp huts and a winding road.
    for hx in (int(w * 0.55), int(w * 0.68), int(w * 0.80)):
        hx_abs = x + hx
        draw.rectangle([hx_abs, base_y - 26, hx_abs + 44, base_y],
                       fill=(228, 220, 200), outline=RULE, width=1)
        draw.polygon([(hx_abs - 4, base_y - 26), (hx_abs + 22, base_y - 42),
                      (hx_abs + 48, base_y - 26)], fill=(120, 40, 32))
    draw.line([(x + int(w * 0.42), base_y), (x + int(w * 0.58), base_y - 60),
               (x + int(w * 0.86), base_y - 44)], fill=(240, 236, 224), width=4)
    # Caption, tucked into the sky at the top of the frame.
    cap = font(SANS, 12)
    draw.text((x + 6, y + 6),
              "Reko Diq mine camp, Balochistan (illustration)",
              font=cap, fill=(40, 38, 34))


def draw_masthead(draw, y):
    name = font(SERIF_BOLD, 84)
    text = "THE WORLD"
    tw = draw.textlength(text, font=name)
    draw.text(((WIDTH - tw) / 2, y), text, font=name, fill=INK)
    y += 98
    rule(draw, MARGIN, y, CONTENT, 4)
    y += 10
    meta = font(SANS, 15)
    left = "SATURDAY 5 DECEMBER 2026"
    right = "No. 339  •  ONE DOLLAR"
    draw.text((MARGIN, y), left, font=meta, fill=INK)
    rw = draw.textlength(right, font=meta)
    draw.text((WIDTH - MARGIN - rw, y), right, font=meta, fill=INK)
    y += 26
    rule(draw, MARGIN, y, CONTENT, 2)
    return y + 12


def draw_lead_story(draw, lead_top, box_h):
    x = MARGIN
    text_w = 560
    img_x = MARGIN + text_w + 24
    img_w = CONTENT - text_w - 24
    draw_mine_scene(draw, img_x, lead_top + 6, img_w, box_h - 12)
    y = kicker(draw, x, lead_top, "Pakistan — Balochistan")
    y = headline(draw, x, y,
                 "Militants storm Reko Diq mine camp; five killed, hostages held",
                 34, text_w)
    y += 4
    y = body(draw, x, y,
             "Gunmen attacked the copper-gold mine camp before dawn on Saturday, "
             "killing four civilians and one security officer and wounding 14. "
             "About two dozen hostages are still held, including two Australians "
             "and two South Africans; security forces secured more than 950 people.",
             15, text_w)
    y += 2
    y = body(draw, x, y,
             "The Balochistan Liberation Front claimed responsibility. Operator "
             "Barrick Mining, which holds half the project, confirmed the attack.",
             14, text_w)
    return max(y, lead_top + box_h)


def draw_medium_story(draw, x, y, width, kicker_text, head, lead, head_size=19):
    y = kicker(draw, x, y, kicker_text, size=12)
    y = headline(draw, x, y, head, head_size, width)
    y += 2
    y = body(draw, x, y, lead, 13, width)
    return y


MEDIUM_STORIES = [
    ("China — Fujian",
     "Tunnel truck fire kills 26 in Fujian",
     "A truck caught fire in the Jikeng tunnel in Fuding late on Friday, "
     "killing 26 people, most from smoke. The driver was detained."),
    ("Gulf — Fujairah",
     "Three tankers hit off Fujairah in two days",
     "Projectiles struck tankers off the UAE coast on Friday and Saturday, "
     "including the Indian-flagged Desh Viraat with 33 crew. All survived."),
    ("Strait of Hormuz",
     "US F-16 crashes near Hormuz; pilot rescued",
     "An American fighter jet went down near the strait on Friday; a US "
     "drone ship recovered the pilot off Oman in good condition."),
    ("Russia — Sarov",
     "Blast at nuclear arms centre kills five",
     "An explosion of a gunpowder charge at the Sarov weapons research "
     "institute killed five people. Officials said there was no radiation leak."),
    ("Ukraine — Kyiv",
     "Missile hits Kyiv shopping centre; four dead",
     "A Russian missile struck the roof of the Oasis mall in Obolon, killing "
     "at least four and wounding 12. Strikes also hit Kaniv and Zaporizhzhia."),
    ("Lebanon — Beirut",
     "Hezbollah vows to keep up protests",
     "Leader Naim Qassem pledged on Saturday to continue protests against "
     "the Lebanese government, pairing political campaigning with street action."),
    ("Tunisia — Mahdia",
     "At least 23 migrants die as boat sinks",
     "A boat bound for Italy sank off Mahdia, killing at least 23 people, "
     "including four children, officials said."),
    ("United States",
     "First US military execution since 1961 set",
     "The Supreme Court declined to delay the execution of Nidal Hasan, the "
     "2009 Fort Hood gunman; the Army set a firing squad for Saturday."),
]

ALSO_TODAY = [
    ("United States", "Ex-Trump adviser John Bolton jailed for six months and fined $2.25m over classified records."),
    ("Saudi Arabia", "Saudi air defences intercepted a Houthi ballistic missile aimed at Riyadh for a third straight night."),
    ("United States", "US employers shed 6,000 jobs in November; unemployment 4.0%. Stocks fell: S&P 500 -1.47%, Nasdaq -2.37%."),
    ("Syria", "President Ahmed al-Sharaa spoke at the Doha Forum about rehabilitating millions of refugees."),
    ("Germany", "Germany's top soldier called a Russian missile entering Poland 'a clear signal' to the West."),
    ("Gaza", "The US-backed Gaza peacekeeping force will deploy 500 personnel within two months."),
]


def draw_medium_grid(draw, y):
    col_w = (CONTENT - 24) // 2
    row_h = 104
    for i, (kick, head, lead) in enumerate(MEDIUM_STORIES):
        row, col = divmod(i, 2)
        sx = MARGIN + col * (col_w + 24)
        sy = y + row * row_h
        if col == 1:
            draw.line([(MARGIN + col_w + 12, sy + 2),
                       (MARGIN + col_w + 12, sy + row_h - 10)], fill=GREY, width=1)
        draw_medium_story(draw, sx, sy, col_w, kick, head, lead)
    return y + 4 * row_h


def draw_also_today(draw, y):
    rule(draw, MARGIN, y, CONTENT, 2)
    y += 6
    title = font(SERIF_BOLD, 18)
    draw.text((MARGIN, y), "ALSO TODAY", font=title, fill=INK)
    y += 26
    item_font = font(SERIF, 13)
    bold = font(SANS_BOLD, 12)
    for region, text in ALSO_TODAY:
        prefix = region.upper() + ": "
        pw = draw.textlength(prefix, font=bold)
        draw.text((MARGIN, y), prefix, font=bold, fill=RED)
        draw_wrapped(draw, MARGIN + pw, y, text, item_font, CONTENT - pw)
        y += 17
    return y


def draw_footer(draw, y):
    rule(draw, MARGIN, y, CONTENT, 2)
    y += 8
    foot = font(SANS, 12)
    note = ("Sources: AP, BBC, Reuters, AFP, Xinhua, UKMTO, WSJ, BLS. "
            "All figures verified against at least two sources. "
            "Illustration drawn for this edition; no photographs of real people.")
    draw_wrapped(draw, MARGIN, y, note, foot, CONTENT, fill=GREY)
    return y


def build_page():
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    y = draw_masthead(draw, 16)
    lead_h = 236
    y = draw_lead_story(draw, y, lead_h)
    y += 6
    rule(draw, MARGIN, y, CONTENT, 2)
    y += 10
    y = draw_medium_grid(draw, y)
    y += 4
    y = draw_also_today(draw, y)
    y += 6
    draw_footer(draw, y)
    return image


def main():
    page = build_page()
    page.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
