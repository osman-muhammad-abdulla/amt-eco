# دانانی وێنەی دیاریکراو لەسەر سلایدی دیاریکراو (tools/set_images.json). دوای add_images جێبەجێ بکە.
import json,sys,os
D=sys.argv[1] if len(sys.argv)>1 else 'packs/out'
L=json.load(open(os.path.join(os.path.dirname(__file__),'set_images.json'),encoding='utf8')); ch={}
for e in L:
    f=os.path.join(D,e['pack']+'.json'); p=ch.get(f) or json.load(open(f,encoding='utf8')); ch[f]=p
    s=p['slides'][e['slide']]
    if s.get('yt'): continue
    s['img']=e['img']; s['cap']=e['cap']
for f,p in ch.items():
    v=str(p.get('v',1)).split('-')[0]; p['v']=int(v)+1 if v.isdigit() else 2
    json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('set',len(L))
