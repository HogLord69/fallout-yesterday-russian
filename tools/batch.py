"""Cut the English dialogue into batches, each line tagged from the decompiled scripts."""
import glob,re,collections,os,json,sys,struct
import fymsg
from dat2 import Dat2
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
lst=[l.split('.')[0].strip().lower() for l in open(P+'work/int/scripts.lst',encoding='cp1252')]
tag=collections.defaultdict(lambda:collections.defaultdict(set))
CALL=re.compile(r'(giq_option|gsay_reply|gsay_option|gsay_message|float_msg|display_msg)\((.*)')
PAIR=re.compile(r'(?<![\w.])(\d{1,5}), (?:(\d{2,5})\b|random\((\d+), (\d+)\))')
for f in glob.glob(P+'work/ssl/*.ssl'):
    cond=[]
    for ln in open(f,encoding='cp1252',errors='replace'):
        m=CALL.search(ln)
        if not m: continue
        fn,a=m[1],m[2]; iq=0; st=0
        if fn=='giq_option':
            q=re.match(r'(-?\d+), ',a); iq=int(q[1]) if q else 0; a=a[q.end():] if q else a
        for p in PAIR.finditer(a):
            k=int(p[1])-1
            if not 0<=k<len(lst): continue
            ids=[int(p[2])] if p[2] else range(int(p[3]),min(int(p[4]),int(p[3])+200)+1)
            t={'giq_option':'Pd' if iq<0 else 'P','gsay_option':'P','gsay_reply':'N','gsay_message':'N','float_msg':'F','display_msg':'D'}[fn]
            for i in ids:
                tag[lst[k]][i].add(t)
                if ' + ' in a and 'message_str' in a: tag[lst[k]][i].add('+')
            if fn=='giq_option' and 'message_str' not in a: break
# names and genders
d=Dat2('F:/FalloutYesterday-0.7.0/patch001.dat'); sex=collections.defaultdict(collections.Counter)
import zlib
fh=open(d.path,'rb')
for k in d.list('proto/critters/'):
    if not k.endswith('.pro'): continue
    c,r,s,o=d.entries[k]; fh.seek(o); b=fh.read(s if c else r); b=zlib.decompress(b) if c else b
    if len(b)<44+35*4: continue
    sid=struct.unpack('>i',b[28:32])[0]; g=struct.unpack('>i',b[48+34*4:52+34*4])[0]
    if sid>0 and g in(0,1): sex[(sid&0xffffff)][g]+=1
sn={i:t for i,_,t,_,_ in fymsg.read(P+'source/text/english/game/scrname.msg')[1]}
sr={i:t for i,_,t,_,_ in fymsg.read(P+'source/text/russian/game/scrname.msg')[1]}
idx={n:i for i,n in reversed(list(enumerate(lst)))}
files=[]
for f in sorted(glob.glob(P+'source/text/english/dialog/*.msg')):
    n=os.path.basename(f)[:-4]; seen={}; L=[]
    for i,_,t,_,_ in fymsg.read(f)[1]:
        s=t.strip()
        if not s or not re.search('[A-Za-z]',s): continue
        s=re.sub(r'\s*\r?\n\s*',r'\\n',s)
        if s in seen: continue
        seen[s]=i; g=tag[n].get(i,set())
        L.append(f"{i} [{'/'.join(sorted(g)) or '?'}] {s}")
    if not L: continue
    i=idx.get(n); h=''
    if i is not None:
        g=sex.get(i) or {}; w='м' if g.get(0,0)>g.get(1,0) else 'ж' if g.get(1,0)>0 else '?'
        h=f" | {sn.get(i+101,'')} = {sr.get(i+101,'')} | пол по прототипу: {w}"
    files.append((n,h,L))
B=[];cur=[];sz=0
MAX=40000
def flush():
    global cur,sz
    if cur: B.append(cur); cur=[]; sz=0
for n,h,L in files:
    tot=sum(map(len,L))
    if sz and sz+tot>MAX*1.15: flush()
    part=[]
    for l in L:
        if sz>MAX and tot>MAX*1.15: cur.append((n,h,part)); part=[]; flush(); 
        part.append(l); sz+=len(l)
    cur.append((n,h,part))
    if sz>MAX*.9: flush()
flush()
T=json.load(open(P+'work/terms.json',encoding='utf8'))
core=open(P+'core_glossary.txt',encoding='utf8').read()
corek=set(x.strip().lower() for l in core.splitlines() for x in l.split(' = ')[0].split(','))
from terms import D
os.makedirs(P+'work/in',exist_ok=True); tc=collections.Counter()
for k,b in enumerate(B):
    body='\n'.join(f'### {n}{h}\n'+'\n'.join(L) for n,h,L in b)
    g=[]
    for m in sorted(set(re.findall(r"\b[A-Z][\w']+(?:(?: of| the)? [A-Z][\w']+){0,2}",body))):
        for q in {m,m.split()[0],m.split()[-1]}:
            if q in T and len(q)>2 and q.lower() not in corek and D[q]>0: g.append(f'{q}={T[q][0][0]}')
    g=sorted(set(g))
    open(P+f'work/in/b{k:03}.txt','w',encoding='utf8',newline='\n').write('#### ИМЕНА ИЗ ИНТЕРФЕЙСА (подсказка; обычные слова здесь могут не подходить): '+'; '.join(g)+'\n'+body+'\n')
    for _,_,L in b:
        for l in L: tc[re.search(r'\[(.*?)\]',l)[1]]+=1
print('batches',len(B),'sizes',min(os.path.getsize(P+f'work/in/b{k:03}.txt') for k in range(len(B))),max(os.path.getsize(P+f'work/in/b{k:03}.txt') for k in range(len(B))),'lines',sum(tc.values()),tc.most_common(14))
json.dump([[n for n,_,_ in b] for b in B],open(P+'work/batches.json','w'))
