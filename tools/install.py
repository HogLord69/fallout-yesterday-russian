"""Install the translation: everything goes into patch099.dat (archives override loose files), except the data/*.json
files the game ships loose, which are replaced in place. Originals are kept in work/orig. --uninstall puts all back."""
import os,shutil,json,sys,struct,zlib
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')+'/'; GR='F:/FalloutYesterday-0.7.0/'; G=GR+'data/'; B=P+'build/data/'
L=P+'installed.json'; old=json.load(open(L)) if os.path.exists(L) else {'added':[],'replaced':[]}; DAT=GR+'patch099.dat'
if os.path.exists(DAT) and not old.get('dat'): sys.exit('patch099.dat exists and is not ours')
def drop_loose():
    for r in old['added']:
        if os.path.exists(G+r):
            os.remove(G+r); d=os.path.dirname(G+r)
            while d+'/'!=G and not os.listdir(d): os.rmdir(d); d=os.path.dirname(d)
    n=len(old['added']); old['added']=[]; return n
if '--uninstall' in sys.argv:
    n=drop_loose()
    for r in old['replaced']: shutil.copy2(P+'work/orig/'+r,G+r)
    if old.get('dat'): os.remove(DAT)
    os.remove(L); print('removed; loose',n,'restored',len(old['replaced'])); sys.exit()
items=[]
for d,_,fs in os.walk(B):
    for f in fs:
        s=os.path.join(d,f).replace('\\','/'); r=s[len(B):]
        if r in old['replaced']: shutil.copy2(s,G+r)
        elif os.path.exists(G+r) and r not in old['added']:
            os.makedirs(os.path.dirname(P+'work/orig/'+r),exist_ok=True); shutil.copy2(G+r,P+'work/orig/'+r); old['replaced'].append(r); shutil.copy2(s,G+r)
        else: items.append((r.replace('/','\\'),open(s,'rb').read()))
items.sort(key=lambda x:x[0].lower()); body=bytearray(); tree=bytearray(struct.pack('<I',len(items)))
for n,b in items:
    z=zlib.compress(b,9); c=len(z)<len(b); q=z if c else b; nb=n.encode('ascii')
    tree+=struct.pack('<I',len(nb))+nb+struct.pack('<BIII',int(c),len(b),len(q),len(body)); body+=q
open(DAT+'.tmp','wb').write(bytes(body)+bytes(tree)+struct.pack('<II',len(tree),len(body)+len(tree)+8)); os.replace(DAT+'.tmp',DAT)
old['dat']=True; n=drop_loose(); json.dump(old,open(L,'w'),indent=0)
print('patch099.dat',len(items),'files; loose json',len(old['replaced']),'; old loose files removed',n)
