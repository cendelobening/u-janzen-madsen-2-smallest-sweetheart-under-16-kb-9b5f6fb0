import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
F=re.compile(r'[^\W_]+').findall
def N(s):return[q for q in F(s)if q!='I'and q[0].isupper()]
f=os.listdir('/input')[0]
n,m,h,g=json.load(open('/input/'+f,encoding='utf-8')).values()
w={q.lower()for q in F(g)if len(q)>2}
u=[];l=''
for x in h:
 if x[0]=='u':u.append(x[6:])
 else:l=x[11:]
r=[]
for x in u:
 if any(len(q)>2and q.lower()in w for q in F(x)):r+=N(x)
r=list(dict.fromkeys(r))
p='Oh %s, %s! '%(n,M[m])+('I remember %s.'%' '.join(r)if r else'Tell me more.')
if l and F(p.lower())==F(l.lower()):p+=' Again'
d=list(dict.fromkeys(N(g)))
e=[];t=''
for z in d:
 if len(t)+len(z)>99and t:e.append(t);t=''
 t+=(t and' ')+z
if t:e.append(t)
os.makedirs('/output',exist_ok=True)
o='/output/'+f[:-3]+'.out'
open(o,'w').write(json.dumps({'reply':p,'remember':e})+'\n')
os.chmod(o,0o644)
