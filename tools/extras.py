"""Russian credits.txt, quotes line ends, and the WORK IN PROGRESS slide -> files/"""
import struct,numpy as np,random,sys
from PIL import Image,ImageDraw,ImageFont
import strays; from dat2 import Dat2
P=strays.P
D=dict(l.split('=',1) for l in '''@A free Van Buren game!=@Бесплатная игра по мотивам Van Buren!
#PROGRAMMING=#ПРОГРАММИРОВАНИЕ
@Lead Programmer=@Ведущий программист
@Additional Programming / Tools By=@Дополнительное программирование и инструменты
#ART=#ГРАФИКА
@Lead Artist=@Ведущий художник
@Additional Art By=@Дополнительная графика
@Original Game Artwork By=@Графика оригинальной игры
#DESIGN=#ДИЗАЙН
@Original Game Design By=@Дизайн оригинальной игры
@Designers=@Дизайнеры
@Technical Designer=@Технический дизайнер
@Additional Design By=@Дополнительный дизайн
#PRODUCTION=#ПРОИЗВОДСТВО
@Producers=@Продюсеры
@Community Manager=@Работа с сообществом
#QUALITY ASSURANCE=#КОНТРОЛЬ КАЧЕСТВА
@Testers=@Тестировщики
and other members of our community=и другие участники нашего сообщества
#AUDIO=#ЗВУК
@Sound Design=@Звуковой дизайн
@Music by=@Музыка
@FEATURING THE VOICES OF=@РОЛИ ОЗВУЧИВАЛИ
@Frank=@Фрэнк
@Alexandra=@Александра
#VIDEO=#ВИДЕО
@Video Editor=@Монтаж видео
@Classical Music in the Opening Film=@Классическая музыка во вступительном фильме
Beethoven, Coriolan Overture=Бетховен, увертюра «Кориолан»
Sousa, The Fairest of the Fair=Суза, «Прекраснейшая из прекрасных»
United States Marine Band=Оркестр морской пехоты США
@Archive Photographs=@Архивные фотографии
US National Archives=Национальный архив США
Imperial War Museums=Имперские военные музеи
US Air Force=ВВС США
#LOCALIZATION=#ЛОКАЛИЗАЦИЯ
@Machine-Assisted Translations=@Переводы с помощью машины
Most translations were produced with machine=Большинство переводов сделаны машинными
translators and have not yet been reviewed=переводчиками и ещё не проверены
by native speakers. They are unofficial and=носителями языка. Они неофициальные и
not endorsed by any language community,=не одобрены каким-либо языковым сообществом,
government or standards body.=правительством или органом стандартизации.
Corrections are very welcome:=Будем очень рады исправлениям:
@Thanks to=@Благодарим
@The 2014 team, hope you're proud of the game=@Команду 2014 года: надеемся, вы гордитесь игрой
@Fallout modders, for sharing their passion and knowledge=@Мододелов Fallout за страсть и знания
@Special Thanks to:=@Особая благодарность:
@And all the others who wanted some privacy...=@И всем, кто пожелал остаться неизвестным...
@And everybody we unintentionally forgot to credit...=@И всем, кого мы нечаянно забыли упомянуть...
@PJ Hexer dedicates this game to his childhood friends=@PJ Hexer посвящает эту игру своим друзьям детства
@Write to us at fallout.yesterday (at) pm.me=@Пишите нам: fallout.yesterday (at) pm.me
@Thanks for your comments, suggestions and the fun!=@Спасибо за отзывы, предложения и веселье!
@Fallout Yesterday was brought to you by Team Fallout Yesterday,=@Fallout Yesterday создали для вас команда Fallout Yesterday,
@the ghost of Black Isle Studios, and fate.=@призрак Black Isle Studios и судьба.
@Nothing to see here...=@Здесь не на что смотреть...
@Good things come to those who wait=@Кто ждёт, тот дождётся
@Did you find the bicycle?=@А велосипед вы нашли?
@You'll need one. It's a humongous game. HUUUUUUUUMONGOUS!=@Он вам пригодится. Игра громадная. ГРОМАААААААДНАЯ!
@Hah! Dreams do come true! Enjoy...=@Ха! Мечты сбываются! Наслаждайтесь...'''.split('\n'))
u=set(); o=[]
for l in open(P+'source/text/english/credits.txt',encoding='utf8').read().split('\n'):
    if l in D: u.add(l)
    o.append(D.get(l,l))
print('unused',set(D)-u); open(P+'files/text/russian/credits.txt','w',encoding='utf8',newline='\r\n').write('\n'.join(o))
q=P+'files/text/russian/quotes.txt'; t=open(q,encoding='utf8').read(); open(q,'w',encoding='utf8',newline='\r\n').write(t)
d=Dat2('F:/FalloutYesterday-0.7.0/patch005.dat'); b=d.read('art/intrface/eg_wip.frm'); w,h=struct.unpack('>HH',b[62:66])
print('pal' ,[k for k in d.entries if 'eg_wip' in k],w,h,len(b))
pal=np.array([min(255,x*4) for x in Dat2('F:/FalloutYesterday-0.7.0/master.dat').read('color.pal')[:768]]).reshape(256,3)
a=np.frombuffer(b[74:74+w*h],np.uint8).reshape(h,w).copy(); rgb=pal[a]
yel=(rgb[...,0]>rgb[...,2]+90)&(rgb[...,1]>100); ys,xs=np.where(yel); print('text box',xs.min(),xs.max(),ys.min(),ys.max(),np.unique(a[yel],return_counts=True)[0][:20])
Y=np.bincount(a[yel]).argmax(); K=int(np.argmin(pal.sum(1)[1:])+1)
# clean plate: rebuild the lettered band from rows of clean texture
from PIL import ImageFilter
m=np.array(Image.fromarray((yel*255).astype('uint8')).filter(ImageFilter.MaxFilter(13)))>0
clean=a.copy(); todo=m.copy(); OK=~m; OK[:6]=OK[-6:]=False; OK[:,:14]=OK[:,-14:]=False
for dy,dx in [(256,0),(-256,0),(0,256),(0,-256),(256,256),(-256,256),(256,-256),(-256,-256),(0,170),(120,0),(0,-170),(-120,0)]:
    yy,xx=np.where(todo); y2,x2=yy+dy,xx+dx; k=(y2>=0)&(y2<h)&(x2>=0)&(x2<w); yy,xx,y2,x2=yy[k],xx[k],y2[k],x2[k]; k=OK[y2,x2]
    clean[yy[k],xx[k]]=a[y2[k],x2[k]]; todo[yy[k],xx[k]]=False
print('unfilled',todo.sum())
M=Image.new('L',(w*2,h*2),0); g=ImageDraw.Draw(M)
F1=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',68); F2=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',32)
g.text((w,h-30),'В РАЗРАБОТКЕ',255,font=F1,anchor='mm'); g.text((w,h+32),'Извините за беспорядок.',255,font=F2,anchor='mm')
M=np.array(M.rotate(27,Image.BICUBIC).crop((w//2,h//2,w//2+w,h//2+h)))>120
s=np.roll(M,(3,3),(0,1)); clean[s]=K; clean[M]=Y
import os; os.makedirs(P+'files/art/intrface',exist_ok=True)
open(P+'files/art/intrface/eg_wip.frm','wb').write(b[:74]+clean.tobytes()+b[74+w*h:])
I=Image.fromarray(pal[clean].astype('uint8')); J=Image.fromarray(rgb.astype('uint8')); X=Image.new('RGB',(w*2,h)); X.paste(J,(0,0)); X.paste(I,(w,0)); X.save(P+'work/art/wip.png')
# second slide: twnwip.frm (caption at the bottom)
b=d.read('art/intrface/twnwip.frm'); w,h=struct.unpack('>HH',b[62:66]); a=np.frombuffer(b[74:74+w*h],np.uint8).reshape(h,w).copy(); rgb=pal[a]
yel=(rgb[...,0]>rgb[...,2]+90)&(rgb[...,1]>100); ys,xs=np.where(yel); print('twnwip',w,h,xs.min(),xs.max(),ys.min(),ys.max())
m=np.zeros((h,w),bool); m[ys.min()-4:ys.max()+5,xs.min()-5:min(w,xs.max()+6)]=1; clean=a.copy(); H=ys.max()+9-ys.min()
clean[m]=np.roll(a,H+6,0)[m]
size=60
while True:
    F=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',size); T='В разработке... Извините за беспорядок.'; L=F.getlength(T)
    if L<=w-24: break
    size-=1
M=Image.new('L',(w,h),0); ImageDraw.Draw(M).text((w//2,(ys.min()+ys.max())//2),T,255,font=F,anchor='mm'); M=np.array(M)>110
s=np.roll(M,(1,1),(0,1)); clean[s]=K; clean[M]=np.bincount(a[yel]).argmax()
open(P+'files/art/intrface/twnwip.frm','wb').write(b[:74]+clean.tobytes()+b[74+w*h:])
X=Image.new('RGB',(w*2,h)); X.paste(Image.fromarray(rgb.astype('uint8')),(0,0)); X.paste(Image.fromarray(pal[clean].astype('uint8')),(w,0)); X.save(P+'work/art/wip2.png')
