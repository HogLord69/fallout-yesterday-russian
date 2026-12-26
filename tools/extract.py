"""Unpack the English text and the shipped Russian UI text into source/."""
import os
from dat2 import Dat2
G='F:/FalloutYesterday-0.7.0/'; P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for dat,pre in (('patch002.dat','text/english/'),('patch050.dat','text/russian/')):
    d=Dat2(G+dat)
    for k in d.list(pre):
        o=os.path.join(P,'source',*k.split('/')); os.makedirs(os.path.dirname(o),exist_ok=True)
        open(o,'wb').write(d.read(k))
