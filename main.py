import json,os,urllib.request as u,urllib.error as e
U=os.environ['MAKEFUN_ENV_URL']
O=u.build_opener(u.ProxyHandler({}))
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with O.open(r) as s:return json.load(s)
 except e.HTTPError as x:return{'_e':x.code}
def B(t):
 b=bytearray(64)
 for i,c in enumerate(t.split()[0]):b[(i//4)*8+(i%4)*2+(i//4)%2]='.bBwW'.index(c)
 return b
def F(a):return''.join(chr(97+x%8)+str(x//8+1)for x in a)
def C(b,s,i,p,a,t,o):
 r,f=divmod(i,8);d=False
 for dr,df in((1,-1),(1,1),(-1,1),(-1,-1)):
  if p%2 and dr!=s:continue
  x,y=r+dr,f+df
  if not(0<=x<8 and 0<=y<8):continue
  m=x*8+y;v=b[m]
  if not v or(v<3)==(s>0)or m in t:continue
  x2,y2=r+2*dr,f+2*df
  if not(0<=x2<8 and 0<=y2<8):continue
  l=x2*8+y2
  if b[l]:continue
  d=True
  if p%2 and((s>0 and x2==7)or(s<0 and x2==0)):o.append((a+(l,),t+(m,)))
  else:
   n=b[:];n[m]=0;n[i]=0;n[l]=p;C(n,s,l,p,a+(l,),t+(m,),o)
 if t and not d:o.append((a,t))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):C(b,s,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   r,f=divmod(i,8)
   for dr,df in((1,-1),(1,1),(-1,1),(-1,-1)):
    if p%2 and dr!=s:continue
    x,y=r+dr,f+df
    if 0<=x<8 and 0<=y<8 and not b[x*8+y]:o.append(((i,x*8+y),()))
 return o
def A(b,m):
 a,t=m;n=b[:];p=n[a[0]];n[a[0]]=0
 for x in t:n[x]=0
 z=a[-1]
 if p%2 and((p==1 and z//8==7)or(p==3 and z//8==0)):p+=1
 n[z]=p;return n
V=(0,0,2,4,7,11,16,0)
M=[0]*64;N=[0]*64
for i in range(64):
 r,f=i//8,i%8
 if(r+f)%2:continue
 v=V[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 M[i]=v;N[i]=3*((f if f<4 else 7-f)+(r if r<4 else 7-r))-6
def E(b,s):
 m=0;p=0;n=0
 for i,x in enumerate(b):
  if x:
   n+=1
   if x==1:m+=100;p+=M[i]
   elif x==2:m+=130;p+=N[i]
   elif x==3:m-=100;p-=M[63-i]
   elif x==4:m-=130;p-=N[63-i]
 return(m+p+int(m*(24-n)/96))*s
def S(b,s,d,a,c,t):
 if not d:return Q(b,s,a,c)
 k=(bytes(b),s,d);h=t.get(k);z=None
 if h:
  v,f,z=h
  if not f:return v
  if f==1 and v>=c:return v
  if f<0 and v<=a:return v
 m=G(b,s)
 if not m:return-100000-d
 m.sort(key=lambda x:(x!=z,-len(x[1])))
 w=-10**9;o=a;y=None
 for x in m:
  v=-S(A(b,x),-s,d-1,-c,-a,t)
  if v>w:w,y=v,x
  if w>a:a=w
  if a>=c:break
 t[k]=(w,0 if o<w<c else 1 if w>=c else-1,y)
 return w
def Q(b,s,a,c):
 v=E(b,s)
 if v>=c:return c
 if v>a:a=v
 m=[x for x in G(b,s) if x[1]]
 m.sort(key=lambda x:-len(x[1]))
 for x in m:
  v=-Q(A(b,x),-s,-c,-a)
  if v>a:a=v
  if a>=c:break
 return a
def R(b,s):
 n=sum(p>0 for p in b);d=7 if n>12 else 8 if n>6 else 10
 m=G(b,s)
 if not m:return None
 if len(m)==1:return F(m[0][0])
 t={};w=-10**9;y=m[0];a=-10**9
 m.sort(key=lambda x:-len(x[1]))
 for x in m:
  v=-S(A(b,x),-s,d-1,-10**9,-a,t)
  if v>w:w,y=v,x
  if v>a:a=v
 return F(y[0])
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  L=g.get('legal_moves')or[]
  if not L:
   P('/resign',{'game':g['game']});break
  s=1 if g['colour']=='black' else-1
  m=R(B(g['position']),s)
  if m is None or m not in L:m=L[0]
  h=P('/move',{'game':g['game'],'move':m})
  if '_e' in h:
   h=P('/move',{'game':g['game'],'move':L[0]})
   if '_e' in h:
    P('/resign',{'game':g['game']});break
  g=h
