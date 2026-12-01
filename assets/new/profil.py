# Vignette chaussure (règle client 30/11) : une chaussure seule, de profil, pointe à gauche,
# recadrée au plus près sur fond blanc -> <modele>-<couleur>-0.jpg (placée en 1re position).
from PIL import Image, ImageOps, ImageChops
import os, sys
def profil(src, dst, flip=False, ratio=4/3, marge=.08, crop=None, trim=True):
    im = Image.open(src).convert('RGB')
    if crop: im = im.crop(crop(im.size))
    if flip: im = ImageOps.mirror(im)
    if not trim:   # fond texturé (photos client) : on garde la bande telle quelle
        b = im.copy(); b.thumbnail((1000, 750)); b.save(dst + '.jpg', quality=82, optimize=True, progressive=True)
        s_ = im.copy(); s_.thumbnail((520, 390)); s_.save(dst + '-s.jpg', quality=80, optimize=True, progressive=True); return
    w0, h0 = im.size; ins = int(min(w0, h0) * .025)          # ignore les liserés de bord
    corners = [im.getpixel(p) for p in ((ins, ins), (w0-ins-1, ins), (ins, h0-ins-1), (w0-ins-1, h0-ins-1))]
    bgc = tuple(sorted(c[i] for c in corners)[2] for i in range(3))
    inner = im.crop((ins, ins, w0-ins, h0-ins))
    diff = ImageChops.difference(inner, Image.new('RGB', inner.size, bgc)).convert('L').point(lambda v: 255 if v > 22 else 0)
    box = diff.getbbox() or (0, 0, *inner.size)
    box = (box[0]+ins, box[1]+ins, box[2]+ins, box[3]+ins)
    w, h = box[2]-box[0], box[3]-box[1]
    W = int(max(w, h*ratio) * (1+2*marge)); H = int(W/ratio)
    out = Image.new('RGB', (W, H), bgc)
    out.paste(im.crop(box), ((W-w)//2, (H-h)//2))
    b = out.copy(); b.thumbnail((1000, 750)); b.save(dst + '.jpg', quality=82, optimize=True, progressive=True)
    s = out.copy(); s.thumbnail((520, 390)); s.save(dst + '-s.jpg', quality=80, optimize=True, progressive=True)
SRC = os.path.expanduser('~/Desktop/MODZAK-NOUVEAUTES/produits/')
# vue de profil choisie (n° de photo originale) ; toutes déjà pointe à gauche
P = {('ab04','marron'):('AB04-mocassins',1), ('r330','noir'):('R330-mocassin-lisse',1),
 ('r3453','marron'):('R3453-richelieu-bout-golf',1), ('r3453','noir'):('R3453-richelieu-bout-golf',6),
 ('r3479','marron'):('R3479-derby',1), ('r3479','noir'):('R3479-derby',7),
 ('r380','noir'):('R380-richelieu-fleuri',1), ('r380','marron'):('R380-richelieu-fleuri',7), ('r380','brun'):('R380-richelieu-fleuri',13),
 ('r985','noir'):('R985-richelieu-vernis',1), ('r05','marron'):('R05-bottines-chukka',1), ('r05','noir'):('R05-bottines-chukka',6),
 ('r1737','camel'):('R1737-sneakers-cuir',1), ('r1737','noir'):('R1737-sneakers-cuir',6), ('boss','beige'):('BOSS-baskets-beige',1),
 ('r734','brun'):('R734-baskets-nubuck',1), ('r013','noir'):('R013-derby-sport',1)}
# chaussures boutique (assets/shop) : vue seule pointe à gauche -> <id>p
SHOP = {'s207':'s002','s081':'s004','s007':'s155','s037':'s010','s172':'s152','s133':'s070','s147':'s053',
 's201':'s201','s064':'s014','s016':'s036','s029':'s068','s144':'s031','s056':'s179','s141':'s154','s092':'s092',
 's176':'s170','s224':'s101','s219':'s003','s149':'s132','s049':'s138','s134':'s116','s125':'s124','s072':'s072','s078':'s022','s112':'s193'}
# chaussures client (assets/client, photo en 3 bandes : bande du haut = profil) ; miroir seulement sans texte ni logo
CLIENT_OK = ['c01','c05','c06','c07','c08','c10','c11','c13','c15','c17']
CLIENT_MIROIR = ['c03','c14']
CLIENT_SIGNALE = ['c04','c09','c12','c16']   # pointe à droite + texte/logo : pas de miroir
top = lambda sz: (int(sz[0]*.01), int(sz[1]*.008), int(sz[0]*.99), sz[1]//3 - int(sz[1]*.018))
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for (m, c), (d, n) in P.items():
        profil(f'{SRC}{d}/{n:02d}.jpg', f'{here}/{m}-{c}-0')
    root = os.path.dirname(os.path.dirname(here))
    for pid, v in SHOP.items(): profil(f'{root}/assets/shop/src/{v}.jpg', f'{root}/assets/shop/{v}p')
    for c in CLIENT_OK + CLIENT_MIROIR: profil(f'{root}/assets/client/{c}.jpg', f'{root}/assets/client/{c}p', flip=c in CLIENT_MIROIR, crop=top, trim=False)
    print(len(P), 'nouveautés,', len(SHOP), 'boutique,', len(CLIENT_OK)+len(CLIENT_MIROIR), 'client')
