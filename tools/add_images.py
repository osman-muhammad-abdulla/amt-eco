# وێنەی زیادە بۆ سلایدەکان (لە tools/img<پۆل>.json). دووبارە جێبەجێکردنی بێ کێشەیە.
# python tools/add_images.py 11 packs/out
import json,sys,os
G=sys.argv[1]; D=sys.argv[2] if len(sys.argv)>2 else 'packs/out'
M=json.load(open(os.path.join(os.path.dirname(__file__),f'img{G}.json'),encoding='utf8'))
added=0
for les,imgs in M.items():
    f=os.path.join(D,f'econ{G}-{les}.json'); p=json.load(open(f,encoding='utf8'))
    have={s.get('img') for s in p['slides']}
    free=[i for i,s in enumerate(p['slides']) if not s.get('img') and not s.get('yt')]
    ch=False
    for im in imgs:
        if im['img'] in have or not free: continue
        i=free.pop(0); p['slides'][i]['img']=im['img']; p['slides'][i]['cap']=im['cap']; have.add(im['img']); ch=True; added+=1
    if ch:
        v=str(p.get('v',1)).split('-')[0]
        p['v']=int(v)+1 if v.isdigit() else 2
        json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('added',added)
