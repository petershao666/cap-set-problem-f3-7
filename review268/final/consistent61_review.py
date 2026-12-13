"""G363. G355's ordered verification with G352 count squares and integer pair tests."""
import hashlib,json,tempfile,subprocess,sys
from fractions import Fraction as Q
from pathlib import Path
from math import comb,prod,ceil,floor
assert __debug__
unit=10**20
source='consistent61_review.cpp'
def file(name,h=None):
    data=Path(name).read_bytes()
    v=hashlib.sha256(data).hexdigest();print(name,v,flush=True)
    assert h is None or h==v
    return data
file(source)
prices=json.loads(file('floor61/agree/first_prices.json','08f2c825898921d521c9ecc508e0cc22e3c5c818670a37455e299d950bc5e7fa'))
prices+=json.loads(file('floor61/agree/second_prices.json','db49d64f1f667e64197892274fd24233395a370d5ef60809f02c3fd208b46e26'))
steps=[(-1,106,133,-20,-2518854228),(-1,106,133,-33,-3999793008)]
probes_at=[(2733767,1),(8029853,3)]
assert [(p['sign'],p['low'],p['hi']) for p in prices]==[q[:3] for q in steps]
keys=[(a,b,269-a-b) for a in range(61,90) for b in range(a,105) if b<=269-a-b<=104]
assert len(keys)==176 and sum(t[0]<=65 for t in keys)==9 and keys[0]==(61,104,104)
def central(k):
    hit=[j for j in range(3) if (k[(j+1)%3]-k[(j+2)%3])%3==0]
    assert len(hit)==1
    return hit[0]
def shells():
    for dim in (5,6,7):
        for rank in range(0 if dim<7 else 3,dim+1):
            for final in ([1,2] if rank else [0]):
                v=[1,0,0]
                for c in [1]*(rank-1)+([final] if rank else [])+[0]*(dim-rank):
                    v=[v[j]+2*v[(j-c)%3] for j in range(3)]
                n0,n1,n2=[x//2 for x in v]
                assert n0+n1+n2==(3**dim-1)//2
                if dim<7:
                    assert n1+n2+max(n1,n2)<=2*3**(dim-1)
                else:
                    print('ambient shell',rank,final,n0,n1,n2)
                    assert 971<=2*n0+n2<=1214 and -122<=n0-n2<=121
shells()
def metric(k,c):
    return (Q(1),Q(104-k,14),Q(k-75,15))[c]
def det(n):
    a,b,c=[j-75 for j in n]
    assert min(a+b,b+c,c+a)>0
    return a*b+b*c+c*a
assert min(map(det,keys))==29
# Compute sum_b ||P_b||^2 from cap incidence moments; P_j=s_j-269/3.
N=269
m0=3*1093
m1=N*1093
m2=m1+2*comb(N,2)*364
m3=m1+6*comb(N,2)*364+6*comb(N,3)*121
T0=m2-Q(2*N,3)*m1+Q(N*N,9)*m0
T1=m3-Q(2*N,3)*m2+Q(N*N,9)*m1
T=(T0,(104*T0-T1)/14,(T1-75*T0)/15)
assert T==(Q(515942,3),Q(20531156,63),Q(3824642,135))
Ti=[int(t*8100*210) for t in T]
assert all(t*8100*210==v for t,v in zip(T,Ti))
print('P norms',T)

assert (269-keys[0][central(keys[0])])%3==1
fields=['floor','ceil','r','p','occ','vac','s1','s2','s3','s4','center','pairs','space','at64','Llo','Lhi']
wants={'gram':False}
for r,key in enumerate(keys[:9]):
    for s in fields:wants[str(r)+s]=s in ('r','p','center')
    for j,h in enumerate(key):
        if j!=key.index(h):continue
        for s in 'ep':wants[str(r)+s+str(j)]=True
        for s in ('q1','q2',*'iomp'):wants[str(r)+'layer'+str(j)+s]=False

from itertools import product
def qcolor(row):return (269-row[central(row)])%3
def symmetric(rows,heights):
    yield rows
    if heights[1]==heights[2]:yield (rows[0],rows[2],rows[1])
def raw(row,cells):
    # Orthogonal lift with each root's centroid moved to height 0, and direct raw sums.
    q=qcolor(row)
    if not q:return 0
    a=[(j-central(row))%3 for j in range(3)]
    m=sum(u*x[j] for x in cells for j,u in enumerate((0,1,-1)))*2%3
    k=sum((x[1]-x[2])*v for x,v in zip(cells,a))*q%3
    vals=[];lin=[]
    for x,v in zip(cells,a):
        line=[(j-m-k*v)%3 for j in range(3)]
        vals.append(sum(y*y*u for y,u in zip(line,x))%3)
        lin.append(sum(y*u for y,u in zip(line,x))%3)
    assert len(set(lin))==1
    return 27*int(lin[0]!=0)+9*vals[0]+3*vals[1]+vals[2]
def second(row,cells):
    # Obtain T from all three other colors; obtain ell from intrinsic row colors or the divisible row.
    q=qcolor(row)
    if not q:return 0
    colors=[]
    for k in range(3):
        n=[sum(cells[i][(j-k*i)%3] for i in range(3)) for j in range(3)]
        colors.append(qcolor(n))
    T=next(x for x in colors if colors.count(x)==1)
    assert colors.count((T+q)%3)==2
    C=[(h-cell[central(cell)])%3 if h%3 else None for h,cell in zip(row,cells)]
    c=central(row)
    if q==1:
        s=(sum(C)-T)%3
        R=[(u+s*h)%3 for h,u in zip(row,C)]
    else:
        s=int((cells[c][1]-cells[c][2])%3!=0)
        R=[(u+s)%3 if u is not None else 0 for u in C]
        R[c]=(T-sum(R))%3
    assert s in (0,1) and sum(R)%3==T
    return s*27+9*R[0]+3*R[1]+R[2]
def fields(r):
    h=keys[r]
    if not qcolor(h):return
    yield 'common'
    for a,b,c in product(range(3),repeat=3):
        if (a or b or c)!=1:continue
        if a and h[1]==h[2] and b>c:continue
        for s in ('h1','h2','r10','r11','r12','r20','r21','r22','e0','e1','e2'):
            yield str(a)+str(b)+str(c)+'_'+s
def extra(r,w,code,direct=False):
    if not qcolor(keys[r]):return Q(0)
    e,x=divmod(code,27)
    R=(x//9,x//3%3,x%3)
    def price(Y):
        value=Q(0)
        for key in active[r]:
            mu=w[str(r)+'j'+key]
            if key=='common':
                value+=mu*(243-364*e)
                continue
            v,s=key.split('_')
            a=sum(int(t)*u for t,u in zip(v,Y))%3
            k=int(s[1])
            if not direct:
                if s[0]=='h':
                    z=486-364*(Q(4*e,3)+(1-e)*((a!=0)+(a==k)))
                elif s[0]=='r':
                    shifted=(a+(k-int(s[2]))*e)%3
                    z=486-364*((shifted!=0)+(shifted==k))
                else:
                    z=648-364*(e*(a==k)+2*(1-e)*(a!=0)+Q(4*e,3))
            else:
                H=[364*int(e==0 and a==j) for j in range(3)]
                E=[364*int(e==1 and a==j) for j in range(3)]
                if s[0]=='h':z=486-Q(324*sum(E),243)-2*H[k]-H[-k]
                elif s[0]=='r':
                    j=int(s[2])
                    z=486-2*H[k]-H[-k]-2*E[j]-E[(k+j)%3]
                else:z=Q(1944-3*E[k]-6*(H[1]+H[2])-4*sum(E),3)
            value+=mu*z
        return value
    group=list(symmetric(R,keys[r]))
    return Q(364,2)*sum(price(Y) for Y in group)/len(group)
def joint_table(r,w):
    h=keys[r]
    table=[extra(r,w,id) for id in range(54)]
    assert table==[extra(r,w,id,True) for id in range(54)]
    used=set()
    for parts in product(range(9),repeat=3):
        c=[(p//3,p%3,(n-p//3-p%3)%3) for n,p in zip(h,parts)]
        code=raw(h,c)
        assert code==second(h,c)
        for a in symmetric(c,h):assert table[raw(h,a)]==table[code]
        used.add(code)
        store(table[code])
    print('bins',r,qcolor(h),'used',len(used),'positive weights',len(active[r]))
    assert used==(set(range(54)) if qcolor(h) else {0})

for r in range(9):
    for key in fields(r):wants[str(r)+'j'+key]=False
active=[[k for k in fields(r) if any(p['coeff'][str(r)+'j'+k] for p in prices)] for r in range(9)]
print('active mixed terms',[sum(bool(p['coeff'][str(r)+'j'+k]) for r in range(9) for k in fields(r)) for p in prices])
stream=[];models=[]
def store(x):
    assert isinstance(x,(int,Q))
    t=unit*x
    lo,hi=floor(t),ceil(t)
    assert max(abs(lo),abs(hi))<2**103 and lo<=t<=hi<=lo+1
    stream.append((lo,hi))
def countcost(new,stage,S,r):
    # Exact extra cost as a function of the 9 mark counts, 2 colors and center moment.
    out=[]
    for j in range(13):
        b=[int(j==i) for i in range(13)]
        n=b[:9];L=n[0];K=sum(n);s0,s2,d,one=b[9:]
        z=[Q(4*s0+2*s2-2185*one,243),Q(2*(s2-s0)-one,243),Q(2*d+179*one,729),
           Q(2*K-239*one,27),Q(2*L-61*one,19) if stage else Q(L-24*one,16),one]
        price=0
        for mult,t,cc,u,idx in new:
            if idx==9:
                a0,a1,a2,a3,a4=t
                price+=Q(mult*(one*(a0+(r==0)*a1)+L*(a3+(r==0)*a2)+K*a4),S**2)
            else:
                v=10*t[9]
                q=t[r]*(sum(a*b for a,b in zip(t,n))+2*v*z[idx-3])
                price+=Q(mult,S**3)*(q+Q((239*one-K)*v*v,106*133))
        out.append(price)
    return out
def precompute(packet,stage):
    S=packet['scale'];assert type(S) is int and S==10**11
    low,hi=packet['low'],packet['hi']
    coef=packet['coeff'].copy()
    if not hi:
        for r in range(9):
            key=str(r)+'ceil';assert key not in coef;coef[key]=0
    assert set(coef)==set(wants)
    assert all(type(x) is int and (wants[s] or x>=0) for s,x in coef.items())
    print('base fields',len(coef),'Lhi, at64, floor, ceil',*[sum(coef[str(r)+s] for r in range(9)) for s in ('Lhi','at64','floor','ceil')])
    channels=[z for z in packet['channels'] if z[4]<3]
    new=[z for z in packet['channels'] if z[4]>=3]
    pairs=[(K,L) for K in range(106,134) for L in range(21 if stage else 8,41) if 20*L+3*K>=555]
    for K,L in pairs:
        assert Q(1,K)<=Q(239-K,106*133)
        assert abs(2*K-239)<=27
        assert abs(2*L-61)<=19 if stage else abs(L-24)<=16
    print('stage, pair count, physical count, extra ids',stage,len(pairs),len(channels),[x[4] for x in new])
    for m,t,c,u,idx in new:
        assert not c and not u and m>=0 and all(type(q)==int for q in (m,idx,*t))
        if idx==9:
            a,b,d,e,f=t
            lo=min(a*K+b*L+d*L*L+e*K*L+f*K*K for K,L in pairs)
            assert lo>=0
            print('polynomial min numerator',lo,t)
        else:
            assert len(t)==10 and 3<=idx<=8
    for m,t,dv,u,c in channels:
        assert type(c) is int and 0<=c<=2
        assert len(t)==9 and len(dv)==9 and len(u)==len(keys) and m>0
        assert all(type(x) is int for x in [m,*t,*dv])
        for row,k in zip(u,keys):
            assert len(row)==3 and not sum(row) and all(type(x) is int and x==row[k.index(k[i])] for i,x in enumerate(row))
        print('channel',c,m,'t',t,'c',dv,'max slope',max(abs(x) for row in u for x in row),flush=True)
    # Integer contractions, common denominator for all mixed and diagonal terms.
    F=200*S**3
    H=[[Q(sum(m*t[r]*t[s] for m,t,dv,u,c in channels),F) for s in range(9)] for r in range(9)]
    V=[[Q(sum(m*u[s][j]**2*metric(keys[s][j],c) for m,t,dv,u,c in channels),F) for j in range(3)] for s in range(len(keys))]
    shiftg=[[Q(sum(m*dv[r]*dv[s]*T[c] for m,t,dv,u,c in channels),low*F) for s in range(9)] for r in range(9)]
    inner=[[sum(metric(n[j],c)*(Q(3*n[j]-269,3))*u[i][j] for j in range(3)) for i,n in enumerate(keys)] for m,t,dv,u,c in channels]
    w={s:Q(x,S) for s,x in coef.items()}
    sig=packet['sign']
    models.append((w,channels,S,sig,low,hi,new))
    for r,key in enumerate(keys[:9]):
        counts=countcost(new,stage,S,r)
        def f(s):return w[str(r)+s]
        joint_table(r,w)
        h=key[0]
        ctr=f('center')/900
        opp=(f('pairs')-f('space'))/243
        cap=134*2*f('space')
        eta=-5*f('Lhi')/729+(f('occ')-f('vac'))/10+opp/3-cap/729-ctr*(269*(central(key)==0)-h)
        rco,pco=f('r')/200,f('p')/1000
        s1,s2,s3,s4=[f('s'+str(j))/20 for j in range(1,5)]
        # One root constant from the entire marked output square, with all three terms including ties.
        square=low*sum(V[r])
        store(counts[12]+square+hi*f('ceil')-low*f('floor')-5*f('at64')+40*f('Lhi')-(21 if stage else Q(555,20))*f('Llo')-85626*rco+60*pco+729*f('vac')/10+454*eta
              -49468*opp+cap-971*s1+121*s2+122*s3+1214*s4)
        for n in key:
            j=str(key.index(n));N=comb(n,2)
            def a(s):return f('layer'+j+s)
            for x in range(46):
                for y in range(x,46):
                    z=n-x-y
                    if not y<=z<=45:continue
                    v=(x,y,z)
                    e=x*y+y*z+z*x
                    E=364*e-243*N
                    P=364*x*y*z-81*comb(n,3)
                    if n%3:
                        m=v[central(v)]
                        i=Q(364*m-121*n,243)
                        p=Q(364*comb(m,2)-40*N,81)-(n-1)*i
                    else:
                        same=(x%3==y%3==z%3)
                        i=Q(364*same-121,243)
                        p=(1+2*i)*N-Q(364*same*e,81)
                    if n%3:
                        q=(n-m)%3;u=486
                    else:
                        q=(-x)%3 if same else None;u=162*(1+2*i)
                    colorcharge=4*(a('q1')*(u-364*((q==2)+2*(q==1)))+a('q2')*(u-364*((q==1)+2*(q==2))))
                    store(colorcharge+f('e'+j)*E/90+f('p'+j)*(3*P-n*E)/4800+
                          100*(a('i')*i+a('o')*(1-i))+2*(a('m')*(p-(n==104)*(1-i))+a('p')*((44 if n==104 else n//2)*(1-i)-p)))
        for v,n in enumerate(keys):
            ci=central(n);d=n[ci]-90;col=(269-n[ci])%3
            R=24120-n[0]*n[1]-n[0]*n[2]-n[1]*n[2]
            P=12+39*R+5*(prod(n)-720900+90*R)
            const=(sig*(v==0)+(Q(3,20)*(not stage)*f('Llo')+f('floor')-f('ceil'))*(v<9)+f('at64')*(n[0]<=64)+rco*R+pco*P+eta*d+opp*d*d)
            const+=(counts[v] if v<9 else 0)+counts[9]*(col==0)+counts[10]*(col==2)+d*counts[11]
            const+=(col==0)*(2*s1-s2+s3-2*s4)+(col==2)*(s1+s2-s3-s4)+(v==0)*(f('Llo')-f('Lhi'))
            if v<9:const+=shiftg[r][v]
            const-=Q(2*sum(m*dv[r]*inner[l][v] for l,(m,t,dv,u,c) in enumerate(channels)),F)
            slopes=[]
            for j in range(3):
                gram=Q(269,8100)*(w['gram']/10+Q(729,low)*H[r][v]) if v<9 and j==0 else Q()
                linear=Q(sum(m*t[r]*u[v][j]*metric(n[j],c) for m,t,dv,u,c in channels),F)
                b=ctr*(j==ci)+gram-linear/45
                const+=V[v][j]*(v>=9)-h*n[j]*b
                slopes.append(269*b)
            store(const)
            for value in slopes:store(value)
for stage,packet in enumerate(prices):precompute(packet,stage)
stream=[pair[1] for pair in stream]
print('rational tables',len(stream),'max absolute input bits',max(map(abs,stream)).bit_length(),flush=True)
# Evaluate the displayed equations on each maximizing grid without using the compiled tables.
directions=[]
for a,b in ((1,0),(0,1),(1,1),(2,1)):
    directions.append([[i for i in range(9) if (a*(i//3)+b*(i%3))%3==j] for j in range(3)])
def exact(k,root,m,g):
    w,channels,scale,sig,low,hi,new=models[k]
    assert len(g)==9 and min(g)>=0 and max(g)<=45 and sum(g)==269
    sizes=[[sum(g[x] for x in line) for line in pencil] for pencil in directions]
    code=[keys.index(tuple(sorted(n))) for n in sizes]
    assert tuple(sizes[0])==keys[root] and sum(r<9 for r in code)==m
    total=Q()
    for s,r in enumerate(code):
        if r>=9:continue
        def f(field):return w[str(r)+field]
        h=min(sizes[s])
        thin=directions[s][sizes[s].index(h)]
        rows=[[g[x] for x in line] for line in sorted(directions[s],key=lambda line:sum(g[x] for x in line))]
        layer=extra(r,w,second(keys[r],rows),True)
        for n,line in zip(sizes[s],directions[s]):
            v=[g[x] for x in line]
            x,y,z=sorted(v)
            if n>=100:assert (y<42) and not (n==104 and z>=43 and y==41)
            j=str(keys[r].index(n))
            N=comb(n,2)
            e=N-sum(comb(t,2) for t in v)
            E=364*e-243*N
            F=364*prod(v)-81*comb(n,3)
            layer+=f('e'+j)*E/90+f('p'+j)*(F-Q(n*E,3))/1600
            delta=(v[1]-v[2])%3
            if n%3:
                z=v[n*delta%3]
                I=364*z-121*n
                A=3*(364*comb(z,2)-40*N)-(n-1)*I
            else:
                I=364*(delta==0)-121
                A=(243+2*I)*N-1092*e*(delta==0)
            # Direct signs from uncentred moments, independent of the sorted height convention.
            if n%3:
                q=(v[1]+v[2]-n*delta**2)%3
                limit=486
            else:
                q=(v[1]+v[2])%3 if delta==0 else None
                limit=162+Q(4*I,3)
            for sign in [1,2]:
                layer+=4*f('layer'+j+'q'+str(sign))*(limit-364*((q is not None and q>0)+(sign==q)))
            top,bot=(44,1) if n==104 else (n//2,0)
            for name,val in zip('iomp',[I,243-I,A-bot*(243-I),top*(243-I)-A]):
                layer+=f('layer'+j+name)*val*(100 if name in 'io' else 2)/243
        K=K64=L=R=P=DD=E2=N0=N2=Z=C=0;per_channel=[0]*len(channels)
        for a,(n,b) in enumerate(zip(sizes,code)):
            mu=1 if a==s else 364
            K+=mu*(b<9)
            K64+=mu*(min(n)<=64)
            L+=mu*(min(n)==61)
            values=[t-90 for t in n]
            p=(sum(d*d for d in values)-1)//2
            R+=mu*p;P+=mu*(5*prod(values)+39*p+12)
            centroid=(-n[1]+n[2])%3 # inverse of 269 is -1
            assert centroid==central(n)
            DD+=mu*values[centroid]
            E2+=mu*values[centroid]**2
            color=(269-n[centroid])%3
            N0+=mu*(color==0);N2+=mu*(color==2)
            for j,line in enumerate(directions[a]):
                B=269*sum(g[x] for x in line if x in thin)-h*n[j]
                if j==centroid:Z+=mu*B
                if b<9 and n[j]==min(n):C+=mu*B
                for l,(mult,t,dv,u,c) in enumerate(channels):
                    slope=u[b][keys[b].index(n[j])]
                    metric210=(210,15*(104-n[j]),14*(n[j]-75))[c]
                    # Count square contributes once per marked profile; population cross uses every level.
                    if b<9 and j==0:per_channel[l]+=mu*Ti[c]*dv[r]*dv[b]
                    per_channel[l]-=2*mu*low*2700*metric210*dv[r]*slope*(3*n[j]-269)
                    if b<9 and n[j]==min(n):
                        per_channel[l]+=729*269*210*mu*t[r]*t[b]*B
                    per_channel[l]-=2*low*90*metric210*mu*t[r]*slope*B
                    if a==s:per_channel[l]+=low*8100*metric210*low*slope*slope
                    elif b>=9:per_channel[l]+=low*8100*metric210*mu*slope*slope
        D=DD+454
        op=E2-49468+Q(D,3)
        b0=269*(central(keys[r])==0)-h
        result=layer+sig*L+w['gram']*Q(269*C,81000)+Q(sum(z[0]*p for z,p in zip(channels,per_channel)),low*8100*210*200*scale**3)
        result+=f('Llo')*((L-21) if k else Q(20*L+3*K-555,20))+f('Lhi')*(40-Q(5*D,729)-L)
        result+=f('ceil')*(hi-K)+f('at64')*(K64-5)+f('floor')*(K-low)+f('r')*(R-85626)/200+f('p')*(P+60)/1000
        result+=f('occ')*D/10+f('vac')*(729-D)/10+f('center')*(Z-D*b0)/900
        result+=f('pairs')*op/243+f('space')*(134*486*(1-Q(D,729))-op)/243
        for j,value in enumerate((2*N0+N2-971,121+N2-N0,122+N0-N2,1214-2*N0-N2)):
            result+=f('s'+str(j+1))*value/20
        stats=[Q(2*N0+N2,1)-Q(2185,2),N2-N0-Q(1,2),2*Q(D,729)-1,K-Q(239,2),L-(Q(61,2) if k else 24),1]
        units=(Q(243,2),Q(243,2),1,Q(27,2),Q(19,2) if k else 16,1)
        for mult,t,cc,u,idx in new:
            if idx==9:
                value=sum(cost*v for cost,v in zip(t,[1,int(r==0),L*int(r==0),L,K]))
                result+=Q(mult*value,scale**2)
            else:
                q=sum(t[b]*(1 if i==s else 364) for i,b in enumerate(code) if b<9)
                v=10*t[9]
                value=t[r]*q+2*t[r]*v*Q(stats[idx-3],units[idx-3])+v*v*Q(239-K,106*133)
                result+=Q(mult*value,scale**3)
        total+=result
    return total/m
# Check all nine marked profile types and one positive support flag per initial certificate.
def build(cwd):
    exe=Path(cwd)/'review'
    subprocess.run(['/usr/bin/clang++','-O3','-std=c++17','-DNPACKETS='+str(len(prices)),source,'-o',exe],check=True,timeout=14)
    return exe
def validate_stream():
    it=iter(stream)
    with tempfile.TemporaryDirectory() as tmp:
        diagnostic_text=subprocess.check_output([build(tmp),'probe'],text=True,timeout=8)
    tests={int(row[0]):[int(x) for x in row[1:]] for row in map(str.split,diagnostic_text.splitlines())}
    probes=list(tests.values())
    for index,(num,root) in enumerate(probes_at):
        q=tests[num]
        sizes=[[sum(q[x] for x in line) for line in partition] for partition in directions]
        count=sum(min(row)<=65 for row in sizes)
        v=exact(index,root,count,q)
        print('support',index,num,q,count,v,float(v),flush=True)
        assert v<=Q(steps[index][4],120000000)
        code=raw(keys[root],[q[:3],q[3:6],q[6:]])
        part=extra(root,models[index][0],code,True)
        print('joint diagnostic',code,part,part/364,flush=True)
        assert 0<=Q(steps[index][4],120000000)-v<Q(200,10**7)
    for key in keys[:9]:
        probes.append([n//3+(j<n%3) for n in key for j in range(3)])
    for k in range(len(prices)):
        table=[]
        for r,key in enumerate(keys[:9]):
            add=[next(it) for j in range(729)]
            const=next(it)
            cells={}
            for j,n in enumerate(key):
                for x in range(46):
                    for y in range(x,46):
                        z=n-x-y
                        if y<=z<=45:cells[j,x,y]=next(it)
            terms=[[next(it) for j in range(4)] for _ in keys]
            table.append((const,cells,terms,add))
        for grid in probes:
            sizes=[[sum(grid[x] for x in line) for line in partition] for partition in directions]
            labels=[keys.index(tuple(sorted(t))) for t in sizes]
            marks=[j for j,r in enumerate(labels) if r<9]
            m=len(marks);score=0
            for a in marks:
                r=labels[a]
                const,cells,terms,add=table[r]
                addr=0
                for line in sorted(directions[a],key=lambda x:sum(grid[d] for d in x)):
                    addr=9*addr+3*(grid[line[0]]%3)+grid[line[1]]%3
                score+=const+add[addr]
                for i,n in enumerate(sizes[a]):
                    x,y,z=sorted(grid[t] for t in directions[a][i])
                    score+=cells[keys[r].index(n),x,y]
                thin=set(directions[a][sizes[a].index(keys[r][0])])
                for b,t in enumerate(labels):
                    s=terms[t][0]
                    for j,n in enumerate(sizes[b]):
                        g=sum(grid[l] for l in directions[b][j] if l in thin)
                        s+=g*terms[t][1+keys[t].index(n)]
                    score+=(1 if a==b else 364)*s
            error=Q(score,m*unit)-exact(k,labels[0],m,grid)
            print('probe',k,labels[0],m,'error',error,flush=True)
            assert 0<=error<Q(5+1093*136,unit)
    assert next(it,None) is None
validate_stream()
if sys.argv[1:]:
    assert sys.argv[1:]==['substitute']
    sys.exit(0)
with tempfile.TemporaryDirectory() as cwd:
    exe=build(cwd)
    output=subprocess.run([exe],input=' '.join(map(str,stream))+'\n',text=True,stdout=subprocess.PIPE,
                          check=True,timeout=87).stdout.splitlines()
print('completed scan',flush=True)
trials={};counts={};peaks=[[] for _ in prices]
for line in output:
    print(line)
    tag,*other=line.split()
    if tag=='trials':
        r,n=map(int,other)
        assert r not in trials
        trials[r]=n
        continue
    assert tag=='max'
    r,m,n,k,value,*g=map(int,other)
    assert (r,m,k) not in counts and n>0
    counts[r,m,k]=n
    bound=Q(value,12*unit)
    actual=exact(k,r,m,g)
    assert 0<=(bound-actual)<Q(5+1093*136,unit),(r,m,k,float(bound),float(actual))
    peaks[k].append((bound,actual,g))
assert set(trials)==set(range(9))
assert all(counts[r,m,j]==n for (r,m,k),n in counts.items() for j in range(len(prices)))
assert all(0<sum(n for (j,m,k),n in counts.items() if j==r and k==0)<=trials[r] for r in trials)
assert sum(trials.values())==323422875 and sum(counts.values())==len(prices)*283310226
for k,choices in enumerate(peaks):
    bound,actual,g=max(choices)
    sig,low,hi,end,expected=steps[k]
    print('maximum',k,'ceiling',bound,'direct',actual,'grid',g,float(bound),'target',end,flush=True)
    assert bound<end and abs(Q(expected,120000000)-actual)<Q(200,10**7)
print('PASS ordered',sum(counts.values())//len(prices),'trials',sum(trials.values()),'extrema',sum(map(len,peaks)))



