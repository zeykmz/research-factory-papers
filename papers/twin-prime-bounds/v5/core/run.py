"""Replay the two finite enclosures. All paths are local to this directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_text().strip()


def match(name, command):
    output = subprocess.check_output(command, cwd=ROOT, text=True,
        env=dict(os.environ, OMP_NUM_THREADS=os.getenv("OMP_NUM_THREADS", "2")))
    if output.strip() != read(name):
        raise ValueError('mismatch in ' + name)
    print('matched', name, flush=True)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run with assertions enabled')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--checks', action='store_true')
    cli.add_argument('--full', action='store_true')
    args = cli.parse_args()
    assert read('precision.cpp').replace('ERR=2000', 'ERR=11') == read('sharper.cpp')
    match('baseline.txt', [sys.executable, '-B', 'baseline.py'])
    b = int(read('baseline.txt').splitlines()[-2].split()[3])
    c = int(read('final.txt').split()[-1])
    assert (b,c) == (3050622034940289529,47149713539417684)
    assert read('final.txt').splitlines()[-1] == f'C 8000 2 {c}'
    delta = 3050622048093882176 + 47153536343122023 - b - c
    assert delta == 3835957296986
    print('B', b, 'C', c, 'decrease', delta, flush=True)
    if args.checks or args.full:
        match('certificate.txt', [sys.executable, '-B', 'certify.py', '--source', 'sharper.cpp'])
        with tempfile.TemporaryDirectory() as td:
            exe = Path(td)/'sharper'
            subprocess.run(['g++', '-O3', '-std=c++17', '-fopenmp', 'sharper.cpp', '-o', exe],
                           cwd=ROOT, check=True)
            match('coarse.txt', [exe, '1000', '1', '0'])
            if args.full:
                match('final.txt', [exe, '8000', '2', '0'])
    print('PASS')
