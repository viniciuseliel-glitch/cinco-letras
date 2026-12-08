# Gera os ícones do app (PWA) em docs/icones/. Rodar: python tools/icones.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S = 1024
SAIDA = os.path.join(os.path.dirname(__file__), '..', 'docs', 'icones')
os.makedirs(SAIDA, exist_ok=True)

def fundo():
    im = Image.new('RGB', (S, S)); px = im.load()
    for y in range(S):
        for x in range(S):
            d = min((((x - S * .3) ** 2 + (y - S * .2) ** 2) ** .5) / (S * 1.1), 1)
            a, b = (92, 48, 190), (18, 10, 43)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * d) for i in range(3))
    return im.convert('RGBA')

def peca(im, x0, y0, w, cor, base, letra=None, fonte=None, cor_letra=(255, 255, 255)):
    sb = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sb).rounded_rectangle((x0, y0 + w * .1, x0 + w, y0 + w * 1.12), w * .18, fill=(0, 0, 0, 120))
    im.alpha_composite(sb.filter(ImageFilter.GaussianBlur(w * .06)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0 + w * .07, x0 + w, y0 + w * 1.07), w * .18, fill=base)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + w), w * .18, fill=cor)
    if letra: d.text((x0 + w / 2, y0 + w / 2 + w * .02), letra, font=fonte, fill=cor_letra, anchor='mm')

VERDE, VERDE_B = (34, 197, 94, 255), (21, 128, 61, 255)
AMAR, AMAR_B = (245, 180, 0, 255), (176, 124, 0, 255)
CINZA, CINZA_B = (86, 74, 140, 255), (52, 44, 92, 255)
im = fundo()
grande = S * .44
peca(im, (S - grande) / 2, S * .17, grande, VERDE, VERDE_B, '5', ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(grande * .72)))
w = S * .118; gap = S * .02; x = (S - (5 * w + 4 * gap)) / 2
f = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(w * .58))
for i, (c, b, l) in enumerate([(VERDE, VERDE_B, 'L'), (AMAR, AMAR_B, 'E'), (CINZA, CINZA_B, 'T'), (VERDE, VERDE_B, 'R'), (AMAR, AMAR_B, 'A')]):
    peca(im, x + i * (w + gap), S * .68, w, c, b, l, f, (61, 42, 0) if c == AMAR else (255, 255, 255))
im = im.convert('RGB')
for n in (512, 192, 180, 96):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(SAIDA, f'icone-{n}.png'), optimize=True)
print('ok')
