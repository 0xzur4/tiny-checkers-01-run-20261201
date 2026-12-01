import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
A=(0,0,2,4,7,11,16,0)
M=tuple(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0) for r in range(8) for f in range(8))
K=tuple(3*(min(f,7-f)+min(r,7-r))-6 for r in range(8) for f in range(8))
T={}
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: {e.code}")
def B(o):
 b=bytearray(64)
 for k,c in enumerate(o.split()[0]):
  if c!=".":
   r=k//4;f=(k%4)*2+r%2;b[r*8+f]={"b":1,"B":2,"w":3,"W":4}[c]
 return b
def D(b,i,p,s,path,caps,out):
 r,f=divmod(i,8);n=0
 for dr,df in ((s,1),(s,-1)) if p%2 else ((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+2*dr,f+2*df
  if 0<=r2<8 and 0<=f2<8:
   m1=(r+dr)*8+f+df;m2=r2*8+f2;q=b[m1]
   if q and (q<3)!=(p<3) and not b[m2]:
    n=1;b[m1]=0;b[i]=0;b[m2]=p
    if p%2 and ((p==1 and r2==7) or (p==3 and r2==0)):out.append((path+(m2,),caps+((m1,q),)))
    else:D(b,m2,p,s,path+(m2,),caps+((m1,q),),out)
    b[m1]=q;b[i]=p;b[m2]=0
 if not n and len(path)>1:out.append((path,caps))
def G(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if not p or (p<3)!=(s==1):continue
  D(b,i,p,s,(i,),(),c)
  if c:continue
  r,f=divmod(i,8)
  for dr,df in ((s,1),(s,-1)) if p%2 else ((1,1),(1,-1),(-1,1),(-1,-1)):
   r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8 and not b[r2*8+f2]:q.append(((i,r2*8+f2),()))
 return c or q
def Y(b,m):
 p=b[m[0][0]];t=m[0][-1];r=t//8
 n=p+1 if p%2 and ((p==1 and r==7) or (p==3 and r==0)) else p
 for j,_ in m[1]:b[j]=0
 b[m[0][0]]=0;b[t]=n;return p
def Z(b,m,p):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for j,q in m[1]:b[j]=q
def E(b):
 s=m=n=0
 for i,p in enumerate(b):
  if p==1:s+=100+M[i];m+=100;n+=1
  elif p==2:s+=130+K[i];m+=130;n+=1
  elif p==3:s-=100+M[63-i];m-=100;n+=1
  elif p==4:s-=130+K[i];m-=130;n+=1
 return s+int(m*(24-n)/96)
def Q(b,s,a,be):
 v=E(b)*s
 if v>=be:return be
 if v>a:a=v
 for m in G(b,s):
  if not m[1]:break
  p=Y(b,m);v=-Q(b,-s,-be,-a);Z(b,m,p)
  if v>a:a=v
  if a>=be:return be
 return a
def S(b,s,d,a,be):
 if d==0:return Q(b,s,a,be)
 ms=G(b,s)
 if not ms:return -10000-d
 k=(bytes(b),s,d);e=T.get(k)
 if e:
  fl,v,bm=e
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
  ms.sort(key=lambda m:m!=bm)
 ms.sort(key=lambda m:-len(m[1]))
 o=a;w=be;bv=-10**9;bm=None
 for m in ms:
  p=Y(b,m);v=-S(b,-s,d-1,-be,-a);Z(b,m,p)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=be:break
 T[k]=(0 if o<bv<w else 1 if bv>=w else 2,bv,bm)
 return bv
def C(b,s):
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 n=sum(1 for p in b if p);d=7 if n>=13 else 8 if n>=7 else 10
 ms.sort(key=lambda m:-len(m[1]));a=-10**9;bm=ms[0]
 for m in ms:
  p=Y(b,m);v=-S(b,-s,d-1,-10**9,-a);Z(b,m,p)
  if v>a:a=v;bm=m
 return bm
def R(m):
 return "".join(F[i%8]+str(i//8+1) for i in m[0])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=B(g["position"]);s=1 if g["position"].split()[1]=="b" else -1
  g=P("/move",{"game":g["game"],"move":R(C(b,s))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
