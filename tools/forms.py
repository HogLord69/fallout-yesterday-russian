import re,sys,collections,var
def forms(en,rx):
    R=re.compile(en); c=collections.Counter()
    for e,u in var.P:
        if R.search(e): c.update(m if isinstance(m,str) else m[0] for m in re.findall(rx,u))
    print(en,dict(c))
for l in r'''Circle Junction	(?:Кольцев\w+ [Рр]азвязк\w*|С[её]\w*кл-\w+|Круго\w+ \w+|\w+ [Пп]оворот\w*|\w+ [Рр]азъезд\w*)
Fort Abandon	(?:Форт\w* (?:Отреч|Забр|Покин)\w+|Отречени\w+)
Hoover Dam|the Dam	(?:[Пп]лотин\w* Гувера|[Дд]амб\w* Гувера|Гувер-Дам\w*|Дамб\w*|Плотин\w*)
Motherlode	(?:Главн\w+ [Жж]ил\w*|Золот\w+ [Жж]ил\w*|Материнск\w+ \w+|Мадерло\w+|Маткин\w+ \w+)
Twin Mothers	(?:\w+ Матер\w*(?:-\w+)?|Матер\w+-\w+)
Hangdog	(?:Псов\w+|Хэнгдог\w*|Побит\w+ \w+)
Burham	Б\w+хэм-?\w*
Nursery	(?:Детск\w+|Питомник\w*|Ясл\w*)
Alkaya	Аль?ка\w+
Measles	(?:Мизлс\w*|Корь\w*|Кори)
Bajar|BAJAR	(?:Бахар\w*|Баджар\w*|БАХАР)
Fort Damnation	Форт\w* Прокля\w+
Fort Desolation	Форт\w* Запуст\w+
Shady Sands	Ш\w+[- ]С\w+
Boneyard	(?:Б\w+ярд\w*|Костян\w+ \w+)
Boulder Dome	(?:Купол\w* Боулдер\w*|Боулдер\w* [Кк]упол\w*)
Clark	(?:Уиллем\w*|Виллем\w*)
Le Cheete	Ле \w+
Kelvo	Кель?во
ARGOS	(?:ARGOS|АРГОС)
ZAX	(?:ZAX|ЗАКС)
Scaven	(?:Старьёвщ\w+|Скавен\w*|Падальщ\w+)
Reaver	(?:Рейвер\w*|Потрошит\w*|Разбойн\w+-\w+|Разбойн\w+)
Blackfoot	(?:Черноног\w+|Блэкфут\w*)
Rake	(?:Рейк\w*|Грабл\w*)
Moletown	(?:Крот\w+ \w+|Моултаун\w*)
Baseline	(?:Бей[зс]лайн\w*|Базов\w+ \w+)
Rad-X	Рад-\w+
Battery	(?:Баттери|Батаре\w+)
Dogtown	(?:Догтаун\w*|Пс\w+ \w+)
Warden	(?:Смотрител\w+|Надзирател\w+|Начальник\w* \w+|Варден\w*)
Overseer	(?:Смотрител\w+|Надзирател\w+)
Vault Dweller	(?:Жител\w+ Убеж\w+|Выход\w+ из \w+|Обитател\w+ \w+)
Hub	(?:Хаб\w*)
Initiate	(?:Послушни\w+|Посвящ\w+|Неофит\w*)
Knight	(?:Рыцар\w+)
Raider	(?:[Рр]ейдер\w*|[Нн]алётчи\w+)
raider	(?:рейдер\w*|налётчи\w+)
Crimson	«?[Бб]агров\w+ \w+
Mr\. Handy	(?:\w+ Помощни\w*|\w+ Хэнди|Мистер \w+)
Tibbets Boy	\w+ Тиббетс\w*'''.split('\n'): forms(*l.split('\t'))
