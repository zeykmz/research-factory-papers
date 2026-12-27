"""Test eight known alterations in a temporary copy of an extracted archive."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys
root=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Enable assertions')
if not (root/'prior').is_dir():raise SystemExit('Extract reproduction.zip and run from the extracted directory.')
with tempfile.TemporaryDirectory() as temp:
    wd=Path(temp)/'test'
    shutil.copytree(root,wd)
    subprocess.run([sys.executable,'-B','verify.py','--prior'],cwd=wd,check=True,stdout=subprocess.PIPE)
    for path,original,replace,program in [
            ('coefficients.txt','0 0 0 64656','0 0 0 64655','verify.py'),
            ('multipliers.txt','0 0 0 1995995','0 0 0 0','dual.py'),
            ('multipliers.txt','0 0 0 1995995','0 0 0 1000000000000000000000000','audit/verify.py'),
            ('integral/fine.txt','108727161048917473','208727161048917473','dual.py'),
            ('mass/ratio.txt','charge 525458586698','charge 525458586697','account.py'),
            ('prior/endpoint.txt','3157467306812154816','3157467306812154815','account.py'),
            ('prior/prior/triple/result.txt','31346427829518','31346427829519','account.py'),
            ('secant/s60000.txt','0 0 0 37820 108726961460','0 0 0 37820 10872696146000','account.py')]:
        f=Path(wd,path)
        buf=f.read_text()
        assert buf.count(original)==1
        f.write_text(buf.replace(original,replace))
        p=subprocess.run([sys.executable,'-B',program],cwd=wd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        expected=b'AssertionError' if program!='verify.py' else b'ValueError: coefficients.txt'
        assert p.returncode!=0 and expected in p.stderr, (path,p.stdout,p.stderr)
        f.write_text(buf)
        print('Tampering rejected',path,flush=True)
    print('Eight tampering controls fired',flush=True)
