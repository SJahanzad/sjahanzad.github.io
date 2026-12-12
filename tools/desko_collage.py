# The DesKo card: posters scattered like prints on a table, on a transparent background
# so they lie on the page itself in either theme.
# Run from the website folder: python3 tools/desko_collage.py media/card-desko.webp
import sys
from PIL import Image, ImageFilter, ImageOps

W, H = 1400, 700          # 2:1, so both the desktop crop (~2.65:1) and the phone crop (16:10) keep the middle
POSTER_W, BORDER = 380, 5
out_path = sys.argv[1]

# (file, centre x, centre y, degrees), back to front; the strongest posters go last, near the middle
layout = [
    ('desko-hike.jpg',                 165, 170,  -6),
    ('desko-figugegl.jpg',             700, 140,   3),
    ('desko-homelab.jpg',             1235, 165,   6),
    ('desko-ice-skating.jpg',          160, 560,   4),
    ('desko-apero.jpg',                575, 590,  -7),
    ('desko-zoo.jpg',                 1240, 565,  -5),
    ('desko-board-game-night.jpg',     935, 560,   5),
    ('desko-welcome-weekend.jpg',      395, 320,  -5),
    ('desko-design-night.jpg',        1005, 320,   4),
    ('desko-welcome-weekend-2026.jpg', 700, 440,  -1),
]

canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
for name, cx, cy, angle in layout:
    poster = Image.open('media/' + name).convert('RGB')
    poster = poster.resize((POSTER_W, round(POSTER_W * poster.height / poster.width)), Image.LANCZOS)
    poster = ImageOps.expand(poster, BORDER, fill='white').convert('RGBA')
    poster = poster.rotate(angle, resample=Image.BICUBIC, expand=True)

    # soft shadow: the poster's own outline, darkened, blurred and nudged down
    shadow = Image.new('RGBA', poster.size, (0, 0, 0, 0))
    shadow.putalpha(poster.getchannel('A').point(lambda a: a * 70 // 255))
    shadow = ImageOps.expand(shadow, 20).filter(ImageFilter.GaussianBlur(10))

    x, y = cx - poster.width // 2, cy - poster.height // 2
    for image, at in ((shadow, (x - 20, y - 12)), (poster, (x, y))):
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        layer.paste(image, at)  # pasting onto a full-size sheet clips at the edges
        canvas = Image.alpha_composite(canvas, layer)

canvas.save(out_path, 'WEBP', quality=84, method=6)
print(out_path, canvas.size)
