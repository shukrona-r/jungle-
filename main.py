import asyncio
import math
import random
import sys

import pygame

pygame.init()
W, H = 800, 450
GROUND = 415            # yer chizig'i (jungle fonning o'tiga to'g'ri keladi)
SPEED = 4               # dunyo tezligi
LEVEL_LENGTH = 6000     # level uzunligi (piksel)
HILL_MIN, HILL_MAX = 50, 100   # tepalik balandligi

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Mening o'yinim")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 56)
small = pygame.font.Font(None, 28)


# ---------------------------------------------------------------- rasmlar (kod ichida saqlangan)
import base64
import io
import zlib

ASSETS = {
    "bg_jungle_back": (
        "iVBORw0KGgoAAAANSUhEUgAAAZAAAABaCAMAAAChZfCYAAABm1BMVEUMJCAOKSMQLyYSMygSNSkSNSoTOCsUOiwUOysUOywV"
        "PCwVPS0VPi0WPy4WQC4WQS8XQTAXQi8YRDEYRzIZRjEaSDIbSjMbTDUdTTQeTzUeUjcgVzkjXTsmYj0oQDIpQjMpRDUpaD8r"
        "RjYrSTgsbkItSzktTzotTzsuUTwvTjovUDsvUDwvUz0vVDwvVD0wSDgwVD4wVT0wVT4wVj4wVz8wWT8xVj4xVz8xWD8xWUAy"
        "TDoyWUAyWkAyXEEyXkIzUT0zWkEzXUE0XUI0X0I0YEM1TTs1Vj81VkA1YUM1Y0U2UT02WUE2Y0Q2ZEY3WkI3W0E3W0I3XEI3"
        "XUM3XkM3ZUU3aEY4VkA4XkM4X0M4YEQ5YEU5YUQ5ZkY5aUc5bEg6W0I6XUQ6Y0Y6ZUc7X0Q7X0U7Zkc7bUk8YEU8YUY8YkY8"
        "aEg8aUk8cUo9Y0Y9ZEc9cks+ZEg+Z0k+aUo+akg+dkw/bEk/bktAckxAd0xBbUxBe01CfE5DcExDck5Dd05DgFBFdk9Fe1BF"
        "gVFHe1FIgFFKf1JKhVRMhFRPiFZTmd5YAAAAiXRSTlP/////////////////////////////////////////////////////"
        "////////////////////////////////////////////////////////////////////////////////////////////////"
        "//////////////////////////////////yDVzUAAAhTSURBVHja7dn/X1NVGMDxOWYwrEZMo0CKyZCipKCwMMRSwszAlWlh"
        "AgZZCUYJpEESfbHVn93O7nZ3vj3PeZ57BuLtfn6R3V2ee855O3i9NNWGdkWv/kaK2Mtw2p34Qio3fKiW4qaPPKX2kkh63UYv"
        "mP+GWYSFOc4BFEk1W4Swbz8Rc54porzeL5G2JxZkeXk5OkibE+SUJ4h0VnsIAv/QIrK0jYShIm00keWIItZ5p/DauCnnRBVp"
        "ayaIA6d6fUTJ9yMii/h67C1IQNJ8ELqIblK/OgKT7JcING+PRa5QRPQzbHf1qR5286FG4bXTWicaHVJzruW7ah/XO0QNmjeC"
        "187NOKszZ/TnuxaXat8bEfnaaZiEfHR+Iu2PUQT/a7vnIO0tQS6QV0XNAak+D/VoeXwgwGnBq7OAtHiJmB5WkRrICSaITcQH"
        "RBfp69snkXYqSEuL50dkX0BCEiII9SPSJ9ofkHZgdalIT0F+h9hA2mGQiL/XZREKCE2krx4g0uBvpoi6utTThK7qgXem04eD"
        "1Mvvqg0MDLwmqvw5kNZyreVOvevV0rUnprHMBTV6q1G/VP2asrd0+DTGWYGnZV8dCYQqEi7Y2D8M4i9CA3GL9CsNDg5KItqs"
        "dDNFVOLmgcjjjSVrHBhImgpyhwdy2AHSb4AMDlb+tM7aA5D6xmkgThF988aSNQ8JJLpI7SNCBYF+0Ng4GiD9dpBmiOgg6eaB"
        "uDfPAUnvFYh9tEWDAJL2Bkn7gKAits0bA8AfWdE/IgHIdRaIMb7yuh8F6QdA4GUGB3TxokPEPtEfxL75gwyiFxUEWunVq+fO"
        "XRRRfueqEysgzxL7Uk9czJg9FWQOmKg3JHpdNFTLGOJYyw/VFmvdEs/LYNXWBL5/0tIrouBLcxa02NqV6enpy6Jp9bSUoIkp"
        "9/YhEHzzIMgQASRDAFk8KCBmIcj0NAACT0yRj8EQcWweEBmygEQRWWyA3PIFyeAgJ7kgmQZISAJxoCCZZoJkrCBDRJCMA2Tx"
        "iQGpodgxXCC2n/2QyPS0c/OGSCiggdhEMJLMogJyyxckg4Oc5IJkNBARvjoQBCFRPS4TQLTfeENDLBDIRLwRY5CsXGvQc/a+"
        "kpqdLZVKWUu1Eba3sqON3hRJr7NgyhLCq9+otWaxsDXVGtar/o0JX2mzss5mRSUldHXhKytI1gkyu38g9qH/MxCXSP1p3M3D"
        "IKPcE9VEfEGyOMgwF6TVBCn5gNhJahyl2QRk/0GsJkKjUuPzyN08DDLKPVGGCAUki4MMc0FaTZCSL4j5K7U2OAF5fCBaOkiJ"
        "u3kYZJR7onQREkgWBxnmgrSaICUKSE7uSFAObK7aZ6LgS+MOx4j6v2i9I5pQgp9qH7pW63vR2hr3243GlKr/bSVfkGflnFVu"
        "qh+RFLy68BUTJKeDzHE3D4NMcE9UBVnzBcnhIGNckCMmyFwCEnuQnA4yx908DDLBPVEVZM0XJIeDjHFBjsyRRBKQeIHkdJA5"
        "7uZhkAnuiaoga74gORxkjAuSI4loIHm5Z4LyWEtLS1+IlurlmSOmRO+JpvSgb4GGrouq/39Y/Yr77UaTjd4WTaqFs9yTgtuW"
        "zKBb6/FB8jrIEncEDDLFPVEVZN0XJI+DTHJBSCIJSNxA8jrIEncEDDLFPVEVZN0XJI+DTHJBKCIJSOxA8jrIEncEDDLFPVEV"
        "ZN0XJI+DTHJBCCIJyMEG6ZLrCOpy1HGj0qocd8TM+6IZW9YHIkO3fhJt1eN+u9GloHHRJTPipMZtq2bQraJoIB06yCp3BAwy"
        "wz1RFWTLF6QLBxnngjhFEpA4gnToIKvcETDIDPNEO1SQLV+QLhxknAviEklAYgnScQN4BnkEDDLDBOlQQbZ8QbpwkHEuiENE"
        "A+mW6wzqdiTu+fq+FnfE+fPn54GsDwSHdnbeu3dvR4r37ZauVTorumZWuUqZpDzwvhl0a3dkkE7gGfQRMMg8E6RTBdnxBenG"
        "Qc5yQXCRBCSmIN32ZzBGwCDzTJBOFWTHF6QbBznLBUFFEpC4gthFOCPmqSJOkM4dTIQP0o2DXOOCYCIaSI/c0aAeR7WbHuhx"
        "R3wL10NfV/Wt39V6omxLbuED0YJZcL2HeERhDx5YT8u81QfEKsIaQRVxg/RgIhFAenCQBS4IIpKAxBfEJsIbQRQhgGAiUUCO"
        "4iALXBBYJAGJMYhFhDmCJkIBQUQigRzFQRa4IKBIAnKwQY7LHQs67ki66Tc97ogf4YjrCt/6S429LX3qhQt3zS6Iql9Rjyjs"
        "NzPz1gQkZiDGU25zR1BEaCCgSESQYzjIXS4IIJKAxBtEf8rt29wRBBEiCCQSFeQYDnKXC2IXSUAONkiv3PNBvY7Um/5QWllZ"
        "4Y74BY6yLvmtv9V427JM3TT6SFR/QT0i4KyqabcmIPED6dVBVrgjnCJkELtIdJBeHGSTC2ITSUBiD9Krg6xwR7hE6CBWEQ+Q"
        "XhxkkwtiEVlJQGIP0quDrHBHOEQYIDYRH5BeHGSTC2KKqD/iUwW5F4IKjoybHjXaqMYd8Succ13aW/+oMbZln7qt9olIek09"
        "IttZ1U9MvrU5IAUdZIM7AhfhgFhEvEAKOMg2F6RggmwkILEHKeggj7gjUBEWiCniB1LAQba5IAUTZCMBiT1IQQd5xB2BifBA"
        "DBFPkAIOss0FKZggjR/xqaLci0FFR7abyrV+DiqXuSP+hMPXZb71rxp1W+DUXanPRbtK1CMyzko6sfC9poEUdZAydwQiwgTR"
        "RXxBijjILhekaIKUE5DYgxR1kDJ3BAxykwmiiTz0BSniILtckKIJUk5AYg9S1EHK3BEwyE0miCry8KEvSBEH2eWCFE2QcgJy"
        "IEH+Ax3p6pLvbPxmAAAAAElFTkSuQmCC"
    ),
    "bg_jungle_mid": (
        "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"
        "jOxqbQs/irtbYh9Drx8XbAX1l4p+1zbE83VH1QWkWfm0/OpGWo/LvHDH5ysb0nGydGjb1bcMFfz710/VMtHbFdhsOctC7CL6"
        "vSjZ9Dbl9Jv+fXWDl74vm6ghq/KvM02WOUXgT6VOqzhiWLXpdGsYOVsP7c2xXjllz68xxPe2hLvVW9APGswRh4J5kMu4oog4"
        "q5JvsC3KiRrKCtak3zrX9tje6DVp+HvVhuTWvXwTXfh26sgof1q1a3h2JFN2HhRT86i0rU2F6rIf9TLn5kJ+NRoYMswnrArR"
        "s4oWl3JqjrzStjZlz2m1jPI70/egRTnYIpGST5gmNzLiLJncZBRjPQ6ouu6ojkhx7akvaa8B7Za9Rmol9fjisnW/zQ9iK06L"
        "P2warsUWCmInf1loWtVRdiqc0Mm0zUdm6d3x2ajUo4VNd7e+IE6X+oWaXwJUsO/e08yM04rlw5XkH4Tr0O/6Xyw0QFXk/TAY"
        "efSTOs7c9MztNO54L8WZ/WL7hjzfto570Zuh34v6U90bdfbaqWUV3hksse9rG9Gnq144lxiyR+A3Yd8mNWzRVPtFTfc7fdSD"
        "RTkLFRly1OTodxxgNvi2zGzaXppNussVr0xP33Tf9PxduTK9eMsMeXUDGn9jummULs0J8WItQ44q2XHv0pxHauB+cXkMubTf"
        "j6x3Fxps9Vo14DV8h9hb+ZaTja9Ve5vlj1l8NVPLmU1+eyPmNLoPusLIe2CIzId5cBWRK0M26tze7YgseEsLYsUkc4Mwba8g"
        "HgfiB6QbSDM3ytjtHDWuWOvKkBWH/HHmqr9M3pIhcvdmTWNlP6h6xvqmUfyXez7pNZhUNusqtd6z7xDXuzL9oQuiuc2ImxvW"
        "4Hc2tRTVXJ1HrgzZcPwf0jM+XnaWt7AAAAAASUVORK5CYII="
    ),
    "bg_jungle_front": (
        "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"
    ),
    "hero": (
        "iVBORw0KGgoAAAANSUhEUgAAANgAAAAYCAMAAACvFsNrAAAAM1BMVEUAAAAaFB4eGiQ4YDA6KCBOOChQgEBoTDRuoFR6UCik"
        "Ji6mcDjENDTEbmTWPD7WoHjyxJxkg5X5AAAAEXRSTlMA/////////////////////xAVQKEAAAHWSURBVHja7VfZcsIwENtt"
        "IEcPyP9/bX0RYyyFdXCnfaim0wehaKWNwyESoR8RKiUaedXPCFV9Rd/qw/k+gXRZkn5ZFj2ub/XhfL9AGfqSvtWH5O8UyC1i"
        "jagW0aTP/KrGnNi/WyCJ/NtaHd02veRiJh/q3z0Q5ku9egB95ufZ4rPHNwXa1V8Dvgx6fXcA+jueFVttecKG7IGo3tOXyF8N"
        "+lAA6O/4stjeXMiTAccCJVj0F78IoM98UcywiMhrem6aA+3p53kcR/fPoHcBhgHoMz+CYiznjU/3QuOG4ABq5K920nBJyWOf"
        "yxD0VVIhxYQUc/7+/SQYkbkB26OjLBDbqPsDxajPcLhY5Y+K3c8ti8mzI/E4mBSTHy4mpJi0FpO/V+w5nz4C+xZz9/jssa5n"
        "UzGsz7zDkcKav02QAbRw0Dv1w+BYGDwDcgtafUXCQRXzrDDl3VxidEaFPcv1Ok2TVp/zLfrAepwc1JBTWR4aCBttg/0Vpd5H"
        "qdjwSnBXNLeOnxhUDOZMgcDg7QIR60ZvYVuK1ezRYsBGDhWT3ygm1S1uL3ZKUAvPNyrwySjCArY+oRWznzPZmAscKCY9WI7/"
        "YuUvFHAAML/9LoBH5nV2pxnOGanihW8g7EDecXH0EAAAAABJRU5ErkJggg=="
    ),
    "beetle": (
        "iVBORw0KGgoAAAANSUhEUgAAAEgAAAAOBAMAAAB+wkcFAAAAHlBMVEUAAAAaFB4eFh4oHig6LDp8KC6wPjTIyMjidlT/5Frp"
        "PSnpAAAACnRSTlMA////////////fokUVgAAAK1JREFUeNp9zq0KAlEUReF1zuAPpntR1CSDwSZY9S18A7PZB/DRTOaxiwwK"
        "IoJ4gkFE5hqmqXPbxwqbLTgTRzAiSGSa91ezbv6MIOHRWLFrjbIIlFsD2NRcBEp78oIF8whU1u867CGCpGMc03OL4lSNZHmB"
        "8GxSzKohvTEe4L2thl4zAYAINNxcqQgEvA5yLYLRLhgeCPZTFCzF0mBIGpRwt38FvCsPesSX+1/lA1rZmZpJXxuIAAAAAElF"
        "TkSuQmCC"
    ),
    "bird": (
        "iVBORw0KGgoAAAANSUhEUgAAAFAAAAAOBAMAAABKu4YZAAAAGFBMVEUAAAAaFB4ccIYsnqjgVDT8zFz/0kb////3amCYAAAA"
        "CHRSTlMA/////////9XKVDIAAAD7SURBVHjafdK9asMwFEDhcyNDrA7GioeM9VgwBIzJG+RZ+pqd0rXpkq1OIUNCSyKVDnag"
        "rjrYbez+aTp8Ehp0JQASM2oc/64AjFeplQNg/OfpnzVCihxrIgdS5NLuSpHzVdLdmKAwgPgENXkHnE9QBu/6JmY+W1l4eDG+"
        "Ldj4+WwFzV3f5JoSC9F9vKDk6MDFC0qApm+qzCxa61Gol5n1J60vYr3MLMDAVL2dAjDe77ZT0VqH4/3uFwt4RmK8g2EdQaKe"
        "KXi9AglvT9WgLMi6Z0H3Xo2VYaWPQ1NQPaW83dQM63KjparPJu2ouzn1apJaObizyV+f4PtH+QAOPo/nayAZdwAAAABJRU5E"
        "rkJggg=="
    ),
}
CHECKS = {"bg_jungle_back": 1402026481, "bg_jungle_mid": 1116622400, "bg_jungle_front": 1457585672, "hero": 3854110302, "beetle": 81500377, "bird": 3817929655}


def load(name, scale):
    data = "".join(ASSETS[name])
    if zlib.crc32(data.encode()) != CHECKS[name]:
        raise SystemExit("Rasm '" + name + "' ko'chirishda buzilgan. Kodni qaytadan to'liq ko'chiring.")
    img = pygame.image.load(io.BytesIO(base64.b64decode(data)), name + ".png").convert_alpha()
    return pygame.transform.scale(img, (img.get_width() * scale, img.get_height() * scale))


def frames(sheet, count):
    w = sheet.get_width() // count
    return [sheet.subsurface((i * w, 0, w, sheet.get_height())).copy() for i in range(count)]


BG_BACK, BG_MID, BG_FRONT = load("bg_jungle_back", 5), load("bg_jungle_mid", 5), load("bg_jungle_front", 5)
HERO = frames(load("hero", 3), 9)        # 0-1 turish, 2-5 yugurish, 6 sakrash, 7-8 musht
BEETLE = frames(load("beetle", 3), 4)
BIRD = frames(load("bird", 3), 4)


# ---------------------------------------------------------------- dunyo yaratish
def make_hills():
    hills = []
    x = 500
    while x < LEVEL_LENGTH - 500:
        length = random.randint(320, 520)
        hills.append((x, length, random.randint(HILL_MIN, HILL_MAX)))
        x += length + random.randint(250, 500)
    return hills


def terrain_height(g, wx):
    h = 0
    for start, length, height in g["hills"]:
        if start <= wx < start + length:
            t = (wx - start) / length
            h = max(h, height * 0.5 * (1 - math.cos(2 * math.pi * t)))
    return h


def ground_y(g, wx):
    return GROUND - terrain_height(g, wx)


def make_platforms(g):
    """Havodagi platformalar. Faqat tekis joylarga qo'yiladi, ustiga sakrab chiqsa bo'ladi."""
    plats = []
    x = 900
    while x < LEVEL_LENGTH - 300:
        w = random.choice([110, 140, 170])
        if max(terrain_height(g, x), terrain_height(g, x + w)) < 15:
            plats.append({"wx": x, "top": int(GROUND - random.randint(95, 120)), "w": w})
            x += random.randint(500, 800)
        else:
            x += 40
    return plats


def make_spawns():
    spawns = []
    x = 600
    while x < LEVEL_LENGTH - 400:
        spawns.append((x, random.choices(["insect", "bird", "heart"], [5, 4, 1])[0]))
        x += random.randint(260, 460)
    return spawns


def new_game():
    g = {
        "player": pygame.Rect(120, GROUND - 66, 36, 66),
        "y": float(GROUND - 66), "vy": 0.0, "on_ground": True,
        "lives": 3, "inv": 0,
        "punch": 0, "punch_cd": 0,
        "world_x": 0, "t": 0,
        "hills": make_hills(), "spawns": make_spawns(), "things": [],
        "flag_spawned": False, "state": "play",
    }
    g["platforms"] = make_platforms(g)
    return g


def spawn_thing(g, kind):
    wx = g["world_x"] + W + 60
    if kind == "insect":
        return {"kind": kind, "wx": wx, "off": 0, "rect": pygame.Rect(0, 0, 42, 30)}
    if kind == "bird":
        return {"kind": kind, "wx": wx, "off": random.choice([50, 110]), "rect": pygame.Rect(0, 0, 48, 27)}
    if kind == "heart":
        return {"kind": kind, "wx": wx, "off": random.choice([6, 105]), "rect": pygame.Rect(0, 0, 26, 26)}
    return {"kind": "flag", "wx": wx, "off": 0, "rect": pygame.Rect(0, 0, 22, 130)}


# ---------------------------------------------------------------- mantiq
def punch_rect(g):
    p = g["player"]
    return pygame.Rect(p.right - 4, p.y + 18, 40, 30)


def update_player(g):
    p = g["player"]
    wx = g["world_x"]
    prev_bottom = p.bottom

    g["vy"] += 0.8
    g["y"] += g["vy"]
    p.y = int(g["y"])

    gy = min(ground_y(g, wx + p.left), ground_y(g, wx + p.centerx), ground_y(g, wx + p.right))
    level = None
    if p.bottom >= gy:
        level = gy
    elif g["vy"] >= 0 and gy - p.bottom <= 6:      # pastga qiyalikda yerga yopishib yuradi
        level = gy

    for pl in g["platforms"]:                       # platforma: faqat tepadan tushganda
        left = pl["wx"] - wx
        if p.right > left and p.left < left + pl["w"]:
            if g["vy"] >= 0 and prev_bottom <= pl["top"] + 1 and p.bottom >= pl["top"]:
                if level is None or pl["top"] < level:
                    level = pl["top"]

    if level is not None:
        p.bottom = int(level)
        g["y"] = float(p.y)
        g["vy"] = 0.0
        g["on_ground"] = True
    else:
        g["on_ground"] = False


def update(g):
    p = g["player"]
    g["t"] += 1
    g["world_x"] += SPEED
    wx = g["world_x"]

    update_player(g)

    g["inv"] = max(0, g["inv"] - 1)
    g["punch"] = max(0, g["punch"] - 1)
    g["punch_cd"] = max(0, g["punch_cd"] - 1)

    while g["spawns"] and g["spawns"][0][0] <= wx:
        _, kind = g["spawns"].pop(0)
        g["things"].append(spawn_thing(g, kind))
    if not g["flag_spawned"] and wx >= LEVEL_LENGTH:
        g["things"].append(spawn_thing(g, "flag"))
        g["flag_spawned"] = True

    for th in g["things"]:
        r = th["rect"]
        if th["kind"] == "insect":
            th["wx"] -= 1
        elif th["kind"] == "bird":
            th["wx"] -= 2
        r.x = int(th["wx"] - wx)
        base = ground_y(g, th["wx"] + r.w / 2) - th["off"]
        if th["kind"] == "bird":
            base -= math.sin(g["t"] * 0.08) * 15
        r.bottom = int(base)

    if 0 < g["punch"] <= 8:                          # musht faqat qo'l uzatilganda uradi
        pr = punch_rect(g)
        for th in g["things"][:]:
            if th["kind"] in ("insect", "bird") and pr.colliderect(th["rect"]):
                g["things"].remove(th)

    for th in g["things"][:]:
        if not p.colliderect(th["rect"]):
            continue
        if th["kind"] in ("insect", "bird"):
            if g["inv"] == 0:
                g["lives"] -= 1
                g["inv"] = 90
                g["things"].remove(th)
                if g["lives"] <= 0:
                    g["state"] = "lose"
        elif th["kind"] == "heart":
            g["lives"] = min(3, g["lives"] + 1)
            g["things"].remove(th)
        elif th["kind"] == "flag":
            g["state"] = "win"

    g["things"] = [th for th in g["things"] if th["rect"].right > -80]


# ---------------------------------------------------------------- chizish
def draw_heart(surf, x, y, s, color, width=0):
    pygame.draw.circle(surf, color, (x + s // 4, y + s // 4), s // 4, width)
    pygame.draw.circle(surf, color, (x + 3 * s // 4, y + s // 4), s // 4, width)
    pygame.draw.polygon(surf, color, [(x, y + s // 3), (x + s, y + s // 3), (x + s // 2, y + s)], width)


def draw_layer(img, scroll):
    w = img.get_width()
    x = -(int(scroll) % w)
    while x < W:
        screen.blit(img, (x, 0))
        x += w


def draw_hills(g):
    wx = g["world_x"]
    for start, length, _ in g["hills"]:
        sx0, sx1 = start - wx, start + length - wx
        if sx1 < -20 or sx0 > W + 20:
            continue
        xs = list(range(max(int(sx0), -10), min(int(sx1), W + 10), 6))
        if sx1 <= W + 10:
            xs.append(int(sx1))
        if len(xs) < 2:
            continue
        pts = [(x, ground_y(g, wx + x)) for x in xs]
        pygame.draw.polygon(screen, (96, 62, 42), pts + [(xs[-1], H), (xs[0], H)])
        pygame.draw.lines(screen, (54, 134, 52), False, pts, 10)
        pygame.draw.lines(screen, (104, 200, 80), False, [(x, y - 4) for x, y in pts], 2)


def draw(g):
    wx = g["world_x"]
    draw_layer(BG_BACK, wx * 0.15)
    draw_layer(BG_MID, wx * 0.4)
    draw_layer(BG_FRONT, wx)
    draw_hills(g)

    for pl in g["platforms"]:
        sx = pl["wx"] - wx
        if sx + pl["w"] < 0 or sx > W:
            continue
        pygame.draw.rect(screen, (96, 62, 42), (sx, pl["top"], pl["w"], 18))
        pygame.draw.rect(screen, (54, 134, 52), (sx, pl["top"], pl["w"], 7))
        pygame.draw.rect(screen, (104, 200, 80), (sx, pl["top"], pl["w"], 2))
        pygame.draw.rect(screen, (30, 22, 24), (sx, pl["top"], pl["w"], 18), 2)

    for th in g["things"]:
        r = th["rect"]
        if th["kind"] == "insect":
            img = BEETLE[(g["t"] // 8) % 4]
            screen.blit(img, (r.centerx - img.get_width() // 2, r.bottom + 3 - img.get_height()))
        elif th["kind"] == "bird":
            img = BIRD[(g["t"] // 6) % 4]
            screen.blit(img, (r.centerx - img.get_width() // 2, r.centery - img.get_height() // 2))
        elif th["kind"] == "heart":
            draw_heart(screen, r.x, r.y, r.w, (236, 52, 92))
            draw_heart(screen, r.x, r.y, r.w, (255, 255, 255), 2)
        else:
            pygame.draw.rect(screen, (240, 240, 240), r)
            pygame.draw.rect(screen, (30, 30, 30), r, 3)

    p = g["player"]
    if g["state"] != "play":
        idx = 0
    elif 0 < g["punch"]:
        idx = 8 if g["punch"] <= 8 else 7
    elif not g["on_ground"]:
        idx = 6
    else:
        idx = 2 + (g["t"] // 6) % 4
    if g["inv"] == 0 or (g["inv"] // 5) % 2 == 0:
        screen.blit(HERO[idx], (p.centerx - 33, p.bottom + 3 - 72))

    for i in range(3):
        if i < g["lives"]:
            draw_heart(screen, 20 + i * 38, 16, 30, (236, 52, 92))
            draw_heart(screen, 20 + i * 38, 16, 30, (255, 255, 255), 2)
        else:
            draw_heart(screen, 20 + i * 38, 16, 30, (170, 170, 170), 2)

    prog = min(1, wx / LEVEL_LENGTH)
    pygame.draw.rect(screen, (230, 230, 230), (W - 220, 22, 200, 12), 2)
    pygame.draw.rect(screen, (230, 230, 230), (W - 220, 22, int(200 * prog), 12))

    if g["state"] != "play":
        shade = pygame.Surface((W, H), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 120))
        screen.blit(shade, (0, 0))
        text = "YUTDINGIZ!" if g["state"] == "win" else "YUTQAZDINGIZ"
        img = font.render(text, True, (255, 255, 255))
        screen.blit(img, img.get_rect(center=(W // 2, H // 2 - 20)))
        img = small.render("R - qaytadan boshlash", True, (255, 255, 255))
        screen.blit(img, img.get_rect(center=(W // 2, H // 2 + 25)))


async def main():
    game = new_game()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game["state"] != "play":
                    game = new_game()
                if game["state"] == "play":
                    if event.key == pygame.K_SPACE and game["on_ground"]:
                        game["vy"] = -15
                        game["on_ground"] = False
                    if event.key == pygame.K_l and game["punch_cd"] == 0:
                        game["punch"] = 12
                        game["punch_cd"] = 25

        if game["state"] == "play":
            update(game)
        draw(game)
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())
