"""Count how each English name was rendered, dialogue and interface apart."""
import glob,os,re,collections,json,fymsg
P=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))).replace('\\','/')+'/'
T=[('Baggers','Баггер|[Мм]ешочник'),('Bares','Скалозуб|Барес\\w*'),('Grins','Ухмылк|Гринс'),('Battery','Аккумулятор|Батт?ер\\w*'),('Box\\b','Ящик|Коробк'),('Cinch','Чинч|Синч'),('Coffle|coffle','колонн|верениц|караван'),('Downtown','Центр|центр|Кромк|Даунтаун'),('\\bRim\\b','Кромк|Обод|Кра[йюея]'),('Fast-Hands','Быстрые Руки|Быстры\\w+ Рук\\w*|Быстрорук'),('Firearms','Оружи\\w+ Фриды|Огнестрел\\w* Фриды'),('Halloran','Халлоран|Хэллоран'),('Hock-[Ii]t','Залож\\w+ \\w* ?Боб|Сда\\w+ Боб'),('Isaac','Айзек|Исаак|Айзак'),('Jimmy T','Джимми Ти?\\b'),('Joanne','Джоанн?а?'),('Ledger','Гроссбух|Книг\\w Уч'),('[Ll]ook [Oo]ut [Bb]elow','Берегись|Поберегись'),('Lowery','Лоуэри|Лоури'),('Lucky 17','Счастлив\\w+[ -]17'),('Mary Green','Мэри Зел|Зеленоглаз'),('Explorer Corps','корпус\\w*'),('Nuclear Nellie','Ядерн\\w+|Атомн\\w+'),('\\bPatch\\b','Пэтч|Патч'),('Powder Gang|powder gang','[Пп]одрывник|[Пп]орохов'),('Raycroft','Рэйкрофт|Рейкрофт'),('Save-Mart','С[еэ]йв-Март'),('[Ss]mooch','смуч|Смуч|чмок|поцелу'),('Yale','Яйл|Йейл|Йель'),('yapping','Тявк|тявк|брехлив'),('Ailis','Айлис|Эйлис'),('Boardwalk','Бордуок|набережн'),('King Scorpion|king scorpion|Scorpion King','[Цц]ар\\w+|[Кк]орол\\w+'),('Atom\\b','Атом'),('Chief-of-Ten|chief-of-ten','[Вв]ожд\\w+ [Дд]есят|[Дд]есятник'),('FEV','ВРЭ|FEV|ФЕВ'),('Rust [Hh]ook','Ржав\\w+ Крюк|Ржав\\w+ крюк'),('dire wol','лютоволк|\\w+ волк'),('Rhynn','рядовой|рядовая'),('G\\.?E\\.?C\\.?K','ГЭКК|Г\\.Э\\.К\\.К|GECK'),('Surfacer|up-there folk','[Вв]ерхни\\w|[Вв]ерхн\\w+ народ|[Нн]аземник')]
def load():
    for f in glob.glob(P+'source/text/english/dialog/*.msg'):
        n=os.path.basename(f); g=P+'build/data/text/russian/dialog/'+n
        r={i:t for i,_,t,_,_ in fymsg.read(g)[1]}
        for i,_,t,_,_ in fymsg.read(f)[1]: yield 'D',n,i,t,r.get(i,'')
    for f in glob.glob(P+'source/text/english/game/*.msg'):
        n=os.path.basename(f); g=P+'build/data/text/russian/game/'+n
        if not os.path.exists(g): g=P+'source/text/russian/game/'+n
        r={i:t for i,_,t,_,_ in fymsg.read(g)[1]}
        for i,_,t,_,_ in fymsg.read(f)[1]: yield 'U',n,i,t,r.get(i,'')
if __name__=='__main__':
    L=list(load()); print(len(L))
    for en,ru in T:
        c={'D':collections.Counter(),'U':collections.Counter()}; none=[]
        for k,n,i,e,r in L:
            if re.search(en,e):
                m=re.findall(ru,r)
                if m:
                    for x in set(m): c[k][x]+=1
                else: c[k]['-']+=1; none.append(r[:60])
        print(en,'| D',dict(c['D'].most_common(9)),'| U',dict(c['U'].most_common(6)))
