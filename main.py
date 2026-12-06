import json,os
from urllib.request import Request as R,urlopen as U
E=os.environ["MAKEFUN_ENV_URL"]
A='abcdefgh'
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
def P(p,b):return json.load(U(R(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
def I(r,c):return 4*r+(c-r%2)//2
def S(i):return A[(i%4)*2+i//4%2]+str(i//4+1)
def Q(m):return [I(int(x[1])-1,A.index(x[0])) for x in (m[i:i+2] for i in range(0,len(m),2))]
def J(b,pa,s,k):
    i=pa[-1];r=i//4;c=(i%4)*2+r%2;o=[]
    for dr,dc in D:
        if not k and dr!=(1 if s=='b' else -1):continue
        r2=r+dr;c2=c+dc;r3=r+2*dr;c3=c+2*dc
        if not(8>r3>=0<=c3<8):continue
        j=I(r2,c2);q=I(r3,c3)
        if b[j]!='.' and b[j].lower()!=s and b[q]=='.':
            nk=k or r3 in(0,7) and not k
            nb=b[:];nb[i]='.';nb[j]='.'
            nb[q]='B' if nk and s=='b' else 'W' if nk else s
            np=pa+[q]
            o+=([] if not k and r3 in(0,7) else J(nb,np,s,nk)) or [np]
    return o
def G(b,s):
    C=[];T=[]
    for i in range(32):
        p=b[i]
        if p=='.' or p.lower()!=s:continue
        k=p.isupper();r=i//4;c=(i%4)*2+r%2
        C+=J(b,[i],s,k)
        for dr,dc in D:
            if not k and dr!=(1 if s=='b' else -1):continue
            r2=r+dr;c2=c+dc
            if 8>r2>=0<=c2<8 and b[I(r2,c2)]=='.':T.append([i,I(r2,c2)])
    return C or T
def M(b,m):
    n=b[:];p=n[m[0]];n[m[0]]='.'
    for x,y in zip(m,m[1:]):
        if abs(x//4-y//4)==2:n[I((x//4+y//4)//2,((x%4)*2+x//4%2+(y%4)*2+y//4%2)//2)]='.'
    n[m[-1]]='B' if p=='b' and m[-1]//4==7 else 'W' if p=='w' and m[-1]//4==0 else p
    return n
def V(b,s):
    v=0
    for i,p in enumerate(b):
        r=i//4
        if p=='b':v+=100+r*5
        elif p=='B':v+=160+(3-min(r,7-r))*2
        elif p=='w':v-=100+(7-r)*5
        elif p=='W':v-=160+(3-min(r,7-r))*2
    return v if s=='b' else -v
L=12000
N=[0]
TT={}
class T(Exception):pass
def F(b,s,d,a,bb):
    N[0]+=1
    if N[0]>L:raise T
    ky=''.join(b)+s
    e=TT.get(ky)
    if e and e[0]>=d:
        if e[1]==0:return e[2]
        if e[1]==1 and e[2]<=a:return e[2]
        if e[1]==2 and e[2]>=bb:return e[2]
    ms=G(b,s)
    if not ms:return -5000-d
    if d<1 and len(ms[0])<3:return V(b,s)
    mv=None
    if e:mv=e[3]
    ms.sort(key=lambda m:(-len(m),m!=mv))
    al=a
    for m in ms:
        v=-F(M(b,m),'w' if s=='b' else 'b',d-1,-bb,-al)
        if v>al:al=v;mv=m
        if al>=bb:break
    if len(TT)<300000:TT[ky]=(d,0 if al<=a else 2 if al>=bb else 1,al,mv)
    return al
def B(b,s,ms):
    N[0]=0;o=ms[0]
    for d in range(1,20):
        try:
            a=-99999;bm=o
            for m in ms:
                v=-F(M(b,m),'w' if s=='b' else 'b',d-1,-99999,-a)
                if v>a:a=v;bm=m
            o=bm
        except T:break
    return o
while True:
    g=P("/game",{})
    if g["status"]=="done":break
    while g["status"]=="your_move":
        p=g["position"].split()
        m=B(list(p[0]),p[1],[Q(x) for x in g["legal_moves"]])
        g=P("/move",{"game":g["game"],"move":"".join(S(i) for i in m)})
