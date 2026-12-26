"""Make place and people names in the shipped Russian UI consistent -> ui_overrides.json {file: {id or '*': text}}"""
import re,json,glob,os,sys,fymsg
S=fymsg.__file__.replace('\\','/').rsplit('/',2)[0]+'/source/text/'
AD={'Форт':'ый','Форта':'ого','Форте':'ом','Фортом':'ым','Форту':'ому'}
def cap(a,b): return b[0].upper()+b[1:] if a[0].isupper() else b
def kup(m):
    e={'Купол':'ий','Купола':'ого','Куполе':'ом','Куполом':'им','Куполу':'ому'}[m[1]]; return 'Боулдерск'+e+' '+m[1]
def nur(m):
    p=(m[1] or ''); w=m[2]
    if w in('Детская','Детскую','Ясли'): return p+'Питомник'
    if w=='Яслях' or re.fullmatch(r'(в|В|о|на|О) ',p): return p+'Питомнике'
    return p+'Питомника'
R=[(r'Circle Junction',[(r'Кольцев\w+ Развязк\w+',lambda m:'Сёркл-Джанкшн'),(r'С[её]р?кл-Джанкш[ие]?н',lambda m:'Сёркл-Джанкшн'),(r'Круговом перекрёстке',lambda m:'Сёркл-Джанкшн'),(r'\b(в|с) Поворот(?:е|ом)\b',lambda m:m[1]+' Сёркл-Джанкшн')]),
(r'Abandon',[(r'(Форт(?:а|е|ом|у)?) Отречение',lambda m:m[1]+' Заброшенн'+AD[m[1]])]),
(r'Dam\b|DAM\b',[(r'([Пп])лотин(\w*)',lambda m:('Д' if m[1]=='П' else 'д')+'амб'+m[2]),(r'ПЛОТИН(\w*)',lambda m:'ДАМБ'+m[1])]),
(r'Motherlode',[(r'Мадерлода',lambda m:'Главной Жилы'),(r'(?:Золот|Материнск|Главн)(ая|ой|ую) [Жж]ил(\w+)',lambda m:'Главн'+m[1]+' Жил'+m[2])]),
(r'Twin Mothers',[(r'Двух Матерей',lambda m:'Матерей-Близнецов'),(r'Две Матери',lambda m:'Матери-Близнецы'),(r'Двух Матерях',lambda m:'Матерях-Близнецах'),(r'(Матер\w+)-б',lambda m:m[1]+'-Б')]),
(r'Hangdog',[(r'Хэнгдогов',lambda m:'Псовых'),(r'Хэнгдоги',lambda m:'Псовые'),(r'Хэнгдогам\b',lambda m:'Псовым')]),
(r'Burham',[(r'Бурхэм',lambda m:'Бёрхэм')]),
(r'Nursery',[(r'((?:[вВоОн]|на) )?\b(Детск(?:ая|ой|ую)|Ясли|Яслях)\b',nur)]),
(r'Alkaya',[(r'Алка',lambda m:'Алька')]),(r'Measles',[(r'\bКор(?:ь|и)\b',lambda m:'Мизлс')]),(r'Bajar',[(r'Баджар',lambda m:'Бахар')]),
(r'Damnation',[(r'(Форт\w*) Проклятие',lambda m:m[1]+' Проклятия')]),(r'Desolation',[(r'(Форт\w*) Запустение',lambda m:m[1]+' Запустения')]),
(r'Shady Sands',[(r'Шэйди[ -]Сэндс',lambda m:'Шейди-Сэндс')]),(r'Boneyard',[(r'Бонъярд',lambda m:'Боунярд')]),
(r'Boulder Dome',[(r'(Купол(?:а|е|ом|у)?) Боулдера?\b',kup)]),(r'Will[ei]m',[(r'Уиллем',lambda m:'Виллем')]),
(r'Cheete',[(r'Ле Шет',lambda m:'Ле Чит')]),(r'Kelvo',[(r'Кельво',lambda m:'Келво')]),(r'ARGOS',[(r'АРГОС\w*',lambda m:'ARGOS')]),(r'ZAX',[(r'ЗАКС\w*',lambda m:'ZAX')]),
(r'Blackfoot',[(r'Блэкфуты',lambda m:'Черноногие'),(r'Блэкфутов|Блэкфут',lambda m:'Черноногих')]),
(r'^Rake$',[]),(r'Moletown',[(r'(Кротов\w+) город(\w*)\b',lambda m:m[1]+' Город'+{'':'ок','а':'ка','ом':'ком','е':'ке','у':'ку'}.get(m[2],m[2]))]),
(r'Baseline',[(r'Бейслайн',lambda m:'Бейзлайн')]),(r'Rad-X',[(r'Рад-Х',lambda m:'Рад-Икс')])]
def fix(e,u):
    for en,subs in R:
        if re.search(en,e):
            for a,b in subs: u=re.sub(a,b,u)
    u=u.replace('Без неё Питомника не','Без неё Питомнику не')
    return u
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8'); out={}; n=0; show=[]
    for f in glob.glob(S+'english/game/*.msg')+glob.glob(S+'english/cuts/*'):
        g=f.replace('english','russian'); b=os.path.basename(f)
        if f.endswith('.msg'):
            r={i:t for i,_,t,_,_ in fymsg.read(g)[1]}; P=[(i,t,r.get(i,'')) for i,_,t,_,_ in fymsg.read(f)[1]]
        else: P=[('*',open(f,'rb').read().decode('utf8','replace'),open(g,'rb').read().decode('utf-8-sig'))]
        for i,e,u in P:
            v=fix(e,u)
            if v!=u: out.setdefault(b,{})[str(i)]=v; n+=1; show.append((b,i,u,v,e))
    json.dump(out,open(S+'../../ui_overrides.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(n,{k:len(v) for k,v in out.items()})
    for b,i,u,v,e in show:
        if re.search('Nursery|Measles|Rake|Twin Moth|Поворот|Junction|Motherl',e) and len(e)<160: print(b,i,'|',e,'|',v)
