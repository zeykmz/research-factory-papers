"""Audit the ordinate tables and the child costs of terminal.cpp."""
from pathlib import Path
import argparse,os,subprocess as sp,tempfile
here=Path(__file__).resolve().parent
def check(src,weight):
    if not __debug__:raise SystemExit('Enable assertions')
    header=src.read_text().split('int main(')[0]
    hook='    static I tab[12*mesh+1],small[12*mesh+1];'
    assert header.count(hook)==1
    # Only expose the two production arrays. The original prepare() runs unmodified.
    header=header.replace(hook,'').replace('void prepare(', 'I tab[2400001],small[2400001];\nvoid prepare(')
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        env={**os.environ,'TMPDIR':tmp,'OMP_NUM_THREADS':'1','OMP_THREAD_LIMIT':'1'}
        source=Path(tmp)/'control.cpp'
        source.write_text(header+(here/'control.cpp').read_text())
        exe=source.with_suffix('')
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O2','-fsanitize=undefined',
               '-fno-sanitize-recover=all',source,'-o',exe],env=env,check=True)
        sp.run([exe,weight],env=env,check=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=here.parent/'end'/'terminal.cpp')
    parser.add_argument('--weights',type=Path,default=here.parent.parent/'v9'/'weights.txt')
    a=parser.parse_args()
    check(a.source,a.weights)
