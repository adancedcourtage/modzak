# Nouveautés Modzak (demande WhatsApp 27-29/11/2026) -> js/nouveautes.js
# Une fiche par modèle ; chaque couleur a ses photos (assets/new/<modele>-<couleur>-N.jpg), la 1re = paire / portée.
import json, glob, os
COL = {  # clé: (fr, ar, pastille)
 'marron':('Marron','بني','#6b4226'), 'noir':('Noir','أسود','#1b1b1b'), 'beige':('Beige','بيج','#d9c8a9'),
 'camel':('Camel','جملي','#b07a45'), 'olive':('Vert olive','زيتوني','#5d6337'), 'brun':('Brun foncé','بني داكن','#3d2a1e'),
 'ciel':('Bleu ciel','أزرق سماوي','#6f9fd8'), 'blanc':('Blanc','أبيض','#f6f4ee'), 'vert':('Vert','أخضر','#1f5a3a'),
 'marine':('Bleu marine','أزرق كحلي','#1f2a44'), 'gris':('Gris','رمادي','#9b9b9b'), 'ecru':('Écru','أبيض عاجي','#ece3cf'),
 'bordeaux':('Bordeaux','خمري','#6b1e2b'),
 'marinegris':('Marine et gris','كحلي ورمادي','#2b3550'), 'beigeanth':('Beige et anthracite','بيج وفحمي','#c9bda6'), 'anthracite':('Anthracite','رمادي فحمي','#3b3d40'),
 'roi':('Bleu roi','أزرق ملكي','#1646a8'), 'rose':('Rose','وردي','#d9a9d6'), 'lavande':('Bleu lavande','أزرق خزامي','#d5d8ee'), 'taupe':('Taupe','رمادي بني','#8a7a68'),
 'ardoise':('Bleu ardoise','أزرق رمادي','#4a5a75'), 'sauge':('Vert sauge','أخضر فاتح','#8ea386'), 'rouille':('Rouille','قرميدي','#a9501f'),
 'chocolat':('Marron chocolat','بني شوكولاتة','#3b2a22'),
 'kaki':('Kaki','كاكي','#8a866b'),
 'prune':('Prune','برقوقي','#6e5660'), 'bleu':('Bleu','أزرق','#6a7f9e'), 'grisbleu':('Gris bleuté','رمادي مزرق','#6d7a80'),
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
 ('rf568074','RF 5_68074','mailles','pulls',299,['M','L','XL','XXL'],'Pull en laine à col polo rayé','كنزة صوف مخططة بياقة بولو',['marinegris','beigeanth']),
 ('rf266258','RF 266258','vestes','blousons',1190,['M','L','XL','XXL'],'Blouson effet cachemire','جاكيت بملمس الكشمير',['brun','anthracite','beige']),
 ('bk8621','Bk8621-31','mailles','pulls',249,['S','M','L','XL','XXL'],'Pull maille fine demi-zip','كنزة رقيقة بنصف سحاب',['roi','ecru','bordeaux','noir','gris','marine']),
 ('rfm863','RFM-863','mailles','pulls',269,['S','M','L','XL'],'Pull col rond texturé','كنزة برقبة دائرية منقوشة',['beige','blanc','noir']),
 ('chpique','','chemises','unies',199,['S','M','L','XL','XXL'],'Chemise piqué 100 % coton, coupe régulière','قميص بيكي قطن 100% بقصة عادية',['marine','beige','blanc','gris','rose','lavande']),
 ('tdcm','','mailles','pulls',239,['L','XL','2XL','3XL'],'Pull à col montant, maille douce','كنزة بياقة نصف عالية ناعمة',['vert','taupe','brun','anthracite','ardoise','noir']),
 ('smkpierres','','costumes',None,1690,[46,48,50,52,54,56,58],'Smoking noir 3 pièces, col satin à pierres','سموكينغ أسود 3 قطع بياقة ساتان مرصعة',['noir']),
 ('rf6644','RF 6644','mailles','pulls',279,['M','L','XL','XXL'],'Pull col rond stretch','كنزة مطاطية برقبة دائرية',['sauge','brun','ecru','ardoise','noir']),
 ('troule','','mailles','pulls',249,['M','L','XL','XXL'],'Pull col roulé stretch','كنزة مطاطية برقبة ملفوفة',['rouille','gris','camel','brun']),
 ('rf007','R.F 007','mailles','pulls',279,['S','M','L','XL'],'Pull torsadé col zippé','كنزة مضفورة بياقة بسحاب',['marron','ciel','blanc','vert','marine','gris','noir','ecru','bordeaux','beige']),
 ('vcarreaux','','vestes','blazers',599,[46,48,50,52,54,56,58],'Veste à carreaux, coupe slim','سترة بمربعات بقصة ضيقة',['prune','gris','bleu','grisbleu']),
 ('c4002','MOD 4002 REF 008','costumes',None,699,[44,46,48,50,52,54,56,58,60,62],'Costume uni 2 pièces','بدلة سادة من قطعتين',['roi','taupe','noir','gris','marine']),
 ('xsm73','XSM73','vestes','blazers',499,[46,48,50,52,54,56],'Veste blazer, coupe slim','سترة بليزر بقصة ضيقة',['bordeaux','ecru','marine','noir','camel','taupe','beige','gris']),
 ('rf55678','RF 55678','vestes',None,399,[50,52,54,56,58],'Veste sans manches','سترة بدون أكمام',['brun','marine']),
 ('rf5543','RF 5543','mailles','pulls',249,['M','L','XL','XXL'],'Pull col rond rayé','كنزة مخططة برقبة دائرية',['taupe','marine','camel','bordeaux']),
 ('c3carreaux','','costumes',None,1290,[48,50,56,58],'Costume 3 pièces à carreaux, coupe slim','بدلة بمربعات من 3 قطع بقصة ضيقة',['bleu','anthracite','gris']),
 ('rf800','RF:800','chaussures','mules',349,[40,41,42,43,44],'Sabot en cuir grainé à boucle','صابو جلد محبب بإبزيم',['beige','marine','marron','noir']),
 ('sabot','','chaussures','mules',369,[40,41,42,43,44],'Sabot 100 % cuir, semelle EVA','صابو جلد 100% بنعل خفيف EVA',['brun','noir']),
 ('bdaim','','vestes','blousons',690,['M','L','XL','XXL','3XL','4XL'],'Blouson zippé effet daim, coupe slim','جاكيت بسحاب بملمس الشمواه، قصة ضيقة',['chocolat']),
 ('bpied','','vestes','blousons',449,['L','XL','XXL','3XL'],'Bomber zippé à fines rayures','بومبر بسحاب بخطوط رفيعة',['kaki','marine']),
]
OLD={'bdaim':840}  # prix barré fixé par le patron (14/12), à la place de la règle de js/site.js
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
       'dar':'جديد في المتجر.'+(f' المرجع {ref}.' if ref else '')+(' متوفر بلونين.' if len(cols)==2 else f' متوفر بـ {len(cols)} ألوان.' if len(cols)>1 else '')}
    if sub: p['sub']=sub
    if sizes: p['sizes']=sizes
    if mid in OLD: p['old']=OLD[mid]
    out.append(p)
js='/* Nouveautés (une fiche par modèle, couleurs avec leurs photos) — généré par assets/new/nouveautes.py */\nwindow.MZ_NEW = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(here,'../../js/nouveautes.js'),'w',encoding='utf-8',newline='\n').write(js)
print(len(out),'modèles,',sum(len(p['colors']) for p in out),'couleurs,',sum(len(c['imgs']) for p in out for c in p['colors']),'photos')
