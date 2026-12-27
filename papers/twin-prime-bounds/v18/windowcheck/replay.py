"""Check the switched extraction independently. Python 3.10 or later."""
import argparse
import hashlib
from itertools import product
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise SystemExit("Please enable assertions")

ROOT = Path(__file__).resolve().parent
EXPECTED = "7a29c3fbe99b9a5edec217736fa49ba21df0444687792fcaa87e58308cd2fd63"
WEIGHTS = "5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c"
TOTALS = {
    4: (390, 1567829, 1540826, 2328551153869427, 1682718093383814, 2586833934729681),
    5: (320, 7083081, 7083081, 134762303898532, 125568465008375, 137072003416035),
}

def read(data):
    rows = []
    for line in data.splitlines():
        r,j,k,p,paid,old,whole,new = map(int,line.split())
        assert r in (4,5) and 0<j<r and 120<=k and r*k+j<=1000
        assert 0<=paid<=p and p and 0<=old<=new and 0<=whole<=new
        rows.append((r,j,k,p,paid,old,whole,new))
    keys = [row[:3] for row in rows]
    assert keys==sorted(set(keys))
    for n in TOTALS:
        section=[row[3:] for row in rows if row[0]==n]
        totals=(len(section),*map(sum,zip(*section)))
        assert totals==TOTALS[n]
        print("labels",n,*totals)
    assert hashlib.sha256(data).hexdigest()==EXPECTED
    print("payment",sum(row[-1] for row in rows))
    return rows

def check_slots():
    count=0
    for J in (619,614,609,604,599):
        S=1000-J
        U=2*S//3
        L=2*J-1000
        w=U-L
        assert 0<w<=S and U>208
        for p in range(w):
            assert 3*(p+1)<=2*S-3*L
        for p in range(L,U):
            assert 3*(p+1)<=2*S
        for l,width in product(range(120,S), (1,2)):
            h=l+width
            if h>S:
                continue
            for g,indices in enumerate((range(h-w,l-1),range(max(0,S-l-w),S-h))):
                for p in indices:
                    assert p>=0
                    count+=1
                    for n,v in product((l,h),(p,p+1)):
                        capacity = (n,S-n)[g]
                        assert capacity-v >= (1 if g==0 else 0)
                        assert 3*(capacity-v)<=2*S-3*L
    print("outer slot endpoint tests",count*4)
    pairs=0
    for i in range(40,209):
        for s in range(i+1):
            b,offset=divmod(s,64)
            k,shift=divmod(i,64)
            q=64*(b+k)+offset+shift
            assert q==s+i and q+1<=417 and 0<=b+k<=6
            pairs+=1
    print("word index pairs",pairs)

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--expected",type=Path,default=ROOT.parent/"window"/"full.txt")
    cli.add_argument("--weights",type=Path,default=ROOT.parents[1]/"v14"/"compact"/"base"/"weights.txt")
    cli.add_argument("--full",action="store_true",help="regenerate all sections")
    cli.add_argument("--sanitize",action="store_true",help="instrument integer and memory indexing operations")
    cli.add_argument("--pilot",action="store_true",help="regenerate only least indices which are multiples of 24")
    args=cli.parse_args()
    assert not (args.pilot and args.full)
    expected=args.expected.read_bytes()
    saved=ROOT/"independent.txt"
    if saved.exists():
        assert expected==saved.read_bytes()
    rows=read(expected)
    check_slots()
    if args.pilot or args.full or args.sanitize:
        weights=args.weights.read_bytes()
        assert hashlib.sha256(weights).hexdigest()==WEIGHTS
        if args.pilot:
            expected=b"".join(line for line,row in zip(expected.splitlines(keepends=True),rows) if row[2]%24==0)
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/"interval"
            flags=["-std=c++17","-O3"]
            if args.sanitize:
                flags+=["-fsanitize=undefined","-fno-sanitize-recover=all"]
            subprocess.run(["g++",*flags,ROOT/"interval.cpp","-o",target],check=True)
            run=subprocess.run([target,*(["24"] if args.pilot else [])],check=True,input=weights,stdout=subprocess.PIPE)
            assert run.stdout==expected
            print("regenerated rows",len(expected.splitlines()))
    print("PASS")

if __name__=="__main__":
    main()
