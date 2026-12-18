# ڤیدیۆی زیادە کە مامۆستا ناردوویەتی (tools/extra_videos.json). دووبارە جێبەجێکردنی بێ کێشەیە.
# python tools/add_videos.py packs/out
import json,sys,os
D=sys.argv[1] if len(sys.argv)>1 else 'packs/out'
M=json.load(open(os.path.join(os.path.dirname(__file__),'extra_videos.json'),encoding='utf8'))
n=0
for k,vids in M.items():
    f=os.path.join(D,k+'.json'); p=json.load(open(f,encoding='utf8')); S=p['slides']
    have={s.get('yt') for s in S}; ch=False
    for v in vids:
        if v['yt'] in have: continue
        last=max([i for i,s in enumerate(S) if s.get('yt')],default=len(S)-2)
        S.insert(last+1,{"title":"ڤیدیۆ 🎬 (دەرەکی)","body":"","img":"","cap":"","yt":v['yt'],"ytNote":v['ytNote']}); have.add(v['yt']); ch=True; n+=1
    if ch:
        vv=str(p.get('v',1)).split('-')[0]; p['v']=int(vv)+1 if vv.isdigit() else 2
        json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('added',n)
