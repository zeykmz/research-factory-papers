"""Assemble the two component kernels with the independent enumeration."""
from argparse import ArgumentParser
from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parents[1]
p=ArgumentParser(description=__doc__)
p.add_argument('--v8',type=Path,default=base/'v8/switch')
p.add_argument('--v13',type=Path,default=base/'v13/switch')
p.add_argument('--v17',type=Path,default=base/'v17/prices')
p.add_argument('--v18',type=Path,default=base/'v18/mixedcheck')
p.add_argument('--output',type=Path,default=here/'fused.cpp')
args=p.parse_args()
def prefix(path,stop):
    s=path.read_text()
    if stop not in s:raise ValueError(str(path))
    return s.split(stop,1)[0]
average=prefix(args.v8/'average.cpp','int main(')
sec=(args.v13/'secondary.hpp').read_text().replace('#include "integral.hpp"',(args.v13/'integral.hpp').read_text())
mix=prefix(args.v18/'mixed.cpp','struct Totals').split('#include "secondary.hpp"',1)[1]
tail=prefix(args.v17/'reference.cpp','template<int R,bool Relaxed>')
tail='\n'.join(s for s in tail.splitlines() if not s.startswith('#include'))
component=(here/'combine.hpp').read_text()
parts=['''// Fifth and fourth section fusion. The included components are from
// v8/switch/average.cpp, v13/switch/secondary.hpp and integral.hpp,
// v18/mixedcheck/mixed.cpp and v17/prices/reference.cpp.
// The active entry point and the independent traversal are in the final block.
#include <cstdio>
#include <cstdlib>
#include <limits>
''',average,sec,mix,'namespace tail {',tail,'}',component]
args.output.write_text('\n'.join(parts))
