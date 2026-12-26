"""Built files against English: same ids and audio, same tokens, no stray braces, valid UTF-8, no leftover English."""
import glob,os,re,json,collections,fymsg
P=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))).replace('\\','/')+'/'; bad=collections.defaultdict(list); n=0
TK=re.compile(r'%[ds]|<[A-Z_]+>|~')
for sub in('dialog','game'):
    for f in glob.glob(P+f'source/text/english/{sub}/*.msg'):
        b=os.path.basename(f); g=P+f'build/data/text/russian/{sub}/{b}'
        if not os.path.exists(g):
            if sub=='dialog': bad['missing file'].append(b)
            continue
        raw=open(g,'rb').read(); raw.decode('utf8')
        base=f if sub=='dialog' else P+'source/text/russian/game/'+b
        te,E=fymsg.read(base); tr,R=fymsg.read(g); n+=len(R)
        if [(x[0],x[1]) for x in E]!=[(x[0],x[1]) for x in R]: bad['ids'].append(b); continue
        if tr.count('{')!=te.count('{') or tr.count('}')!=te.count('}'): bad['braces'].append(b)
        for x,y in zip(E,R):
            if sorted(TK.findall(x[2]))!=sorted(TK.findall(y[2])) : bad['tokens'].append((b,x[0],TK.findall(x[2]),TK.findall(y[2])))
            if sub=='dialog' and bool(x[2].strip())!=bool(y[2].strip()): bad['blank'].append((b,x[0]))
            if sub=='dialog' and re.search(r'[A-Za-z]{3}',x[2]) and not re.search('[А-Яа-яЁё]',y[2]): bad['no Cyrillic'].append((b,x[0],y[2][:60]))
            if x[2][:1]==' '!=y[2][:1] or x[2][-1:]==' '!=y[2][-1:]: bad['edge space'].append((b,x[0]))
            w=set(re.findall(r'[А-Яа-яЁё]+[A-Za-z]+|[A-Za-z]+[А-Яа-яЁё]+',y[2]))
            if w: bad['mixed alphabets'].append((b,x[0],w))
for f in glob.glob(P+'build/data/**/*.json',recursive=True): json.load(open(f,encoding='utf-8-sig'))
print('lines',n)
for k,v in bad.items(): print(k,len(v),v[:45])
