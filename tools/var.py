import re,collections,glob,os,sys
sys.stdout.reconfigure(encoding='utf8')
import fymsg
S='../source/text/'
P=[]
for f in glob.glob(S+'english/game/*.msg')+glob.glob(S+'english/cuts/*'):
    g=f.replace('english','russian')
    if not os.path.exists(g): continue
    if f.endswith('.msg'):
        r={i:t for i,_,t,_,_ in fymsg.read(g)[1]}
        P+=[(t,r.get(i,'')) for i,_,t,_,_ in fymsg.read(f)[1]]
    else: P.append((fymsg.decode(open(f,'rb').read()),fymsg.decode(open(g,'rb').read())))
Q='''Circle Junction|Fort Abandon|Hoover Dam|Motherlode|Boulder Dome|Twin Mothers|Reservation|Blackfoot|Hangdogs?|Scaven|Reavers|Crimson Caravan|Three-Some|Iron Rivers|Measles|Bear|Sonny Black|Sonny Red|Rake|Xian|Bajar|Ashley|Alkaya|Shady Sands|Boneyard|Burham Springs|Scrapheap|Baseline|Daughters of Hecate|Rusty Hooks|Willem Clark|Presper|Tibbets|Fort Damnation|Fort Desolation|Promised Earth|Hounds|Ciphers|Battalion|Mr. Handy|Super Mutant|super mutant|deathclaw|Deathclaw|caps|chems|Stimpak|Pip-Boy|ghoul|Moletown|Bloomfield|Jericho|Dogtown|Black Canyon|CODE|ARGOS|ODYSSEUS|Endless Walkers?|Rainmakers|Dark Mother|Dusty|Le Cheete|Tibbets Boy|Hangman|Governor|Warden|Cut-Nose|Cut Nose|Children of the Cathedral|Vault City|New Reno|Klamath|Redding|Salt Lake|New Plague|Limit-115|Limit 115|Tandi|The Wall|Nursery|Ouroboros|slaver|Scavenger|Prospector|prospector|Sky|Long Walk|Hanged Man|Dharma|Provider|Reductor|Crier|Holy Hand'''.split('|')
if __name__=="__main__":
  for q in Q:
      c=collections.Counter(); n=0
      R=re.compile(r'\b'+re.escape(q) if not q.endswith('?') else r'\b'+q)
      for e,u in P:
          if R.search(e) and len(e)<400:
              n+=1
              ws=re.findall(r'[А-ЯЁа-яёA-Za-z.-]{3,}',u)
              c.update({w[:7] for w in ws if (w[0].isupper() or q[0].islower())})
      print(q,n,' '.join(f'{a}{b}' for a,b in c.most_common(9)))
