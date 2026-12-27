"""Rebuild the weighted switch, test the v4 result and optionally evaluate a new weight."""
from argparse import ArgumentParser
from hashlib import sha256
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
TABLE_HASH = 'f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'
EXPECTED = (
    b'base savings 33141715427294781 upper cap 3232508270266 columns 840\n'
    b'4 1247838 222482551453952 354437874638098\n'
    b'5 6538694 27516719991866 37120488783142\n'
)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def execute(*args):
    return run(args, check=True, stdout=-1).stdout


def build(src, dest):
    run(['g++', '-std=c++17', '-O3', '-fopenmp', '-Wall', '-Wextra',
         src, '-o', dest], check=True)
    return dest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('v4', type=Path, help='directory containing v4/switch sources and logs')
    parser.add_argument('--table', type=Path, help='reuse a local v4 production table')
    parser.add_argument('--weights', type=Path)
    parser.add_argument('--expected', type=Path, help='expected output for the supplied weight')
    parser.add_argument('--scale', action='store_true', help='also test an equivalent weight of denominator 99995')
    parser.add_argument('--original', action='store_true', help='also rerun the unmodified v4 program')
    args = parser.parse_args()
    if args.expected and not args.weights:
        parser.error('--expected requires --weights')
    os.environ.setdefault('OMP_NUM_THREADS', '2')
    base = args.v4
    require((base / 'result.log').read_bytes() == EXPECTED, 'unexpected v4 control')
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        table = args.table
        if table is None:
            table = tmp / 'table'
            slots = build(base / 'slots.cpp', tmp / 'slots')
            require(execute(slots, '4000', table) == (base / 'slots4.log').read_bytes(),
                    'production table log')
        else:
            require(sys.byteorder == 'little', 'reuse only on a little-endian machine')
        if sys.byteorder == 'little':
            require(sha256(table.read_bytes()).hexdigest() == TABLE_HASH, 'production table SHA-256')
        if args.original:
            old = build(base / 'average.cpp', tmp / 'original')
            require(execute(old, table, base) == EXPECTED, 'original v4 result')
        average = build(HERE / 'average.cpp', tmp / 'average')
        control = HERE / 'control.txt'
        require(execute(average, table, base, control) == EXPECTED, 'v4 control failed')
        print('Matched v4 on 7786532 cells', file=sys.stderr, flush=True)
        if args.scale:
            scale = 14285
            lines = control.read_text().splitlines()
            scaled = tmp / 'scaled.txt'
            with scaled.open('w') as out:
                print(int(lines[0])*scale, file=out)
                for line in lines[1:]:
                    a, w = map(int, line.split())
                    print(a, w*scale, file=out)
            require(execute(average, table, base, scaled) == EXPECTED, 'rescaled v4 control failed')
            print('Matched v4 at denominator 99995', file=sys.stderr, flush=True)
        if args.weights:
            result = execute(average, table, base, args.weights)
            if args.weights.read_text().split()[:2]==["100000","120"]:
                other=build(HERE / "independent_switch.cpp", tmp / "independent")
                require(execute(other, table, base, args.weights)==result,"independent switched credits")
                print("Independent v8 credit calculation matched",file=sys.stderr,flush=True)
            if args.expected:
                require(result == args.expected.read_bytes(), 'weighted result mismatch')
            sys.stdout.buffer.write(result)


if __name__ == '__main__':
    main()
