import os,json as J,http.client as H,urllib.parse as U
F=0xFFFFFFFF;M=100000;B=20000;TT={};KL={};N=0;Q=((2,3),(0,1),(0,1,2,3))
I=lambda r,f:4*r+(f-(r&1))//2
class A(Exception):pass
ST=[];JP=[];JM=[]
for s in range(32):
 r,c=s>>2,s&3;f=2*c+(r&1);t=[];j=[];k=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;u=I(a,b) if 0<=a<8 and 0<=b<8 else -1;t.append(u)
  a,b=r+2*dr,f+2*df;v=I(a,b) if 0<=a<8 and 0<=b<8 else -1;j.append(v);k.append(u if v>=0 else -1)
 ST.append(t);JP.append(j);JM.append(k)
def C(m,k,em,ek,b,o,p,cp,s,ik):
 v=False
 for d in Q[2 if ik else b]:
  q=JM[s][d]
  if q>=0 and(em|ek)>>q&1:
   l=JP[s][d]
   if l>=0 and not(m|k|em|ek)>>l&1:
    nm=m&~(1<<s);nk=k&~(1<<s);ne=em&~(1<<q);nf=ek&~(1<<q)
    if not ik and(l>>2)==(7 if b else 0):o.append((p+(l,),cp|(1<<q),1))
    else:
     if ik:nk|=1<<l
     else:nm|=1<<l
     C(nm,nk,ne,nf,b,o,p+(l,),cp|(1<<q),l,ik)
    v=True
 if not v and len(p)>1:o.append((p,cp,0))
def GC(m,k,em,ek,b):
 o=[];w=m|k
 while w:
  t=w&-w;w^=t;s=t.bit_length()-1;C(m,k,em,ek,b,o,(s,),0,s,(k>>s)&1)
 return o
def GQ(m,k,em,ek,b):
 o=[];e=~(m|k|em|ek)&F;z=7 if b else 0
 for w,ds,pm in((m,Q[b],1),(k,Q[2],0)):
  while w:
   t=w&-w;w^=t;s=t.bit_length()-1
   for d in ds:
    l=ST[s][d]
    if l>=0 and e>>l&1:o.append(((s,l),0,pm and(l>>2)==z))
 return o
def G(m,k,em,ek,b):
 c=GC(m,k,em,ek,b)
 return c if c else GQ(m,k,em,ek,b)
def AP(m,k,em,ek,v):
 p,cp,pr=v;s=p[0];e=p[-1];nm=m&~(1<<s);nk=k&~(1<<s)
 if(k>>s)&1 or pr:nk|=1<<e
 else:nm|=1<<e
 return nm,nk,em&~cp,ek&~cp
def EV(m,k,em,ek,b):
 o=m|k;w=em|ek;s=100*(m.bit_count()-em.bit_count())+200*(k.bit_count()-ek.bit_count());u=o if b else w;x=o|w
 while x:
  t=x&-x;x^=t;q=t.bit_length()-1;n=1 if t&o else -1
  if t&(m|em):s+=n*(4*((q>>2) if t&u else 7-(q>>2))+((q&3)%3!=0))
  else:s+=n*2*(1<(q>>2)<6)
 return s
def SR(m,k,em,ek,b,d,a,be,pl,nc):
 global N
 N+=1
 if N>B:raise A
 if nc>=40:return 0
 y=(m,k,em,ek,b);e=TT.get(y);tm=None
 if e:
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>=be:return e[2]
   if e[1]==2 and e[2]<=a:return e[2]
  tm=e[3]
 mv=GC(m,k,em,ek,b) if d<=0 else G(m,k,em,ek,b)
 if not mv:
  if d<=0 and GQ(m,k,em,ek,b):return EV(m,k,em,ek,b)
  return -M+pl
 a0=a;kl=KL.get(pl,())
 mv.sort(key=lambda z:(z==tm,z[1]!=0,z in kl),reverse=True)
 bs=-M;bv=None
 for v in mv:
  a1,a2,a3,a4=AP(m,k,em,ek,v)
  q=-SR(a3,a4,a1,a2,not b,d-1,-be,-a,pl+1,0 if v[1] else nc+1)
  if q>=be:
   if not v[1]:KL[pl]=[v]+KL.get(pl,[])[:1]
   TT[y]=(d,1,q,v);return q
  if q>bs:bs=q;bv=v
  if q>a:a=q
 TT[y]=(d,0 if bs>a0 else 2,bs,bv);return bs
def RT(bm,bk,wm,wk,b,nc):
 global N
 if b:m,k,em,ek=bm,bk,wm,wk
 else:m,k,em,ek=wm,wk,bm,bk
 mv=G(m,k,em,ek,b)
 if len(mv)<=1:return mv[0] if mv else None
 sc={};best=mv[0];N=0
 for d in range(1,40):
  try:
   mv.sort(key=lambda z:sc.get(z,0),reverse=True)
   a=-M;bb=None;ns={}
   for v in mv:
    a1,a2,a3,a4=AP(m,k,em,ek,v)
    q=-SR(a3,a4,a1,a2,not b,d-1,-M,-a,1,0 if v[1] else nc+1)
    ns[v]=q
    if q>a:a=q;bb=v
   best=bb;sc=ns
  except A:break
 return best
def CH(g):
 p=g['position'].split(' ');s=p[0];B=[0,0,0,0]
 for i,ch in enumerate(s):
  if ch in 'bBwW':B['bBwW'.index(ch)]|=1<<i
 bm,bk,wm,wk=B;b=g.get('colour')=='black';nc=int(p[2]) if len(p)>2 else 0
 mv=RT(bm,bk,wm,wk,b,nc)
 if mv is None:return None
 r=''.join(chr(97+2*(x&3)+((x>>2)&1))+str((x>>2)+1) for x in mv[0]);lm=g.get('legal_moves')
 if lm and r not in lm:return lm[0]
 return r
def main():
 u=os.environ.get('MAKEFUN_ENV_URL')
 if not u:return 1
 o=U.urlparse(u);c=H.HTTPConnection(o.hostname,o.port or 80,timeout=30)
 def PS(p,bo):
  c.request('POST',p,J.dumps(bo),{'Content-Type':'application/json'})
  r=c.getresponse()
  return J.loads(r.read())
 while 1:
  g=PS('/game',{})
  if g.get('status')=='done':return 0
  while g.get('status')=='your_move':
   try:r=CH(g)
   except Exception:r=None
   lm=g.get('legal_moves') or []
   r=r or(lm[0] if lm else None)
   if r is None:return 1
   g=PS('/move',{'game':g['game'],'move':r})
if __name__=='__main__':raise SystemExit(main())
