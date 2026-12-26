import re,pickle,os,sys,names
C=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/work/lines.pkl'
def L():
    if not os.path.exists(C) or '--new' in sys.argv: pickle.dump(list(names.load()),open(C,'wb'))
    return pickle.load(open(C,'rb'))
def show(en,ru,neg=False,w=150,mx=40):
    print('##',en,'|',ru); n=0
    for k,f,i,e,r in L():
        if re.search(en,e) and bool(re.search(ru,r))!=neg:
            n+=1
            if n<=mx:
                m=re.search(ru,r) if not neg else re.search('.',r); s=max(0,m.start()-60) if m else 0
                print(k,f[:-4],i,'|',r[s:s+w].replace('\n',' '))
