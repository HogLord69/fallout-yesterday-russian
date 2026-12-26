import re,sys,json,strays
sys.stdout.reconfigure(encoding='utf8')
O=strays.own(); en={}
for n in strays.F:
    for p,s,par in strays.walk(json.load(open('F:/FalloutYesterday-0.7.0/data/'+n+'.json',encoding='utf-8-sig')),'',None):
        if strays.SK.search(p) or not re.search('[a-z]{2,}',s) or ' '.join(s.split()) in O or not (' ' in s or 'name' in p): continue
        en.setdefault(s,n)
out={}
for l in open(strays.P+'strays.txt',encoding='utf8'):
    a,b=l.rstrip('\n').split('|',1); m=[s for s in en if s==a] or [s for s in en if s.startswith(a)]
    if len(m)!=1: print('?',a,m)
    else: out[m[0]]=b
print('without translation',[s for s in en if s not in out]); json.dump(out,open(strays.P+'strays.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(out))
