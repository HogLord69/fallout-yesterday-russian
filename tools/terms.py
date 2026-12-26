import glob,re,collections,sys,os,json
sys.stdout.reconfigure(encoding='utf8')
import fymsg
S='../source/text/'
T=collections.defaultdict(collections.Counter); pairs=[]
for f in glob.glob(S+'english/game/*.msg'):
    b=os.path.basename(f); e={i:t for i,_,t,_,_ in fymsg.read(f)[1]}; r={i:t for i,_,t,_,_ in fymsg.read(S+'russian/game/'+b)[1]}
    for i,t in e.items():
        u=r.get(i,'').strip(); t=t.strip()
        if not u or not re.search('[А-Яа-я]',u): continue
        pairs.append((b,t,u))
        if b in('scrname.msg','pro_crit.msg','map.msg','pro_item.msg','worldmap.msg','editor.msg','perk.msg','skill.msg','stat.msg','trait.msg','pro_scen.msg','fy_strings.msg','proto.msg','combat.msg','quests.msg','pipboy.msg','clues.msg') and len(t.split())<=4 and t[:1].isupper() and not re.search('[.!?%:]$',t): T[t][u]+=1 if b in('pro_scen.msg','scrname.msg') else 3
D=collections.Counter(); ex={}
for f in glob.glob(S+'english/dialog/*.msg'):
    for i,_,t,_,_ in fymsg.read(f)[1]:
        for m in re.finditer(r"(?<![.!?\"'\[*:-] )(?<!^)(?<![\"'\[*:])\b([A-Z][a-zA-Z']+(?:(?: of| the| de)? [A-Z][a-zA-Z']+)*)",t):
            D[re.sub(r"'s$","",m[1])]+=1
if __name__=='__main__':
    json.dump({k:v.most_common(3) for k,v in T.items()},open('../work/terms.json','w',encoding='utf8'),ensure_ascii=False)
    print(len(T),'terms;',len(D),'dialogue names')
    skip=set("I I'm I'll I've I'd You OK The It And But No".split())
    a=[];b=[]
    for k,n in D.most_common(700):
        if k in skip: continue
        if k in T: a.append(f'{k}={"/".join(x for x,_ in T[k].most_common(2))}({n})')
        else:
            R=re.compile(r'\b'+re.escape(k)+r'\b'); s=[u for _,t,u in pairs if len(t)<90 and R.search(t)][:2]
            b.append(f'{k}({n}): '+' || '.join(x[:60] for x in s))
    print(' ; '.join(a)); print('\n--- no exact'); print('\n'.join(b[:330]))
