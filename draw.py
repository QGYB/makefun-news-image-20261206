from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIDE = 1024
PAPER = "#f6f1e6"
INK = "#211f1c"
RED = "#792b29"
MUTED = "#a1998a"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"


@lru_cache(maxsize=None)
def font(face, size):
    path = FONT_DIR / face
    if not path.is_file():
        raise FileNotFoundError(path)
    return ImageFont.truetype(str(path), size)


def wrap(copy, face, width):
    lines = []
    for paragraph in copy.splitlines():
        line = ""
        for word in paragraph.split():
            candidate = f"{line} {word}" if line else word
            if line and face.getlength(candidate) > width:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
    return lines


def text(draw, box, copy, family, size, advance, color=INK, center=False):
    left, top, right, bottom = box
    face = font(family, size)
    for line in wrap(copy, face, right - left):
        x0, y0, x1, y1 = face.getbbox(line, anchor="lt")
        x = left - x0
        if center:
            x += (right - left - (x1 - x0)) // 2
        if x + x0 < left or x + x1 > right or top + y1 > bottom:
            raise ValueError(f"Text exceeds {box}: {line!r}")
        draw.text((x, top), line, font=face, fill=color, anchor="lt")
        if y1 - y0 >= advance:
            raise ValueError(f"Line spacing too tight: {line!r}")
        top += advance
    return top


def mine(draw):
    draw.ellipse((323, 15, 403, 95), fill="#f4d68d")
    draw.polygon([(0, 90), (55, 60), (95, 79), (150, 46), (219, 88),
                  (273, 66), (322, 93), (424, 69), (457, 83), (457, 220),
                  (0, 220)], fill="#b77a45")
    draw.polygon([(0, 114), (101, 92), (180, 103), (269, 90),
                  (456, 109), (456, 220), (0, 220)], fill="#d1a368")
    draw.polygon([(0, 144), (60, 126), (145, 128), (229, 116),
                  (331, 123), (456, 145), (456, 220), (0, 220)], fill="#895035")
    for inset, y, color in [(0, 138, "#e2b676"), (33, 157, "#be8654"),
                            (70, 177, "#e2b676"), (112, 197, "#b8794a")]:
        draw.polygon([(inset, y), (147, y - 5), (228, y - 15),
                      (330, y - 7), (456 - inset, y + 13),
                      (399 - inset, y + 23), (252, y + 14),
                      (111 + inset, y + 26)], fill=color)
    draw.line([(7, 130), (110, 115), (260, 111), (321, 118), (435, 134)],
              fill="#f4ce96", width=3)
    for x, y, width in [(20, 104, 24), (52, 99, 34), (93, 99, 21), (119, 102, 25)]:
        draw.rectangle((x, y, x + width, y + 13), fill="#644c3c")
        draw.polygon([(x - 2, y), (x + 5, y - 5), (x + width, y - 5),
                      (x + width + 3, y)], fill="#f1d5a4")
        draw.rectangle((x + 5, y + 5, x + 9, y + 12), fill="#d8b484")


def tanker(draw):
    draw.rectangle((0, 53, 229, 110), fill="#244755")
    for x, y, length in [(0, 64, 32), (190, 66, 40), (8, 96, 81),
                         (107, 104, 81), (185, 88, 44)]:
        draw.line((x, y, x + length, y), fill="#537079", width=2)
    draw.polygon([(20, 68), (198, 68), (181, 87), (40, 87)], fill="#262b2b")
    draw.polygon([(34, 81), (188, 81), (181, 87), (40, 87)], fill="#923f32")
    draw.rectangle((37, 54, 69, 67), fill="#e6ddc7")
    draw.rectangle((45, 47, 64, 54), fill="#e6ddc7")
    draw.line((51, 43, 51, 49), fill=INK, width=2)
    draw.line((76, 63, 177, 63), fill="#beb49d", width=3)
    draw.polygon([(109, 65), (106, 52), (115, 56), (122, 37), (127, 51),
                  (136, 46), (136, 59), (145, 65)], fill="#ad4b31")
    draw.polygon([(119, 65), (123, 52), (130, 60), (135, 65)], fill="#efb464")
    draw.polygon([(120, 39), (126, 28), (141, 22), (146, 14), (166, 10),
                  (177, 4), (205, 5), (210, 14), (189, 24), (170, 25),
                  (157, 34), (136, 33)], fill="#555754")


def skyline(draw):
    draw.ellipse((161, 12, 196, 47), fill="#d7c8ab")
    draw.polygon([(0, 67), (20, 54), (47, 58), (80, 42), (111, 57),
                  (137, 48), (168, 61), (200, 52), (229, 59), (229, 110),
                  (0, 110)], fill="#a9a398")
    for index, (x, y, width) in enumerate([(3, 63, 31), (37, 49, 31),
                                            (74, 61, 24), (102, 35, 35),
                                            (143, 54, 28), (177, 44, 31),
                                            (213, 64, 17)]):
        wall = "#5f6361" if index % 2 else "#777973"
        draw.rectangle((x, y, x + width, 110), fill=wall)
        draw.rectangle((x + 4, y - 4, x + width - 4, y), fill=wall)
        for window_x in range(x + 5, x + width - 4, 9):
            for window_y in range(y + 8, 97, 11):
                draw.rectangle((window_x, window_y, window_x + 3, window_y + 4),
                               fill="#d2c8b4")
    draw.rectangle((0, 101, 229, 110), fill="#444c4b")


def dam(draw):
    draw.polygon([(0, 43), (51, 27), (88, 48), (140, 51), (190, 27),
                  (229, 40), (229, 110), (0, 110)], fill="#778379")
    draw.polygon([(0, 72), (67, 58), (170, 55), (229, 68), (229, 110),
                  (0, 110)], fill="#43636b")
    draw.polygon([(12, 65), (208, 49), (216, 58), (24, 82)], fill="#d3c7ae")
    draw.polygon([(24, 82), (216, 58), (215, 76), (32, 102)], fill="#92938a")
    for x in range(43, 208, 24):
        y = 83 - (x - 24) * 24 // 192
        draw.polygon([(x, y), (x + 10, y - 1), (x + 10, y + 13),
                      (x + 2, y + 15)], fill="#3b5156")
        draw.line((x + 4, y + 17, x + 19, y + 18), fill="#a9b9b7", width=2)
    draw.line((0, 106, 32, 105), fill="#b3c4c1", width=2)


def panel(page, position, size, background, illustration):
    picture = Image.new("RGB", size, background)
    illustration(ImageDraw.Draw(picture))
    page.paste(picture, position)


FEATURES = (
    ("STRAIT OF HORMUZ", "Five tankers\nreported on fire",
     "Iran Revolutionary Guards claim five oil tankers caught fire after explosions in the strait. Iran also claims it seized a US Navy drone boat. Washington has yet to confirm. With Iran-US tensions high, the MI6 chief urges diplomacy.",
     "#c4c6bb", tanker),
    ("ISRAEL AND GAZA", "Israel reports\nHamas chief killed",
     "Israel says it killed the Hamas military chief in Gaza. An Israeli airstrike on a Gaza City residential building kills 4 Palestinians. In Israel, Gadi Eisenkot has until midnight on Sunday 6 December to form a government.",
     "#c9c7ba", skyline),
    ("UKRAINE", "Russian attacks\nkill 12",
     "The Kaniv dam was targeted.", "#c4cbc1", dam),
)

BRIEFS = (
    ("USA", "Hasan executed\nby firing squad",
     "Fort Hood shooter Nidal Hasan was executed in Texas. It was the first US military execution since 1961."),
    ("USA POLITICS", "Schumer to retire\nin 2028",
     "Senator Chuck Schumer announced he will end a nearly 50-year career in Congress."),
    ("TECH", "Congress grills\nJensen Huang",
     "Nvidia chief executive Jensen Huang faced questions over China."),
)

ROUNDUP = (
    ("LEBANON", "Hezbollah supporters clash with security forces in Beirut as Hezbollah launches a campaign to defend its existence."),
    ("SENEGAL", "The President visits families after the Bargny tragedy."),
    ("INDONESIA", "Death toll rises to 62 in Papua."),
    ("AUSTRALIA", "A shark kills a surfer in New South Wales. The under-16 social media ban affects 1.5 million accounts."),
    ("ENGLISH CHANNEL", "Three migrants dead in two days."),
    ("TEXAS", "Tests show carcinogens pouring from a Port Neches chemical plant exempted from new pollution rules."),
)


def build_image():
    page = Image.new("RGB", (SIDE, SIDE), PAPER)
    draw = ImageDraw.Draw(page)
    draw.line((30, 23, 994, 23), fill=INK, width=2)
    text(draw, (30, 33, 994, 105), "The World Register", SERIF, 71, 74, center=True)
    draw.line((30, 112, 994, 112), fill=RED, width=5)
    text(draw, (30, 128, 994, 163), "SUNDAY 6 DECEMBER 2026", BOLD, 40, 44, center=True)
    draw.line((30, 174, 994, 174), fill=INK, width=2)

    text(draw, (30, 195, 512, 216), "PAKISTAN", BOLD, 18, 21, RED)
    text(draw, (30, 222, 524, 330), "Militants attack\nReko Diq mine", SERIF, 52, 53)
    text(draw, (30, 336, 523, 414),
         "8 hostages killed at the copper-gold mine in Balochistan: an Australian, two South Africans, five Pakistanis.\nAll 7 attackers dead. More than 1000 workers rescued.",
         SANS, 17, 21)
    panel(page, (537, 189), (457, 221), "#dfba83", mine)
    draw.line((30, 424, 994, 424), fill=INK, width=2)

    for divider in (267, 512, 757):
        draw.line((divider, 439, divider, 764), fill=MUTED)
    for index, (label, headline, deck, background, picture) in enumerate(FEATURES):
        x = 30 + index * 245
        panel(page, (x, 439), (229, 112), background, picture)
        text(draw, (x, 559, x + 229, 575), label, BOLD, 14, 17, RED)
        y = text(draw, (x, 579, x + 229, 632), headline, SERIF, 21, 24)
        text(draw, (x, y + 5, x + 229, 773), deck, SANS, 14, 17)

    for index, (label, headline, deck) in enumerate(BRIEFS):
        top = (439, 568, 682)[index]
        if index:
            draw.line((765, top - 6, 994, top - 6), fill=MUTED)
        text(draw, (765, top, 994, top + 15), label, BOLD, 13, 16, RED)
        y = text(draw, (765, top + 16, 994, top + 57), headline, SERIF, 20, 21)
        bottom = (557, 671, 773)[index]
        text(draw, (765, y + 1, 994, bottom), deck, SANS, 13, 15)

    draw.line((30, 779, 994, 779), fill=INK, width=2)
    text(draw, (30, 788, 994, 818), "Also today", SERIF, 27, 30)
    draw.line((30, 822, 994, 822), fill=MUTED)
    draw.line((512, 831, 512, 994), fill=MUTED)
    for index, (label, deck) in enumerate(ROUNDUP):
        x = 30 + index % 2 * 493
        y = 831 + index // 2 * 56
        text(draw, (x, y, x + 466, y + 14), label, BOLD, 13, 16, RED)
        text(draw, (x, y + 16, x + 466, y + 51), deck, SANS, 15, 17)
    draw.line((30, 1000, 994, 1000), fill=INK, width=2)
    return page
