"""work/out + ui_overrides.json + files/ -> build/data (UTF-8, laid out as the game's data folder)."""
import glob,os,json,re,sys,shutil,fymsg,check,strays,harmony
sys.stdout.reconfigure(encoding='utf8')
P=strays.P; B=P+'build/data/'
tr={}; miss=0
for f in sorted(glob.glob(P+'work/out/b*.txt')):
    o,_=check.rd(f,0)
    for (n,i),t in o.items(): tr.setdefault(n,{})[i]=t
shutil.rmtree(P+'build',ignore_errors=True)
def put(p,t): os.makedirs(os.path.dirname(B+p),exist_ok=True); open(B+p,'w',encoding='utf8',newline='').write(t)
nl=0
for f in glob.glob(P+'source/text/english/dialog/*.msg'):
    n=os.path.basename(f)[:-4]; t,E=fymsg.read(f); o=[];pos=0;by={}
    for i,_,s,a,b in E:
        c=re.sub(r'\s*\r?\n\s*',r'\\n',s.strip())
        if not c or not re.search('[A-Za-z]',c): continue
        r=tr.get(n,{}).get(i) or by.get(c)
        if r is None: miss+=1; continue
        by.setdefault(c,r); lead=s[:len(s)-len(s.lstrip())]; tail=s[len(s.rstrip()):]
        r=harmony.fix('D',n,i,c,r); o+=[t[pos:a],lead+r.strip().replace('\\n','\n')+tail]; pos=b; nl+=1
    put('text/russian/dialog/'+os.path.basename(f),''.join(o)+t[pos:])
U=json.load(open(P+'ui_overrides.json',encoding='utf8')); extra=P+'ui_edits.json'
if os.path.exists(extra):
    for f,d in json.load(open(extra,encoding='utf8')).items(): U.setdefault(f,{}).update(d)
for g in glob.glob(P+'source/text/russian/game/*.msg'):
    f=os.path.basename(g); en={i:x for i,_,x,_,_ in fymsg.read(P+'source/text/english/game/'+f)[1]} if os.path.exists(P+'source/text/english/game/'+f) else {}
    for i,_,x,_,_ in fymsg.read(g)[1]:
        old=U.get(f,{}).get(str(i),x); new=harmony.fix('U',f,i,en.get(i,''),old)
        if new!=x: U.setdefault(f,{})[str(i)]=new
if harmony.unused: print('edits unused',harmony.unused)
for f,d in U.items():
    if '*' in d: put('text/russian/cuts/'+f,d['*']); continue
    t,E=fymsg.read(P+'source/text/russian/game/'+f); o=[];pos=0
    for i,_,s,a,b in E:
        if str(i) in d: o+=[t[pos:a],d[str(i)]]; pos=b
    put('text/russian/game/'+f,''.join(o)+t[pos:])
S=json.load(open(P+'strays.json',encoding='utf8')); used=set()
for n in strays.F:
    t=open('F:/FalloutYesterday-0.7.0/data/'+n+'.json',encoding='utf-8-sig',newline='').read()
    if os.path.exists(P+'work/orig/'+n+'.json'): t=open(P+'work/orig/'+n+'.json',encoding='utf-8-sig',newline='').read()
    u=t
    for e,r in S.items():
        k=': '+json.dumps(e,ensure_ascii=False); q=json.dumps(e,ensure_ascii=False)
        if q in u: u=u.replace(q,json.dumps(r,ensure_ascii=False)); used.add(e)
    if u!=t: json.loads(u); put(n+'.json',u)
if set(S)-used: print('strays not found',[x[:40] for x in set(S)-used][:9])
if os.path.isdir(P+'files'): shutil.copytree(P+'files',B,dirs_exist_ok=True)
print('dialogue lines',nl,'untranslated',miss,'files',sum(len(x[2]) for x in os.walk(B)))
