import json,os,urllib.request as U
X=2**64-1;A=254*(X//255);H=127*(X//255)
def sh(b,d):return(b&A)<<7&X if d==0 else(b&H)<<9&X if d==1 else(b&A)>>9 if d==2 else(b&H)>>7
L=lambda b:b.bit_length()-1
SF=[L(t)if(t:=sh(1<<(s>>2),s&3))else-1 for s in range(256)]
CR=0xA800000000000000,0x55;SQ=[s for s in range(64)if(s>>3)+(s&7)&1==0]
MT=[8,3,3,5,2,4,4,2,4,8,8,4,4,10,10,4,6,12,12,6,8,16,16,8,14,20,20,14,0,0,0,0]
V=[0]*256
for i,s in enumerate(SQ):V[s]=100+MT[i];V[64+s]=100+MT[31-i];V[128+s]=V[192+s]=185+2*(min(s&7,7-(s&7))+min(s>>3,7-(s>>3)))
MA=10**5;TT={};HS=[0]*8192;ND=AB=LM=0
def dfs(s,fr,ds,kgf,sd,en,oc,cp,out):
 ex=0
 for d in ds:
  md=SF[s*4+d]
  if md<0 or not en>>md&1:continue
  ld=SF[md*4+d]
  if ld<0 or oc>>ld&1:continue
  ex=1;nc=cp|1<<md
  if not kgf and CR[sd]>>ld&1:out.append((fr|ld<<6,nc))
  else:dfs(ld,fr,ds,kgf,sd,en&~(1<<md),oc&~(1<<s)&~(1<<md)|1<<ld,nc,out)
 if not ex and cp:out.append((fr|s<<6,cp))
def gen(B,W,K,sd):
 us,en=(B,W)if sd==0 else(W,B);em=~(B|W)&43605*(X//65535);mn=us&~K;kg=us&K;out=[];ap=out.append;PD=((mn,(0,1)if sd==0 else(2,3),0),(kg,(0,1,2,3),1))
 for pc,ds,kgf in PD:
  if pc:
   for d in ds:
    md=sh(pc,d)&en;lb=sh(md,d)&em if md else 0
    while lb:
     b=lb&-lb;ld=L(b);lb^=b;md=SF[ld*4+3-d];fr=SF[md*4+3-d]
     if not kgf and CR[sd]>>ld&1:ap((fr|ld<<6,1<<md))
     else:dfs(ld,fr,ds,kgf,sd,en&~(1<<md),(B|W)&~(1<<fr)&~(1<<md)|1<<ld,1<<md,out)
 if out:return out
 for pc,ds,kgf in PD:
  if pc:
   for d in ds:
    t=sh(pc,d)&em
    while t:
     b=t&-t;to=L(b);t^=b;ap((SF[to*4+3-d]|to<<6,0))
 return out
def ev(sd,sc,mb,pc):
 v=sc+sc*(24-pc)//64+3*mb*(1-2*sd)
 return v*(1-2*sd)
def app(B,W,K,sd,m,c,sc):
 fr,to=m&63,m>>6&63;kg=K>>fr&1;sg=1-2*sd;bs=sd*64+fr+128*kg
 cw=not kg and CR[sd]>>to&1;sc+=sg*(V[bs-fr+to+128*cw]-V[bs])
 cc=c
 while cc:
  b=cc&-cc;s=L(b);cc^=b;sc+=sg*V[64-64*sd+s+128*(K>>s&1)]
 B,W=(B&~(1<<fr)|1<<to,W&~c)if sd==0 else(B&~c,W&~(1<<fr)|1<<to)
 K=K&~c&~(1<<fr)|((1<<to)*(kg or cw))
 return B,W,K,sc
def sr(B,W,K,sd,q,d,a,z,p,g,sc):
 global ND,AB
 ND+=1
 if AB or ND>=LM:AB=1;return 0
 if q>=40:return 0
 key=B,W,K,sd,q;e=TT.get(key);tm=e[3]if e else-1
 if e and e[0]>=d and(e[2]==1 or(e[1]>=z if e[2]==2 else e[1]<=a)):return e[1]
 ms=gen(B,W,K,sd)
 if not ms:return -MA+p
 if d<=0 and not ms[0][1]:return ev(sd,sc,len(ms),(B|W).bit_count())
 ms.sort(key=lambda mc:(mc[0]!=tm,-mc[1].bit_count(),-HS[sd*4096+mc[0]]))
 a0=a;bs=-MA-1;bm=ms[0][0]
 for i,(m,c)in enumerate(ms):
  B2,W2,K2,sc2=app(B,W,K,sd,m,c,sc);q2=(q+1)*(not c)
  if i==0:s=-sr(B2,W2,K2,1-sd,q2,d-1,-z,-a,p+1,g,sc2)
  else:
   s=-sr(B2,W2,K2,1-sd,q2,d-1,-a-1,-a,p+1,g,sc2)
   if not AB and a<s<z:s=-sr(B2,W2,K2,1-sd,q2,d-1,-z,-a,p+1,g,sc2)
  if AB:return 0
  if s>bs:
   bs=s;bm=m
   if s>a:a=s
  if a>=z:
   if not c:HS[sd*4096+m]+=d*d+1
   break
 if not AB and len(TT)<2e5:TT[key]=d,bs,(bs>=z)*2+(bs<=a0)*3 or 1,bm
 return bs
def choose(pos,legal,gp):
 f=pos.split();B=W=K=0;sc=0
 for i,ch in enumerate(f[0]):
  s=SQ[i];u=ch.isupper()
  if ch in'bB':B|=1<<s;sg=1;bs=0
  elif ch in'wW':W|=1<<s;sg=-1;bs=64
  else:continue
  K|=(1<<s)*u;sc+=sg*V[bs+128*u+s]
 sd=f[1]!='b';q=int(f[2]);root=[]
 for mv in legal:
  z=[(int(mv[i+1])-1)*8+ord(mv[i])-97 for i in range(0,len(mv),2)]
  c=sum(1<<((x+y)//2)for x,y in zip(z,z[1:])if abs(y-x)>9)
  root+=[[z[0]|z[-1]<<6,c,mv]]
 if len(root)==1:return root[0][2]
 global ND,AB,LM
 LM=3600+(24-(B|W).bit_count())*280
 if q>16:LM=max(400,LM*(40-q)//24)
 ND=0;bm=root[0][2]
 for dep in range(1,31):
  AB=0;a=-MA-1
  for r in root:
   B2,W2,K2,sc2=app(B,W,K,sd,r[0],r[1],sc)
   s=-sr(B2,W2,K2,1-sd,(q+1)*(not r[1]),dep-1,-MA-1,-a,1,gp,sc2)
   if AB:break
   if s>a:a=s;tb=r[2]
  if AB:break
  bm=tb
 return bm
def post(p,b):
 try:return json.load(U.urlopen(U.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode())))
 except:return None
while 1:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})or post("/move",{"game":g["game"],"move":g["legal_moves"][0]})or exit()
