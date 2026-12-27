"""Rebuild the extension from cell ledgers, without using historical endpoints as inputs.
Run with Python 3.10+, optionally supplying the v15 archive root or parent of v4,...,v15.
"""
from profiles import rows,text,Fr,ceil,D
from itertools import product
from collections import Counter
from math import lcm

def uniq(table,k):
    assert len({r[:k] for r in table})==len(table)
    return table

def series(v,file):
    raw=rows(v,file,1 if file.endswith('/C.txt') else 0)
    *rr,end=raw
    assert sum(z[-1] for z in rr)==end[-1]
    out=Counter({(i,j):x for i,j,x in uniq(rr,2)})
    assert all(0<=j<=i<50 and x>0 for (i,j),x in out.items())
    if file.endswith('/C.txt'):assert end[:3]==(3,8000,2)
    return out

def full_grid(v,file,d,n):
    *rr,end=rows(v,file)
    assert end==(d,n,n//50,*(sum(r[l] for r in rr) for l in (2,3,4)))
    assert all(4<=j<=i<50 and 0<=a<=b and 0<=c<=b-a for i,j,a,b,c in uniq(rr,2))
    return {(i,j):(a,b,c) for i,j,a,b,c in rr}

def check_support():
    assert rows(9,'weights.txt')[:27]==rows(8,'weights.txt')[:27]
    for v,name in [(14,'compact/base/weights.txt'),(15,'side/weights.txt')]:
        assert rows(9,'weights.txt')==rows(v,name)
    assert [(a,w) for a,w in steps if a<250]==[(5*i,W[i]) for i in range(24,50)]
    assert all(i+1+4*(j+1)<=200 for i in range(50) for j in range(i+1) if G(i,j))
    # The old pair weight changes at .125, .155, .180 and .200, all grid cuts.
    assert all(G(i,j)==0 for i in range(39,40) for j in range(39,i+1))
    assert all(7*G(i,j)==old(i,j)*D*rho(i,j) for i in range(50) for j in range(i+1) if old(i,j))
    cuts=[k for k,w in steps]
    above=[(cuts[i+1],cuts[j+1]) for i in range(len(cuts)-1)
            for j in range(i+1) if steps[i][1]+steps[j][1]>D]
    assert len(above)==435
    assert all(i+j<=436 and (i+4*j<=1000 if i<=250 else 5*i+4*j<=1995) for i,j in above)

def G(i,j):return max(0,W[i]+W[j]-D)
def old(i,j):return max(0,7-sum(k>=t for t in (25,31,36,40) for k in (i,j)))
def rho(i,j):return Fr(7*G(i,j),old(i,j)*D)
def cost(data):return Fr(sum(7*G(i,j)*x for (i,j),x in data.items()),D)

def lost(d):
    # Expand encoded v6 edge memberships as sets of cube addresses. Each
    # charge belongs to the union of selected cubes, independently of multiplicity.
    groups=Counter(); actual=Counter(); block=Counter(); count=multiple=0
    seen=set()
    for entry in rows(6,f'third/edges{d}.txt'):
        if len(entry)==4:
            i,j,k,y=entry
            assert (i,j,k) not in block
            block[i,j,k]=y
            continue
        code,y=entry
        assert code not in seen and y>0
        seen.add(code)
        z,s=divmod(code,8); z,k=divmod(z,100); i,j=divmod(z,160)
        pts=set(product(*[(t,t+1) if s&b else (t,) for t,b in zip((i,j,k),(4,2,1))]))
        assert all((a//4,b//4,c//4)==(i//4,j//4,k//4) for a,b,c in pts)
        groups[i//4,j//4,k//4]+=y
        hits=len(pts&selected)
        if hits:
            assert max(c for a,b,c in pts)<96
            actual[i//4,j//4]+=y
            count+=1
            multiple+=hits>1
    assert block==groups
    *rr,end=rows(13,f'cross/orig{d}.txt')
    assert end[-1]==sum(actual.values())
    assert actual==Counter({(i,j):y for i,j,y,x,g in uniq(rr,2)})
    assert all(y>=x*g and g==old(i,j)>0 for i,j,y,x,g in rr)
    amount=sum(y*rho(i,j) for i,j,y,x,g in rr)
    base=Counter({(i,j):x for i,j,y,x,g in rr})
    print('withdrawals',d,'affected pairs',len(rr),'encoded hits',count,'multiple',multiple,'extra debit',amount-cost(base))
    return amount,base

def own_cube_sums():
    revised=uniq(rows(8,'active/revised.txt'),3)
    assert {r[:3] for r in revised}==selected
    assert len(touched)==63 and all(128<=i<160 and 80<=j<=i and k<=83 for i,j,k in selected)
    direct=sum(x*rho(i//4,j//4) for i,j,k,x in revised)
    f=uniq(rows(6,'third/fine3200.txt'),3)
    assert all(0<=k<=j<=i<160 and k<100 for i,j,k,x in f)
    coarse=Counter()
    for i,j,k,x in f:coarse[i//4,j//4,k//4]+=x
    assert coarse==Counter({(i,j,k):x for i,j,k,x in uniq(rows(6,'third/cells3200.txt'),3)})
    fifth=sum(x*rho(i//4,j//4) for i,j,k,x in f if (i,j,k) not in selected)
    strip=sum(x*rho(i//4,j//4) for i,j,k,x in f if k>=96)
    assert sum(k>=96 for i,j,k,x in f)==39
    assert strip==Fr(216809325830741,600000)
    return direct,fifth,strip

def geometry(n):
    # Project the common subgrid, without any Cartesian-range rounding.
    h=lcm(n,800); q=h//800; f=h//n
    def targets(i):
        a={z//f for z in range(q*i,q*(i+1))}
        return a
    cells=set(); total=0
    for i,j,k in selected:
        for a,b,c in product(targets(i),targets(j),targets(k)):
            if a>=b>=c:
                assert (200*a//n,200*b//n)==(i//4,j//4) and (c+1)*25<=3*n
                cells.add((a,b,c));total+=1
    for v in range(n//4):
        marked={z//q for z in range(f*v,f*(v+1))}
        assert marked==set(range(800*v//n,(800*v+799)//n+1))
    return total,len(cells)

def changes():
    gross=restored=zero=covered=U12=U13=U14=U15=missing=ordinary=whole=Fr()
    for d,n in enumerate((4800,2000,1000,800),4):
        hist=series(7,f'grid/g{d}.txt'); strip=series(9,f'slab/g{d}.txt')
        ref=series(10,f'moment/grid{d}.txt'); new=series(12,f'density/grid{d}.txt')
        omit=series(13,f'cross/removed{d}.txt'); back=series(13,f'cross/grid{d}.txt')
        assert hist==strip+ref and all(24<=j<=i<29 for i,j in strip)
        assert set(omit)|set(back)<=touched and set(strip).isdisjoint(touched)
        assert all(new[k]==back[k]+omit[k] for k in touched)
        assert all(x<=new[k] for k,x in omit.items())
        X=full_grid(14,f'compact/grids/grid{d}.txt',d,n); Y=full_grid(15,f'grids/grid{d}.txt',d,n)
        assert {k:a for k,(a,b,c) in X.items() if a}==dict(ref+new)
        assert {k:a for k,(a,b,c) in Y.items() if a}=={k:b for k,(a,b,c) in X.items()}
        charge,baseline=lost(d)
        assert set(baseline)<=touched and all(x<=ref[k] for k,x in baseline.items())
        assert geometry(n)==[(737280,737280),(92574,57674),(27552,8620),(3490,3490)][d-4]
        zero+=charge; covered+=cost(baseline)
        gross+=cost(hist)//1
        restored+=cost(strip)
        for k,(pv,b,c) in Y.items():
            a,p,e=X.get(k,(0,0,0)); i,j=k
            assert pv==p
            if k not in touched:assert a+e==p and p+c==b
            price=Fr(7*G(i,j),D)
            U12+=price*new[k]*(k not in touched)
            U13+=price*(new[k]-omit[k])
            U14+=price*e
            U15+=price*c
            missing+=price*(b-p-c)
            # Direct disjoint version. Remove all four generations of
            # intersecting payments from the full latest grids.
            omitted=baseline[k]+omit[k]+(p-a-e)+(b-p-c)
            assert 0<=omitted<=b and (not omitted or k in touched)
            ordinary+=price*(b-omitted)
            whole+=price*b
    excess=zero-covered
    assert excess==Fr(6905292246559,300000)
    assert U12==Fr(96664627377654080094,D) and U13==Fr(110074428635953209337,D)
    assert U14+U13==Fr(114480333502947837859,D)
    assert missing==Fr(25315825088749195,D)
    print('ordinary exact disjoint lower sum',ordinary,'retained excess withdrawal',excess)
    print('increments v12, v13, v14 additional, v15 additional, v15 excluded',U12,U13,U14,U15,missing)
    return gross,restored,zero,U12,U13,U13+U14,U13+U14+U15,ordinary,excess,whole

def inactive():
    earlier=0
    for name in ('zero','inactive','wedge'):
        data=series(7,f'grid/{name}.txt')
        assert all(i>=34 for i,j in data)
        if name=='inactive':assert all(j>=30 for i,j in data)
        if name=='wedge':assert all(j<30 for i,j in data)
        earlier+=cost(data)//1
    first=0
    for n,x,y,q,z in rows(7,'weighted/matrix.txt'):
        if n!=128000:continue
        assert x%5==y%5==0 and 180<=x<230 and 95<=y<150
        i=x//5;j=y//5
        assert old(i,j)==4-(x>=200)-(y>=125)
        first+=int(z*rho(i,j))
    oldtab,newtab=({(i,j):a for g,s,i,j,q,a in rows(v,'fourth/matrix.txt') if (g,s)==(n,4)}
                   for v,n in [(8,16000),(9,8000)])
    assert set(newtab)<=set(oldtab) and len(oldtab)==111 and len(newtab)==109
    allrows=[]
    for i,j in sorted(oldtab):
        a=oldtab[i,j];b=newtab.get((i,j),0)
        allrows.append((i,j,a,b,8+(b>a),max(a,b)*G(i,j)//D))
    assert allrows==rows(9,'fourth/choice.txt')
    fourth=sum(x[-1] for x in allrows)
    print('original inactive, first-tail increment, one fourth alternative',earlier,first,fourth)
    return earlier+first+fourth

def side_and_short():
    short=Fr()
    for d,n in enumerate((1600,800,600),5):
        tab=full_grid(15,f'grids/short{d}.txt',d,n)
        assert all(i<40 and b==a+c for (i,j),(a,b,c) in tab.items())
        assert n%200==0 and 2*1000>=n
        geometry(n)
        short+=cost({k:b for k,(a,b,c) in tab.items()})
    side=nrows=0
    for d,n in enumerate((4000,2200,1600,1200,1000,1000,800,800),4):
        f=rows(15,f'side/t{d}-{n}.txt')
        m=n//200
        assert [(i,j) for i,j,x in f]==[(i,j) for i in range(40*m,50*m) for j in range(36*m,i) if G(i//m,j//m)]
        assert all(x>=0 for i,j,x in f)
        side+=sum(x for i,j,x in f);nrows+=len(f)
    assert nrows==15466 and side==26315050899287
    print('short exact, side once, rows',short,side,nrows)
    return short,side

def tails():
    table=rows(8,'tails/fine.txt')
    assert [d for d,n,b,k,x in table]==list(range(4,10))
    assert all(n%200==0 and k*1000>=n for d,n,b,k,x in table)
    least=min(rho(i,j) for i in range(40,50) for j in range(36))
    assert least==Fr(4389,10000)
    olddeep=sum(rows(4,f'deep/g{d}.txt')[0][-1] for d in (10,11))
    return sum(x for d,n,b,k,x in table)+int(least*olddeep)

def correction():
    full=series(7,'grid/C.txt');slab=series(9,'slab/C.txt')
    retained=Counter({(i,j):x for i,j,x in uniq(rows(10,'cost/rows.txt'),2)})
    assert full==slab+retained and all(24<=j<=i<29 for i,j in slab)
    faces=Counter({(i,j):x for i,j,n,x in uniq(rows(10,'face/face32000.txt'),2)})
    assert set(faces).isdisjoint(slab)
    assert all(x<=retained[k] for k,x in faces.items())
    *calculations,footer=rows(14,'compact/section/f60000.txt')
    assert footer[0]==60000 and sum(x for i,j,x in uniq(calculations,2))==footer[-1]
    new=footer[-1]
    assert all(G(i,j)>0 for i,j,x in calculations)
    x,y,z=cost(full),cost(slab),cost(faces)
    assert ceil(x)-y>=ceil(x-y)
    delta=ceil(x-y)-int(z)-new
    assert delta==4161175344360
    print('C full, strip, retained ceiling, face floor, replacement',x,y,ceil(x-y),int(z),new)
    return ceil(x),y,int(z),delta,new

def switch():
    inactive={}; sums=Counter()
    for i,j,k,n,x in uniq(rows(9,'bonus/regions.txt'),3):
        assert i<40 and j<=i and k<12
        sums[i//2,j//2,k]+=x
    for i,j,k,*z in uniq(rows(9,'switch/matrix.txt'),3):
        inactive[i,j,k]=sum(z[:-1])+max(z[-1],sums[i,j,k])
    assert set(sums)==set(inactive) and len(sums)==29
    assert [(i,j,k,x) for (i,j,k),x in inactive.items()]==rows(9,'bonus/sector3.log',1)
    U=Counter({(i,j):x for i,j,x in uniq(rows(13,'switch/bands.txt',1),2)})
    assert set(U)=={(i,j) for i in range(20) for j in range(i+1)}
    assert sum(U.values())==54116282346118231
    for d in range(3,8):
        head,*table=rows(9,'bonus/sector3.log') if d==3 else rows(4,f'switch/sector{d}.log')
        assert sum(r[-1] for r in uniq(table,3))==head[-1]
        for i,j,k,x in table:U[i,j]-=x
    assert min(U.values())>=0
    price=ceil(Fr(3211533703347000001+sum(U.values()),10**6))
    assert price==3231367129212
    old=Fr(text(9,'mass.txt')[6].split()[-1])
    *terms,total,end=text(13,'mass/upper.log')
    assert terms==text(14,'compact/mass/upper.log')[:-2]
    assert [(int(r),int(k)) for r,k,x in map(str.split,terms)]==[(r,k) for r in (4,5) for k in range(5)]
    new=sum((-1)**int(k)*Fr(x) for r,k,x in map(str.split,terms))
    assert new==Fr(total.split()[-1])<old
    s9,s12,s13=(rows(v,p,1) for v,p in [(9,'bonus/result.log'),(12,'switch/result.txt'),(13,'switch/result.txt')])
    for a,b,c in zip(s9,s12,s13,strict=True):
        assert a==b[:4]==c[:4] and 0<c[3]<=b[-1]<=c[-1]
    fees=[ceil(mass*price*10**6)-sum(x[-1] for x in data) for mass,data in [(old,s9),(old,s12),(new,s13)]]
    print('switch cap, v9 v12 v13 net',price,*fees)
    return *fees,ceil(new*Fr(10**19,3))

def check():
    check_support()
    direct,fifth,fifth_strip=own_cube_sums()
    m,slab,withdraw,U12,U13,U14,U15,disjoint,excess,whole=changes()
    inactive_total=inactive(); legacy=tails()
    short,side=side_and_short()
    U15+=short
    assert U15==Fr(133238150553062137016,D)
    initial,Cs,face,delta,C=correction()
    sw9,sw12,sw13,universal=switch()
    primary=int(text(9,'baseline.txt')[-1].split()[-1])+int(text(8,'analytic/delay.txt')[-1].split()[-1])+1
    triple9=31346427829518;triple11=37914582991876 # profiles.py
    strip=Cs-slab-fifth_strip
    assert strip==Fr(975778442350618529,120000)
    print('withdrawn ordinary strip, unselected fifth strip, net gain',slab,fifth_strip,strip)
    print('active direct, unselected fifth, withdrawals',direct,fifth,withdraw)
    common=primary+initial-int(strip)-int(direct+fifth-withdraw)-m-inactive_total-legacy
    z9=common+sw9-triple9
    z10=z9-face
    z11=common+sw9-triple11-face
    z12=common+sw12-triple11-face-int(U12)
    z13=common+sw13-triple11-face-int(U13)
    z14=common+sw13-triple11-face-int(U14)-delta
    z15=common+sw13-triple11-face-int(U15)-delta-side
    assert z15==z14+int(U14)-int(U15)-side
    for v,z in enumerate((z9,z10,z11,z12,z13,z14,z15),9):
        assert z==int(text(v,'endpoint.txt')[0])
        print('v',v,'reassembled',z)
    # A second route. Use the currently retained supports only, discarding
    # all rounded historical substitutions. The only surviving debit is
    # the slightly excessive legacy withdrawal charged above.
    plain=(primary+C+sw13-triple11-inactive_total-legacy-side
           -disjoint-short-direct-(fifth-fifth_strip)+excess)
    assert plain<=z15 and z15-plain<10
    print('current supports only, slack from historical rounding',z15-plain)
    assert z15-plain==Fr(5986377,2000000)
    print('Exact unit withdrawals, optional check only',ceil(plain-excess))
    assert ceil(plain-excess)==3156082527299008311
    reduced=int(text(14,'compact/base/brief10000.log')[0].split()[-1])+1+C+universal-int(whole)-side
    assert reduced==3162087611538584931
    print('compact v15 alternative',reduced)
    print('joint over v11 ordinary, short unrounded',U15)
    print('PASS')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    (den,),*steps=rows(9,'weights.txt')
    assert den==D
    W=[next((y for t,y in reversed(steps) if t<=5*i),D) for i in range(50)]
    selected=set(uniq(rows(6,'third/selected.txt'),3))
    assert len(selected)==3490
    touched={(i//4,j//4) for i,j,k in selected}
    check()
