"""The xirefined logo: xihdui's round menu button (ui/buttons.py's model of the game's button, drawn large, in the
colour the game puts on screen: texel x 2 x #616180) lettered "XI" in the menu buttons' font (Nimbus Sans L Bold Italic), white with a dark outline, on our own
drawing of the game's window type 1 background (its two colours in rows; not the game's texture itself). Square.
  python make_logo.py [--xihdui F:\\Projects\\FFXI\\xihdui]
Writes xirefined-logo-1024.png and xirefined-logo-512.png beside this file."""
import argparse, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--xihdui', default=r'F:\Projects\FFXI\xihdui')
ap.add_argument('--out', default=HERE)
a = ap.parse_args()
XH = a.xihdui
FONT = os.path.join(r'F:\Projects\FFXI\xihdui', r'fonts\out\extfonts\NimbusSanL-BoldItal.ttf')   # the made-with build's
K, SIZE = 64, 1024
STRIPE_A, STRIPE_B = np.array([49, 48, 90]), np.array([32, 24, 74])    # the window type 1 rows' two colours
PERIOD = SIZE / 32                                                      # rows of the two colours, 32 pairs down

# 1. the button, from buttons.py's model at K times (its own code, K raised), the round piece alone
work = os.path.join(HERE, 'work'); os.makedirs(work, exist_ok=True)
src = open(os.path.join(XH, 'ui', 'buttons.py'), encoding='utf-8').read().replace('\nK = 4\n', f'\nK = {K}\n', 1)
import hashlib
big_png = os.path.join(work, f'buttons_x{K}_{hashlib.md5(src.encode()).hexdigest()[:8]}.png')   # one per version of the model
if not os.path.exists(big_png):
    sys.path.insert(0, os.path.join(XH, 'tools'))
    argv, sys.argv = sys.argv, ['buttons.py', os.path.join(XH, r'fonts\out\ref\buttons.tex'), big_png]
    exec(compile(src, os.path.join(XH, 'ui', 'buttons.py'), 'exec'), {'__name__': '__main__', '__file__': os.path.join(XH, 'ui', 'buttons.py')})
    sys.argv = argv
big = np.asarray(Image.open(big_png).convert('RGBA'), np.float32) / 255
piece = big[: 14 * K, : 14 * K].copy()                  # the round piece: centre (7, 7), radius 7 game texels
yy, xx = np.mgrid[0:piece.shape[0], 0:piece.shape[1]]
dist = np.hypot((xx + 0.5) / K - 7.0, (yy + 0.5) / K - 7.0) - 7.0
piece[..., 3] = np.clip(0.5 - dist * K, 0, 1)           # the body only, without the game's hard one-texel shadow
rgb = (piece[..., :3] * np.array([0x61, 0x61, 0x80]) * 2 / 255).clip(0, 1)   # the game's colour on screen: texel x 2 x #616180
btn = Image.fromarray((np.dstack([rgb, piece[..., 3:]]) * 255).round().astype(np.uint8), 'RGBA')

# 2. the background: the two colours in rows, softened a little where they meet (as the game's are when stretched)
y = (np.arange(SIZE) + 0.5) / PERIOD
w = 0.5 + 0.5 * np.clip(np.cos(2 * np.pi * y) * 2.2, -1, 1)          # 1 = the lighter row, 0 = the darker
col = STRIPE_B[None, :] + (STRIPE_A - STRIPE_B)[None, :] * w[:, None]
bg = Image.fromarray(np.repeat(col[:, None, :], SIZE, 1).round().astype(np.uint8), 'RGB').convert('RGBA')

# 3. the button on it: centred, a soft shadow under it, the letters
im = bg.copy()
m = int(SIZE * 0.1); bs = SIZE - 2 * m
sa = Image.new('L', (SIZE, SIZE), 0)
ImageDraw.Draw(sa).ellipse([m, m + SIZE * 0.025, m + bs, m + bs + SIZE * 0.025], fill=150)
shadow = Image.new('RGBA', (SIZE, SIZE), (5, 5, 20, 0)); shadow.putalpha(sa.filter(ImageFilter.GaussianBlur(SIZE * 0.03)))
im.alpha_composite(shadow)
im.alpha_composite(btn.resize((bs, bs), Image.LANCZOS), (m, m))
fnt = ImageFont.truetype(FONT, int(SIZE * 0.36))
d = ImageDraw.Draw(im)
l, t, r, b = d.textbbox((0, 0), 'XI', font=fnt)
x, yv = SIZE / 2 - (l + r) / 2, SIZE / 2 - (t + b) / 2
ts = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
ImageDraw.Draw(ts).text((x + SIZE * 0.016, yv + SIZE * 0.02), 'XI', font=fnt, fill=(10, 10, 30, 170))
im.alpha_composite(ts.filter(ImageFilter.GaussianBlur(SIZE * 0.01)))
ol = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
ImageDraw.Draw(ol).text((x, yv), 'XI', font=fnt, fill=(20, 20, 45, 255), stroke_width=int(SIZE * 0.013), stroke_fill=(20, 20, 45, 255))
im.alpha_composite(ol)
ImageDraw.Draw(im).text((x, yv), 'XI', font=fnt, fill=(255, 255, 255, 255))
im = im.convert('RGB')
im.save(os.path.join(a.out, 'xirefined-logo-1024.png'))
im.resize((512, 512), Image.LANCZOS).save(os.path.join(a.out, 'xirefined-logo-512.png'))
print('written', SIZE, 'and 512')
