# Rogne les marges unies autour du produit (demande client 07/12 : produit plus visible).
# Le produit reste entier : on garde la boîte englobante + 6 % de marge ; rien n'est coupé.
from PIL import Image, ImageChops
import glob, os, sys
def rogne(f, marge=.06, seuil=22):
    im = Image.open(f).convert('RGB'); w, h = im.size
    ins = max(2, int(min(w, h) * .01))
    c = [im.getpixel(p) for p in ((ins, ins), (w-ins-1, ins), (ins, h-ins-1), (w-ins-1, h-ins-1))]
    bg = tuple(sorted(x[i] for x in c)[2] for i in range(3))
    d = ImageChops.difference(im, Image.new('RGB', im.size, bg)).convert('L').point(lambda v: 255 if v > seuil else 0)
    b = d.crop((ins, ins, w-ins, h-ins)).getbbox()
    if not b: return False
    b = (b[0]+ins, b[1]+ins, b[2]+ins, b[3]+ins); bw, bh = b[2]-b[0], b[3]-b[1]
    if bw*bh > .82*w*h: return False                       # déjà serré
    m = int(max(bw, bh) * marge)
    box = (max(0, b[0]-m), max(0, b[1]-m), min(w, b[2]+m), min(h, b[3]+m))
    im.crop(box).save(f, quality=82, optimize=True, progressive=True); return True
if __name__ == '__main__':
    n = 0
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '*.jpg'))):
        if f.endswith('-0.jpg') or f.endswith('-0-s.jpg'): continue   # vignettes de profil déjà cadrées
        n += rogne(f)
    print(n, 'images rognées')
