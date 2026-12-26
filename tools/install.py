"""Copy build/data into the game. Keeps each original once in work/orig and lists every installed file."""
import os,shutil,json,sys
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')+'/'; G='F:/FalloutYesterday-0.7.0/data/'; B=P+'build/data/'
L=P+'installed.json'; old=json.load(open(L)) if os.path.exists(L) else {'added':[],'replaced':[]}
if '--uninstall' in sys.argv:
    for r in old['added']:
        if os.path.exists(G+r): os.remove(G+r)
    for r in old['replaced']: shutil.copy2(P+'work/orig/'+r,G+r)
    os.remove(L); print('removed',len(old['added']),'restored',len(old['replaced'])); sys.exit()
n=0
for d,_,fs in os.walk(B):
    for f in fs:
        s=os.path.join(d,f).replace('\\','/'); r=s[len(B):]
        if r not in old['added'] and r not in old['replaced']:
            if os.path.exists(G+r):
                os.makedirs(os.path.dirname(P+'work/orig/'+r),exist_ok=True); shutil.copy2(G+r,P+'work/orig/'+r); old['replaced'].append(r)
            else: old['added'].append(r)
        os.makedirs(os.path.dirname(G+r),exist_ok=True); shutil.copy2(s,G+r); n+=1
json.dump(old,open(L,'w'),indent=0); print('installed',n,'added',len(old['added']),'replaced',old['replaced'])
