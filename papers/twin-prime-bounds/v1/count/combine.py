"""Print and verify final rational arithmetic from the certificate logs."""
from pathlib import Path
from fractions import Fraction
import re

HERE = Path(__file__).resolve().parent
unit = 10**18
old = 3_050_858_120_987_723_632 + 48_138_875_899_514_345
old += 10_000_000_000_000 + 96_948_235_740_000_000
assert old == 3_195_955_232_627_237_977

def load_gain(tag, ordinal, grid):
    line = (HERE / ('gain' + tag + '.out')).read_text().strip()
    pat = rf'N = {grid}, {ordinal} gain x 1e18 >= ([0-9]+)'
    match = re.fullmatch(pat, line)
    assert match, line
    return int(match.group(1))

def decimal(num):
    assert num > 0
    return f'{num // unit}.{num % unit:018d}'


gs4, gs5, saving = map(int,re.fullmatch(
    r'N = 400, switch gains x 1e18 >= ([0-9]+) \+ ([0-9]+) = ([0-9]+)',
    (HERE/'switch_gain.out').read_text().strip()).groups())
assert gs4+gs5 == saving
sw_old=96_948_235_740_000_000
assumed=Fraction('3.237328')
sw_alt=Fraction(sw_old*3,10)*assumed
assert sw_alt.denominator == 1
alternative_saving=sw_old-int(sw_alt)
assert 0<saving<alternative_saving
print(f'switched saving >= {decimal(saving)}')
print(f'alternative under [B] >= {decimal(alternative_saving)}')
for tag4,n4,tag5,n5 in [('4',2400,'5',1200),('4b',3200,'5',1200),('4b',3200,'5b',1600)]:
    g4 = load_gain(tag4,'fourth',n4)
    g5 = load_gain(tag5,'fifth',n5)
    combined = old-g4-g5
    assert 0<g4+g5<49*10**15
    print(f'grids {n4} and {n5}')
    print(f'fourth + fifth gains >= {decimal(g4+g5)}')
    print(f'upper before switched improvement <= {decimal(combined)}')
    print(f'upper with elementary switched improvement <= {decimal(combined-saving)}')
    assert Fraction(combined-saving,unit)<Fraction('3.176883')
    print(f'margin vs 3.176883 >= {decimal(3_176_883*10**12-combined+saving)}')
    print(f'alternative upper under [B] <= {decimal(combined-alternative_saving)}')
