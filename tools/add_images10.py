# وێنەی زیادە بۆ سلایدەکانی پۆلی ١٠ (لە tools/img10.json). دووبارە جێبەجێکردنی بێ کێشەیە.
# پاش دروستکردنەوەی پاکێجەکان: python tools/add_images10.py packs/out
import json,sys,os
D=sys.argv[1] if len(sys.argv)>1 else 'packs/out'
M=json.load(open(os.path.join(os.path.dirname(__file__),'img10.json'),encoding='utf8'))
added=0
for les,imgs in M.items():
    f=os.path.join(D,f'econ10-{les}.json'); p=json.load(open(f,encoding='utf8'))
    have={s.get('img') for s in p['slides']}
    free=[i for i,s in enumerate(p['slides']) if not s.get('img') and not s.get('yt')]
    ch=False
    for im in imgs:
        if im['img'] in have or not free: continue
        i=free.pop(0); p['slides'][i]['img']=im['img']; p['slides'][i]['cap']=im['cap']; have.add(im['img']); ch=True; added+=1
    if ch:
        p['v']=int(str(p.get('v',1)).split('-')[0])+1 if str(p.get('v',1)).split('-')[0].isdigit() else 2
        json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('added',added)
