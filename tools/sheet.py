import struct,os,sys,zlib
from dat2 import Dat2
from PIL import Image,ImageDraw
d=Dat2('F:/FalloutYesterday-0.7.0/patch005.dat'); m=Dat2('F:/FalloutYesterday-0.7.0/master.dat')
pal=m.read('color.pal')[:768]; pal=bytes(min(255,x*4) for x in pal)
ks=[k for k in d.list('art/intrface/') if k.endswith('.frm')]
ims=[]
for k in ks:
    b=d.read(k); w,h=struct.unpack('>HH',b[62:66]); 
    if w*h==0 or w*h+74>len(b): continue
    im=Image.frombytes('P',(w,h),b[74:74+w*h]); im.putpalette(pal); ims.append((os.path.basename(k),w,h,im.convert('RGB')))
print(len(ks),len(ims)); 
small=[x for x in ims if x[1]<=200 and x[2]<=120 and x[1]>=24]; big=[x for x in ims if x not in small and x[1]>200 or x[2]>120]
print('small',len(small),'big',len(big)); print([ (n,w,h) for n,w,h,_ in big])
def sheet(L,cw,ch,cols,out):
    S=Image.new('RGB',(cols*cw,((len(L)+cols-1)//cols)*(ch+11)),(40,0,60)); D=ImageDraw.Draw(S)
    for i,(n,w,h,im) in enumerate(L):
        x,y=i%cols*cw,i//cols*(ch+11); im=im.copy(); im.thumbnail((cw-2,ch)); S.paste(im,(x,y+10)); D.text((x,y-1),n[:-4],fill=(255,255,0))
    S.save(out); print(out,S.size)
sheet(small,130,60,12,'../work/art/small.png')
for i in range(0,len(big),30): sheet(big[i:i+30],310,230,6,f'../work/art/big{i//30}.png')
