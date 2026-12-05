# Nouveautés Modzak (demande WhatsApp 27-29/11/2026) -> js/nouveautes.js
# Une fiche par modèle ; chaque couleur a ses photos (assets/new/<modele>-<couleur>-N.jpg), la 1re = paire / portée.
import json, glob, os
COL = {  # clé: (fr, ar, pastille)
 'marron':('Marron','بني','#6b4226'), 'noir':('Noir','أسود','#1b1b1b'), 'beige':('Beige','بيج','#d9c8a9'),
 'camel':('Camel','جملي','#b07a45'), 'olive':('Vert olive','زيتوني','#5d6337'), 'brun':('Brun foncé','بني داكن','#3d2a1e'),
 'ciel':('Bleu ciel','أزرق سماوي','#6f9fd8'), 'blanc':('Blanc','أبيض','#f6f4ee'), 'vert':('Vert','أخضر','#1f5a3a'),
 'marine':('Bleu marine','أزرق كحلي','#1f2a44'), 'gris':('Gris','رمادي','#9b9b9b'), 'ecru':('Écru','أبيض عاجي','#ece3cf'),
 'bordeaux':('Bordeaux','خمري','#6b1e2b'),
}
SH=[40,41,42,43,44,45]  # pointures provisoires (patron 30/11), en attendant celles du client
M = [  # (modèle, réf client, cat, sous-cat, prix DH, tailles, fr, ar, couleurs)
 ('ab04','AB04','chaussures','mocassins',479,SH,'Mocassins en cuir à semelle épaisse','موكاسان جلد بنعل سميك',['marron','noir']),
 ('r330','R:330','chaussures','mocassins',479,SH,'Mocassins en cuir lisse','موكاسان جلد أملس',['noir']),
 ('r3453','R:3453','chaussures','habillees',399,SH,'Richelieu à bout golf','ريشيليو بمقدمة مزخرفة',['marron','noir']),
 ('r3479','R:3479','chaussures','habillees',399,SH,'Derby en cuir lisse','حذاء ديربي جلد أملس',['marron','noir']),
 ('r380','R:380','chaussures','habillees',479,SH,'Richelieu en cuir','ريشيليو جلد',['noir','marron','brun']),
 ('r985','R:985','chaussures','habillees',399,SH,'Richelieu vernis','ريشيليو لامع',['noir']),
 ('r05','R:05','chaussures','bottines',649,SH,'Bottines chukka en cuir','حذاء شوكا جلد',['marron','noir']),
 ('r1737','R:1737','chaussures','baskets',599,SH,'Sneakers en cuir','حذاء رياضي جلد',['camel','noir']),
 ('boss','','chaussures','baskets',599,SH,'Baskets running','حذاء جري رياضي',['beige']),
 ('r734','R:734','chaussures','baskets',499,SH,'Baskets en nubuck semelle gomme','حذاء رياضي نوبوك بنعل مطاطي',['brun']),
 ('r013','R:013','chaussures','baskets',399,SH,'Derby sport en cuir','ديربي رياضي جلد',['noir']),
 ('drop6','R 48/58_52 DROP-6','costumes',None,1399,[46,48,50,52,54,56,58],'Costume croisé','بدلة بصفين من الأزرار',['noir','camel','olive']),
 ('quardara','QUARDARA','costumes',None,1590,[46,48,50,52,54,56,58],'Costume croisé QUARDARA','بدلة كواردارا بصفين من الأزرار',['noir','blanc','gris','ciel']),
 ('rf007','R.F 007','mailles','pulls',279,['S','M','L','XL'],'Pull torsadé col zippé','كنزة مضفورة بياقة بسحاب',['marron','ciel','blanc','vert','marine','gris','noir','ecru','bordeaux','beige']),
]
here=os.path.dirname(os.path.abspath(__file__)); out=[]
for mid,ref,cat,sub,price,sizes,fr,ar,cols in M:
    colors=[]
    for c in cols:
        imgs=sorted((os.path.basename(f)[:-4] for f in glob.glob(f'{here}/{mid}-{c}-*.jpg') if not f.endswith('-s.jpg')), key=lambda x:int(x.rsplit('-',1)[1]))
        assert imgs, (mid,c)
        # vignette de profil (-0) en 1re position ; la photo de profil d'origine (n°2 du tri) est alors redondante
        if f'{mid}-{c}-0' in imgs:
            imgs.remove(f'{mid}-{c}-0'); imgs=[f'{mid}-{c}-0']+[i for i in imgs if i!=f'{mid}-{c}-2']
        colors.append({'k':c,'fr':COL[c][0],'ar':COL[c][1],'hex':COL[c][2],'imgs':imgs})
    p={'id':'n'+mid,**({'ref':ref} if ref else {}),'cat':cat,'price':price,'fr':fr,'ar':ar,'colors':colors,
       'dfr':'Nouveauté en boutique.'+(f' Réf. {ref}.' if ref else '')+(f' Disponible en {len(cols)} couleurs.' if len(cols)>1 else ''),
       'dar':'جديد في المتجر.'+(f' المرجع {ref}.' if ref else '')+(f' متوفر بـ {len(cols)} ألوان.' if len(cols)>1 else '')}
    if sub: p['sub']=sub
    if sizes: p['sizes']=sizes
    out.append(p)
js='/* Nouveautés (une fiche par modèle, couleurs avec leurs photos) — généré par assets/new/nouveautes.py */\nwindow.MZ_NEW = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(here,'../../js/nouveautes.js'),'w').write(js)
print(len(out),'modèles,',sum(len(p['colors']) for p in out),'couleurs,',sum(len(c['imgs']) for p in out for c in p['colors']),'photos')
