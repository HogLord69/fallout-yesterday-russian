"""List (no args) or apply (GAME dir) translations of player-visible strings kept in data/*.json. strays.json: {english: russian}."""
import json,re,sys,glob,os
import fymsg
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
F='addictions companion_agendas companion_wants critter_attacks faction_patrols hunger levelupfloats techs recipes buildables escort steal bartender beastlord caravan_companies foodvendor lawman raider security slaver thief trapper farmer gunsmith drugdealer'.split()
SK=re.compile(r'(comment|note|_doc|/_|lookupName|script|sound|mapName|key$|type$|homeArea|nukedAreas|companies)',re.I)
def own():
    s=set()
    for f in glob.glob(P+'source/text/english/game/*.msg'): s|={' '.join(t.split()) for _,_,t,_,_ in fymsg.read(f)[1]}
    return s
def walk(o,p,par):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'/'+k,o)
    elif isinstance(o,list):
        for v in o: yield from walk(v,p+'[]',par)
    elif isinstance(o,str): yield p,o,par
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8'); O=own(); seen=set()
    for n in F:
        for p,s,par in walk(json.load(open('F:/FalloutYesterday-0.7.0/data/'+n+'.json',encoding='utf-8-sig')),'',None):
            if SK.search(p) or not re.search('[a-z]{2,}',s) or s in seen or ' '.join(s.split()) in O or not (' ' in s or 'name' in p): continue
            seen.add(s); m=[k for k in par if re.search('msg',k,re.I)]
            print(n,p.split('/')[-1],m or '','|',s)
