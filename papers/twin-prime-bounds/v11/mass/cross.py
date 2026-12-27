"""Cross-check the standard-library grouped sums with the direct GMP program."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations_with_replacement as bags
from pathlib import Path
import argparse,os,subprocess,tempfile
from verify import find_v9,expanded,read_coefficients,verify

here=Path(__file__).resolve().parent

def compare(exe,src,weight_file,coarse=False):
    buf=StringIO()
    with redirect_stdout(buf):
        amount,mass=verify(read_coefficients(src),weight_file,coarse)
    out=subprocess.run([exe,weight_file,src,*(['coarse'] if coarse else [])],
                       text=True,capture_output=True,check=True)
    expect=[s for s in buf.getvalue().splitlines() if s.startswith(('positive slices','mass ','charge '))]
    assert sorted(expect)==sorted(out.stdout.splitlines()),(expect,out.stdout)
    living=0
    for line in out.stderr.splitlines():
        key,r,m,total,pos=line.split()
        assert key=='slices' and 3<=int(m)<=int(r)<=8 and 0<=int(pos)<=int(total)
        living+=int(total)
    assert living==3918989,living
    print(src.name,'coarse' if coarse else 'fine',living,'slices, charged lengths',sorted(mass),'price',amount,flush=True)
    return amount,mass

def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('files',nargs='*',type=Path)
    p.add_argument('--v9',type=Path)
    p.add_argument('--tests',action='store_true',help='test zero, sparse, mixed and constant high coefficients')
    opts=p.parse_args()
    v9=opts.v9 or find_v9()
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        exe=work/'direct'
        subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-O3',here/'direct.cpp','-lgmpxx','-lgmp','-o',exe],check=True)
        def local(name,table):
            src=work/(name+'.txt')
            src.write_text(''.join(f'{i} {j} {k} {x}\n' for (i,j,k),x in sorted(table.items())))
            return src
        weights=v9/'weights.txt'
        original=local('expanded',expanded(v9))
        amount,mass=compare(exe,original,weights,True)
        lines=(v9/'triple/result.txt').read_text().splitlines()
        assert amount==3917366231 and set(mass)=={7,8}
        assert all(any(s.startswith(f'{r} labels') and s.endswith(' '+str(mass[r])) for s in lines) for r in mass)
        assert compare(exe,original,weights)[0]==3593115724
        for src in opts.files:compare(exe,src,weights)
        if opts.tests:
            assert compare(exe,local('zero',{}),weights)==(0,{})
            compare(exe,local('sparse',{(19,19,19):10**40,(7,3,0):99999}),weights)
            for name,func in [('mixed',lambda i,j,k:((i+21*j+441*k)*31123+4013)%106789),
                              ('high',lambda i,j,k:10**6)]:
                test=local(name,{(i,j,k):func(i,j,k) for k,j,i in bags(range(20),3)})
                result=compare(exe,test,weights)
                if name=='high':assert set(result[1])==set(range(4,9))

if __name__=='__main__':main()
