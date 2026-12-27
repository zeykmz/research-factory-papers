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
            ('face/face32000.txt','34 34 3698 749186483','34 34 3698 749186484','verify.py'),
            ('brief/brief5000.log','5000 54990411284795996','5001 54990411284795996','account.py'),
            ('face/run.log','83 5927178','83 5927179','account.py'),
            ('cost/rows.txt','0 0 152857729','0 0 152857730','account.py'),
            ('prior/endpoint.txt','3157477696567040249','3157477696567040248','account.py'),
            ('short/g5.txt','11 10 5382','11 10 5383','account.py'),
            ('moment/grid4.txt','16 16 723326895','16 16 723326894','moment/verify.py'),
            ('prior/weights.txt','120 90836','120 90835','account.py')]:
        f=Path(wd,path)
        buf=f.read_text()
        assert buf.count(original)==1
        f.write_text(buf.replace(original,replace))
        p=subprocess.run([sys.executable,'-B',program],cwd=wd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        expected=b'AssertionError' if program!='verify.py' else b'ValueError: face/face32000.txt'
        assert p.returncode!=0 and expected in p.stderr, (path,p.stdout,p.stderr)
        f.write_text(buf)
        print('Tampering rejected',path,flush=True)
    print('Eight tampering controls fired',flush=True)
