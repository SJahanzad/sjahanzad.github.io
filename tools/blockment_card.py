# Blockment card: the grading flow diagram without its text or white paper,
# recoloured to mid tones so it reads on both the Day and the Night page.
# Run from the website folder: python3 tools/blockment_card.py media/grading-flow.jpg media/card-grading.webp
import sys
import colorsys
import numpy as np
from PIL import Image

src, out_path = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(float)

# coverage: anything as dark as the light-grey chain counts as fully inked
ink = (255 - im).max(axis=2)
alpha = np.clip(ink / 80, 0, 1)
alpha[ink < 14] = 0  # JPEG noise on the paper

# text boxes (x0, y0, x1, y1) on the 1200x660 diagram, plus the faint rule at the bottom
for x0, y0, x1, y1 in [(90, 205, 280, 300), (520, 215, 870, 330), (900, 352, 1175, 440),
                       (500, 572, 875, 660), (70, 572, 320, 660), (0, 645, 1200, 660)]:
    alpha[y0:y1, x0:x1] = 0

# the ink colour that, laid over white at this coverage, gives the original pixel
safe = np.maximum(alpha, 1e-6)[..., None]
rgb = np.clip(255 - (255 - im) / safe, 0, 255) / 255

# pull every colour into a middle lightness band: dark navy lifts, light grey drops
flat = rgb.reshape(-1, 3)
for i in np.nonzero(alpha.reshape(-1) > 0)[0]:
    h, l, s = colorsys.rgb_to_hls(*flat[i])
    flat[i] = colorsys.hls_to_rgb(h, min(max(l, 0.5), 0.62), s)

rgba = np.dstack([rgb * 255, alpha * 255]).astype(np.uint8)
card = Image.fromarray(rgba, 'RGBA').crop((24, 10, 1176, 630))
card.save(out_path, 'WEBP', quality=88, method=6)
print(out_path, card.size)
