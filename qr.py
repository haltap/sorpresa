"""Genera la tarjeta QR en pixel art, con un gato negro dormido.
Uso:  python qr.py https://tu-enlace      (requiere: pip install qrcode pillow)"""
import sys
import qrcode
from PIL import Image, ImageDraw

if len(sys.argv) != 2:
    sys.exit(__doc__)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0)
qr.add_data(sys.argv[1])
qr.make()
m = qr.get_matrix()
n = len(m)                      # 1 módulo = 2 "píxeles" del dibujo

CREAM, DARK, GOLD, WOOD = (255, 248, 232), (38, 20, 12), (190, 142, 80), (122, 74, 40)
BLACK, SHINE, PINK, ZZ = (22, 18, 26), (70, 62, 84), (226, 130, 140), (120, 96, 160)

quiet = 8                       # margen claro que la cámara necesita
W = n * 2 + quiet * 2 + 8
TOP = 34                        # espacio para el gato
H = TOP + W
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# marco
d.rectangle([1, 1, W - 2, H - 2], outline=WOOD)
d.rectangle([3, 3, W - 4, H - 4], outline=GOLD)
for x, y in [(1, 1), (W - 4, 1), (1, H - 4), (W - 4, H - 4)]:
    d.rectangle([x, y, x + 2, y + 2], fill=WOOD)

ox, oy = 4 + quiet, TOP + quiet - 2
for j, row in enumerate(m):
    for i, on in enumerate(row):
        if on:
            d.rectangle([ox + i * 2, oy + j * 2, ox + i * 2 + 1, oy + j * 2 + 1], fill=DARK)

# gato negro hecho bolita, dormido sobre una repisa
CAT = [
    "..kk......kk..................",
    "..kpk....kpk..................",
    "..kppkkkkppk......kkkkkkk.....",
    "..kkkkkkkkkk...kkkkkssskkkk...",
    ".kkkkkkkkkkkk.kkkssskkkkkkkk..",
    ".kkkkkkkkkkkkkkkkkkkkkkkkkkkk.",
    ".kyyykkkkyyykkkkkkkkkkkkkkkkk.",
    ".kkkkkkkkkkkkkkkkkkkkkkkkkkkkk",
    ".kkkkkkppkkkkkkkkkkkkkkkkkkkkk",
    "..kkkkkkkkkkkkkkkkkkkkkkkkkkkk",
    "...kkkkkkkkkkksssssssssssssskk",
    "..kkkk..kkkk.kkkkkkkkkkkkkkkk.",
]
COLORS = {"k": BLACK, "s": SHINE, "p": PINK, "y": (230, 196, 90)}
cx, cy = (W - len(CAT[0])) // 2 - 3, TOP - len(CAT)
for j, row in enumerate(CAT):
    for i, ch in enumerate(row):
        if ch in COLORS:
            d.point((cx + i, cy + j), COLORS[ch])
d.rectangle([cx - 4, TOP, cx + len(CAT[0]) + 4, TOP + 1], fill=WOOD)

# zzz
def z(x, y, s):
    d.line([x, y, x + s, y], fill=ZZ)
    d.line([x + s, y, x, y + s], fill=ZZ)
    d.line([x, y + s, x + s, y + s], fill=ZZ)

z(cx + 31, cy + 2, 2)
z(cx + 35, cy - 4, 3)
z(cx + 40, cy - 12, 4)

scale = 1080 // W
img.resize((W * scale, H * scale), Image.NEAREST).save("tarjeta-qr.png")
print("Listo: tarjeta-qr.png")
