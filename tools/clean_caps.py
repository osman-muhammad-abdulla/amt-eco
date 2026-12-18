# لابردنی نووسینی زیادە لە ژێرنووسی وێنەکان و تێبینیی ڤیدیۆکان (داوای مامۆستا، ١٩ی ١٢ی ٢٠٢٦):
# «کتێب، لاپەڕە …»، «وێنەی کتێب (لاپەڕە …)»، «وێنەی دەرەکی»، «مامۆستا ناردوویەتی».
# دوایین هەنگاو، پاش add_images و set_images و add_videos: python tools/clean_caps.py "پاکێجی وانەکان"
import json,sys,os,glob,re
D=sys.argv[1] if len(sys.argv)>1 else 'packs/out'
N=r'[٠-٩0-9]+(?:\s*[–-]\s*[٠-٩0-9]+)?'
R=[(r'^(?:وێنەی|هێڵکاری)\s+کتێب\s*\(لاپەڕە\s*'+N+r'\)\s*:?\s*',''),
   (r'خشتەی\s*('+N+r')ی\s*کتێب\s*\(لاپەڕە\s*'+N+r'\)','خشتەی \\1'),
   (r'\s*\(کتێب،?\s*لاپەڕە\s*'+N+r'\)',''),
   (r'\s*[—-]\s*کتێب،?\s*لاپەڕە\s*'+N,''),
   (r'\s*\(?وێنەی\s+کتێب\s*\(?لاپەڕە\s*'+N+r'\)?\)?',''),
   (r'^\s*کتێب،?\s*لاپەڕە\s*'+N+r'\s*$',''),
   (r'^\s*وێنەی دەرەکی\s*$',''),
   (r'\s*[—·]\s*تەنها بۆ ڕوونکردنەوە',''),
   (r'\s*[—-]\s*وێنەی کتێب\s*$',''),
   (r'\s*\(کتێب\)',''),]
def cap(c):
    for a,b in R: c=re.sub(a,b,c)
    return c.strip(' ·—-:')
def note(t): return re.sub(r'\s*مامۆستا ناردوویەتی[؛;،.]?','',t).strip()
ch=0
for f in glob.glob(os.path.join(D,'econ1*-t*.json')):
    p=json.load(open(f,encoding='utf8')); m=False
    for s in p['slides']:
        if s.get('cap'):
            c=cap(s['cap'])
            if c!=s['cap']: s['cap']=c; m=True
        if s.get('ytNote'):
            t=note(s['ytNote'])
            if t!=s['ytNote']: s['ytNote']=t; m=True
    if m:
        v=str(p.get('v',1)).split('-')[0]; p['v']=int(v)+1 if v.isdigit() else 2
        json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1); ch+=1
print('packs changed',ch)
