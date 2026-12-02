import os,json,http.client as H
R=range;E=enumerate;I=10**9;KV=177;M=2**32-1
DT=[[(0,1),(0,1,2,3)],[(2,3),(0,1,2,3)]];sq=lambda f,r:r*4+f//2 if 0<=f<8 and 0<=r<8 else-1;Z=[((i%4)*2+(i//4)%2,i//4)for i in R(32)];N=[chr(97+f)+str(r+1)for f,r in Z];JU=[(sq(f+dx,r+dy),sq(f+2*dx,r+2*dy))for f,r in Z for dx,dy in((-1,1),(1,1),(-1,-1),(1,-1))];BT=[2**i for i in R(96)];PM=[12,10,11,12,6,6,10,8,3,11,11,8,7,16,13,9,10,20,17,11,16,23,24,17,34,38,37,35,0,0,0,0];PW=[PM[(7-i//4)*4+i%4]for i in R(32)];PK=[-2,0,0,-2,0,4,4,0,4,9,8,2,4,11,10,4,4,10,10,4,2,9,9,2,1,5,4,0,-2,0,0,-2]
def gen(X,s,q=0):
 b=X&M;w=X>>32&M;k=X>>64;ow=(b,w)[s];oc=b|w;cp=[];st=[];hl=0;dt=DT[s];ju,bt=JU,BT;sg=s*32
 def df(cu,X,pa,cv,kg):
  b=X&M;w=X>>32&M;k=X>>64;oc=b|w;op=(w,b)[s]
  for d in dt[kg]:
   md,ld=ju[cu*4+d]
   if ld>=0 and op&bt[md] and not oc&bt[ld]:
    cr=not kg and ld//4==(7,0)[s];NX=((X^bt[cu+sg]^bt[ld+sg])&~bt[md+(1-s)*32]&~bt[cu+64]&~bt[md+64])|(kg or cr)*bt[ld+64];nv=cv+(100,KV)[k>>md&1]
    if cr:cp.append((pa+(ld,),NX,nv,1))
    else:
     n0=len(cp);df(ld,NX,pa+(ld,),nv,kg)
     if len(cp)==n0:cp.append((pa+(ld,),NX,nv,0))
 for i in R(32):
  if ow&bt[i]:
   kg=(k>>i)&1
   for d in dt[kg]:
    md,ld=ju[i*4+d]
    if ld>=0 and (w,b)[s]&bt[md] and not oc&bt[ld]:df(i,X,(i,),0,kg);break
    if md>=0 and not oc&bt[md]:
     hl=1;cr=not kg and md//4==(7,0)[s]
     if not q or cr:st.append(((i,md),((X^bt[i+sg]^bt[md+sg])&~bt[i+64])|(kg or cr)*bt[md+64],0,cr))
 if cp:return cp,1,1
 return st,0,hl
TT={};ND=0;TN=0
class W(Exception):0
def od(mv,tm):mv.sort(key=lambda m:-(m[0]==tm)*I-10**5*(m[2]>0))
def sr(X,s,d,a,be,pl,nc):
 global ND;ND+=1
 if ND>BG:raise W
 if nc>=40:return 0
 if d<=0:
  mv,ic,hl=gen(X,s,1);nn=nc+1
  if ic:bs=-I;nn=0
  else:
   if not hl:return-10**5+pl
   b=X&M;w=X>>32&M;k=X>>64;bs=mt=0;oc=b|w;pc=oc.bit_count()
   for x,v,g,t,f in((b&~k,100,1,PM,1),(b&k,KV,1,PK,1+(pc<9)*3),(w&~k,-100,-1,PW,1),(w&k,-KV,-1,PK,1+(pc<9)*3)):
    for i in R(32):
     if x>>i&1:bs+=v+g*t[i]*f;mt+=v
   bs-=mt*(24-pc)//75;bs=bs*(1-2*s)+6;a=max(a,bs)
   if bs>=be:return bs
  for m in mv:
   v=-sr(m[1],1-s,0,-be,-a,pl+1,nn);bs=max(bs,v);a=max(a,v)
   if a>=be:break
  return bs
 ky=X*128+s*64+nc;e=TT.get(ky);tm=0
 if e:
  ed,ef,vv,tm=e
  if ed>=d:
   if ef==0:return vv
   a,be=(max(a,vv),be)if ef==1 else(a,min(be,vv))
   if a>=be:return vv
 mv,ic,_=gen(X,s)
 if not mv:return-10**5+pl
 nn=(nc+1)*(1-ic)
 od(mv,tm);bs=-I;a0=a
 for ix,(p,nx,cv,cr)in E(mv):
  if ix==0:v=-sr(nx,1-s,d-1,-be,-a,pl+1,nn)
  else:
   r=(ix>1)*(d>2)*(1-ic)*(1-cr);v=-sr(nx,1-s,d-1-r,-a-1,-a,pl+1,nn)
   if a<v<be:v=-sr(nx,1-s,d-1,-be,-a,pl+1,nn)
  if v>bs:bs=v;bm=p
  if v>a:a=v
  if a>=be:break
 TT[ky]=(d,(bs<=a0)*2+(bs>=be),bs,bm);return bs
hp=os.getenv("MAKEFUN_ENV_URL").split("//")[1].split(":");CN=None
def po(pa,bd):
 global CN
 for _ in R(6):
  try:
   if not CN:CN=H.HTTPConnection(hp[0],int(hp[1]))
   CN.request("POST",pa,json.dumps(bd));r=CN.getresponse();dt=r.read();s=r.status
   return(s,None)if s>=400 else(200,json.loads(dt))
  except:CN=None
 return 0,None
def main():
 global ND,BG,TN
 while 1:
  _,g=po("/game",{})
  if not g or g["status"]=="done":break
  while g["status"]=="your_move":
   lg=g["legal_moves"];gn=g["game"];pl=g["plies"]
   if pl<5:TT.clear()
   try:
    t=g["position"].split();X=0
    for i,ch in E(t[0]):X|=(ch in'bB')<<i|(ch in'wW')<<i+32|ch.isupper()<<i+64
    s=t[1]=='w';nc=int(t[2]);mv,ic,_=gen(X,s)
    if len(mv)<2:cd=["".join(N[i]for i in mv[0][0])]
    else:
     pc=(X&M|X>>32&M).bit_count();BG=min((30000-pc*750+(pc<9)*16000)//(1+(pl>40)+(gn>6)+(gn>12)),(5500000-TN)*2//((24-gn)*55+20));ND=0;rk=mv;d=1;pv=0
     while 1:
      try:
       sc=[];a,be=(pv-40,pv+40)if pv else(-I,I);a0=a
       for m in rk:
        v=-sr(m[1],1-s,d-1,-be,-a,1,(nc+1)*(1-ic));sc.append((-v,m));a=max(a,v)
       sc.sort();rk=[t[1]for t in sc];pv=-sc[0][0]
       if pv<=a0 or pv>=be:pv=0;continue
       d+=1
      except W:break
     TN+=ND;cd=["".join(N[i]for i in m[0])for m in rk]
   except:cd=lg
   for c in cd:
    _,g2=po("/move",{"game":gn,"move":c})
    if g2:g=g2;break
main()