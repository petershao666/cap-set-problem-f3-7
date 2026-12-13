"""G362. Reconstruct the rank >=3 certificates on actual ordered centered grids."""
import sys,tempfile,subprocess,hashlib,json
from fractions import Fraction as F
from math import prod,comb,ceil
from itertools import product
from pathlib import Path
assert __debug__
source='high_anchor61_review.cpp'
def read(fn,key):
    data=Path(fn).read_bytes();v=hashlib.sha256(data).hexdigest()
    print(fn,v,flush=True)
    assert key==v
    return data
read(source,'8fcd37cefde8b3bfca3a806d35c0ae1c362bf0cb27d9d6322c7ac1e8c9dbd9a9')
records=json.loads(read('high_anchor61_pair.json','74beb568b09fd1ceafc729fab42b483e62481f93845bed993ece83b9f8919d84'))
records+=json.loads(read('high_anchor61_bal_pair.json','762f58c0574c0d2bf71d04f70d4ee826d93f192a8a5f043b25f230a1a0de88d4'))
assert [(r['eps'],r['bound']) for r in records]==[(0,34),(1,12),(0,29),(1,11)]
for r,prior in zip(records,[40,35,34,12]):r['prior']=prior
keys=[(u,v,269-u-v) for u in range(61,90) for v in range(u,105) if v<=269-u-v<=104]
assert len(keys)==176
def center(a):
    h=sum(a)
    return (h*(a[1]-a[2]))%3
def spectra():
    # All projective b and representatives of ell. Repeated signatures are harmless.
    points=[x for x in product(range(3),repeat=6) if next((i for i in x if i),0)==1]
    assert len(points)==364
    cuts=[[i for i,x in enumerate(points) if sum(a*b for a,b in zip(x,y))%3==0] for y in points]
    assert all(len(c)==121 for c in cuts)
    cuts.append(range(364))
    rows=set()
    for rank in range(2,7):
        for det in [1,2]:
            colors=[(sum(v*v for v in x[:rank-1])+det*x[rank-1]**2)%3 for x in points]
            n1,n2=colors.count(1),colors.count(2)
            this=set()
            for cut in cuts:
                v=[colors[i] for i in cut]
                this.add((n1,n2,364-len(cut),v.count(1),v.count(2),1))
            print('T rank',rank,'det',det,'totals',n1,n2,'signatures',len(this))
            rows|=this
    return sorted(rows)
rows=spectra()
# Verify H, E and R inequalities from direct projective counts of all diagonal forms
# in dimensions six and five, with arbitrary shifts or a linear term on the radical.
def polygons():
    for dim in (5,6):
        for rank in range(dim+1):
            for det in ([1,2] if rank else [0]):
                d=[1]*(rank-1)+([det] if rank else [])+[0]*(dim-rank)
                colors=[sum(a*x*x for a,x in zip(d,t))%3 for t in product(range(3),repeat=dim)]
                counts=[colors.count(i) for i in range(3)]
                H=[n//2 for n in counts]
                assert sum(H)==(3**dim-1)//2
                assert H[1]+H[2]+max(H[1:])<=2*3**(dim-1)
                if dim==5:
                    assert all(2*(H[1]+H[2])+c<=324 for c in [81,*counts])
                else:
                    assert H[1]+H[2]<=324
polygons()
print('distinct actual signatures',len(rows),flush=True)
def linear(x,e,prior):
    c=x[0]
    out={}
    for n,m,i in [(61,1,3),(104,2,5)]:
        E=364*x[i]-243*m*comb(n,2)*c
        P=364*x[i+1]-81*m*comb(n,3)*c
        out['e'+str(n)]=E
        out['p'+str(n)]=3*P-n*E
    L=c+364*x[1]
    K=c+364*x[13]
    out.update(Lmax=prior*c-L,LK=20*L+3*K-555*c,floor8=L-8*c,K=K-106*c,Khigh=133*c-K)
    out['P']=364*x[8]+(-4384+60)*c
    sites={}
    for i in (15,17,19,21,23,25):
        n,m=(61,1) if i<21 else (104,2)
        I=sites[i]=364*x[i]-121*n*m*c
        M=1092*x[i+1]-120*m*comb(n,2)*c-(n-1)*I
        out['occ'+str(i)]=I-243*e*c*(i==15)
        out['pair'+str(i)]=M
        out['slack'+str(i)]=n//2*(243*m*c-I)-M
    out['oppositeMax']=(486*104*(1-e)+49468-243*e-841)*c+2*out['pair15']-364*x[10]
    out['sameLower19']=sites[19]-e*(364*x[27]-121*c)
    out['cross15.21.23']=972*c-2*sites[15]-sites[21]-sites[23]
    out['cross17.23.23']=972*c-2*sites[17]-2*sites[23]
    return out
def joint(name,facets,code):
    # Pair of B,C orders is already incorporated for H,R,E.
    a=code%3;b=code//3%3;c=code//9%3;u=code//27
    T=(a+b+c-u)%3
    if name.startswith('hull'):
        line=facets[int(name[4:])]
        h=[T==1,T==2,u,not u and T==1,not u and T==2]
        return line[-1],364*sum(x*y for x,y in zip(line,h))
    assert name[0] in 'HRE' and name[1:4] in cl
    x,y,z=map(int,name[1:4]);i=int(name[4])
    pairs=[(x*(a+u)+y*(v-u)+z*(w-u))%3 for v,w in [(b,c),(c,b)]]
    if name[0]=='H':
        assert i in [1,2] and len(name)==5
        return 2916,-364*sum(4*u+3*(not u)*((t!=0)+(t==i)) for t in pairs)
    if name[0]=='R':
        assert i in [1,2] and len(name)==6
        j=int(name[5]);assert j<3
        shifted=[(v+(i-j)*u)%3 for v in pairs]
        return 972,-364*sum((a!=0)+(a==i) for a in shifted)
    assert i<3 and len(name)==5
    return 3888,-364*sum(4*u+6*(not u)*(t!=0)+3*u*(t==i) for t in pairs)
cl={''.join(map(str,t)) for t in product(range(3),repeat=3) if next((v for v in t if v),0)==1}
def block(r,k):
    # Literal weighted norm terms before rounding up. Occupied origin is removed at central levels.
    e=r['eps'];n=269-e;h=61-e;v=keys[k]
    row=[F(0)]*4
    for s,lam in enumerate(r['lam']):
        u=r['u'][s][k]
        assert len(u)==3 and sum(u)==0 and all(type(x)==int and x==u[v.index(v[j])] for j,x in enumerate(u))
        for j,m in enumerate(v):
            removed=e*(j==center(v));t=m-removed
            w=(F(3*(104-t),311-n),F(3*t-226+2*e,313-n))[s]
            p=F(u[j],r['unit'])
            row[j+1]-=2*lam*p*w
            row[0]+=lam*w*p*(p+2*(removed+F(h*t,n)))
    if k==0:
        row[1]+=r['alpha'];row[0]-=r['alpha']*(e+F(h*h,n))
    return row
def build(r):
    eps=r['eps'];assert r['delta']==3 and r['gate']==8
    assert r['scale'] in [10**10,10**11] and r['unit']==10**10
    assert len(r['lam'])==2 and all(type(x)==int and x>=0 for x in r['lam'])
    assert len(r['u'])==2 and all(len(row)==176 for row in r['u'])
    assert type(r['alpha'])==int and r['alpha']>0 and r['mu']==0
    facets=r['facets']
    for plane in facets:
        assert len(plane)==6 and all(type(z)==int for z in plane)
        assert all(sum(x*y for x,y in zip(plane,row))>=0 for row in rows)
    assert len(r['names'])==len(set(r['names']))==len(r['q'])
    eq={'P','e61','p61','e104','p104','occ15'}
    basis=[linear([int(i==j) for j in range(28)],eps,r['prior']) for i in range(28)]
    co=[0]*797
    for name,z in zip(r['names'],r['q']):
        assert type(z)==int and (z>=0 or name in eq)
        if not z:continue
        if name in basis[0]:
            for j,col in enumerate(basis):co[j]+=z*col[name]
        else:
            terms=[joint(name,facets,i) for i in range(54)]
            assert len(set(a for a,b in terms))==1
            co[0]+=z*terms[0][0]
            for j,(a,b) in enumerate(terms):co[732+j]+=z*b
    for k in range(176):
        a=[ceil(y) for y in block(r,k)]
        assert all(a[j+1]==a[keys[k].index(x)+1] for j,x in enumerate(keys[k]))
        co[28+4*k:32+4*k]=a
    assert not any(co[786:]) and co[2]==co[7]==co[9]==co[11]==co[12]==co[14]==0
    assert co==r['raw_price'] and max(map(abs,co))<2**62
    print('active',eps,[(key,x) for key,x in zip(r['names'],r['q']) if x])
    print('facets',len(facets),'maximum coefficient',max(map(abs,co)),flush=True)
    return co

def literal(r,grid):
    # Score actual rows in an arbitrary complementary direction, independently of the pole basis.
    q=dict(zip(r['names'],r['q']))
    assert sum(grid)==269 and max(grid)<=45 and min(grid)>=0
    coord=[[j//3 for j in range(9)]]+[[(j+t*(j//3))%3 for j in range(9)]for t in range(3)]
    pops=[[sum(g for g,x in zip(grid,v) if x==h)for h in range(3)] for v in coord]
    assert all(tuple(sorted(x)) in keys and center(x)==0 for x in pops)
    assert pops[0]==[61,104,104]
    marks=[i for i,x in enumerate(pops) if min(x)==61]
    price=F(0);literal_score=F(0);e=r['eps']
    for s in marks:
        b=0 if s else 3
        split=[[sum(grid[k] for k in range(9) if coord[s][k]==i and coord[b][k]==j) for j in range(3)] for i in range(3)]
        t=center(split[0])
        # Fresh physical-site evaluation allowing nontrivial transverse shear.
        a=[1,len(marks)-1,grid[0]*(len(marks)-1)]+[0]*25
        a[27]=int(t==0)
        colors=[]
        for h,cuts in enumerate(split):
            n=sum(cuts)
            ci=center(cuts);colors.append((n-cuts[ci])%3)
            sites=[ci,ci-t,ci+t] if h else [0,t,-t]
            j=21 if h else 15
            for k,pos in enumerate(sites):
                y=cuts[pos%3]
                a[j+2*k]+=y
                a[j+2*k+1]+=comb(y,2)
            a[5 if h else 3]+=comb(n,2)-sum(comb(y,2) for y in cuts)
            a[6 if h else 4]+=prod(cuts)
        for j,n in enumerate(pops):
            if j!=s:
                d=[z-90 for z in n]
                a[8]+=12+39*((sum(z*z for z in d)-1)//2)+5*prod(d)
                a[10]+=d[0]**2
                a[13]+=min(n)<=65
            v=tuple(sorted(n));sub=[k for k in range(9) if coord[s][k]==0]
            hist=[sum(grid[k]for k in sub if coord[j][k]==level)for level in sorted(range(3),key=n.__getitem__)]
            m=1 if s==j else 364
            row=block(r,keys.index(v))
            literal_score+=m*sum(x*z for x,z in zip(row,[1]+hist))
            price+=m*sum(ceil(x)*z for x,z in zip(row,[1]+hist))
        score=0
        for key,v in linear(a,e,r['prior']).items():
            score+=q.get(key,0)*v
        code=sum(c*3**i for i,c in enumerate(colors))+27*int(t!=0)
        for key,v in q.items():
            if v and key.startswith(('H','R','E','hull')):
                score+=sum(joint(key,r['facets'],code))*v
        price+=score;literal_score+=score
    assert 0<=price-literal_score<len(marks)*1093*62
    return int(price)*(6//len(marks))
def apply(r):
    eps=r['eps']
    h,n=61-eps,269-eps
    strength=r['alpha']
    mul=sum(r['lam'])
    lm=dict(zip(r['names'],r['q']))['Lmax']
    threshold=ceil(F(729*mul,strength))
    assert threshold==1+r['bound']
    for name,z in zip(r['names'],r['q']):
        if not name.startswith('balance:'):continue
        assert not z
        _,a,b,c=name.split(':')
        a,b,c=map(int,(a,b,c));assert a>0
        for ell in range(8,r['prior']+1):
            u=(h*ell)%n
            assert a*[269,67][eps]*u*(n-u)>=ell*n*(b*ell+c)
    left=[]
    for ell in range(8,r['prior']+1):
        u=(h*ell)%n
        low=F(u*(n-u),n*ell)
        top=F(41)+ell*(20-eps-F(h*h,n))
        assert 0<=low<=top
        k=strength-F(729*mul,ell)
        floor=(low if k>=0 else top)*k+lm*(r['prior']-ell)
        excess=6*floor-r['maximum']
        if excess<=0:left.append(ell)
        print('endpoint',eps,r['prior'],ell,k,'min excess',excess,flush=True)
    now=max(left,default=7)
    assert now<=r['bound']
    print('bound',eps,r['prior'],'to',now,'raw',r['bound'],'price margin at nominal',threshold*strength-729*mul)
    return now
def sweep(exe,idx,group):
    co=[coeffs[i] for i in group]
    if len(co)==1:co*=2
    data=' '.join(str(z) for x in co for z in x)+'\n'
    answers=subprocess.check_output([exe],input=data,text=True,timeout=42).splitlines()
    assert len(answers)==5
    t=[[3626100,28854,81],[3304548,14457,0],[2979768,0,0]]
    for k,row in enumerate(answers[:3]):
        print(row)
        assert row.split()==['tally',str(k),*map(str,t[k])]
    if len(group)==1:group*=2
    for k,i in enumerate(group):
        r=records[i]
        tag,num,score,*grid=answers[3+k].split()
        assert tag=='maximum' and int(num)==k
        print('case',idx,i,r['eps'],score,grid,flush=True)
        assert int(score)==r['maximum']==literal(r,list(map(int,grid)))<0
        if k==0 or group[k]!=group[0]:apply(r)
coeffs=[]
for idx,r in enumerate(records):
    coeffs.append(build(r))
    assert literal(r,r['grid'])==r['maximum']<0
    print('literal',idx,r['eps'],r['grid'],r['maximum'],flush=True)
if sys.argv[1:]:
    assert sys.argv[1:]==['probe'];print('LITERAL PASS')
else:
    with tempfile.TemporaryDirectory() as dst:
        exe=Path(dst)/'review'
        subprocess.run(['/usr/bin/clang++','-std=c++17','-O3',source,'-o',exe],check=True,timeout=14)
        for idx,start in enumerate(range(0,len(records),2)):
            sweep(exe,idx,list(range(start,min(len(records),start+2))))
    print('FULL PASS',len(records),flush=True)

