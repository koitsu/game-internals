"""The shared script routines in the last two banks (16K) of a Koei game, and who calls them.

  python koeilib.py "ROM start"                 one line each: address, size, number of calls, most common arguments
  python koeilib.py "ROM start" ADDR [ADDR..]   those routines in full, on few lines (ADDR = CPU address, or FROM-TO)
"""
import sys, re, collections
from koei import Rom, options

def span(x):
    """ADDR or FROM-TO"""
    a, _, b = x.partition('-'); return int(a, 16), int(b or a, 16)
def main():
    p = options(__doc__); p.add_argument('rom', metavar='ROM', help='beginning of the file name'); p.add_argument('places', metavar='ADDR', type=span, nargs='*', help='CPU address, or FROM-TO')
    opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8'); R = Rom(opt.rom); top = len(R.d) - 0x4000
    cpu = lambda f: R.base(f) + (f & 0x1fff); F = {f: list(R.func(f).items()) for f in R.starts}; lib = [f for f in R.starts if f >= top]
    if opt.places:
        want = []
        for x, y in opt.places: want += [f for f in lib if x <= cpu(f) <= y]
        for f in want:
            T = {w for _, (n, t) in F[f] for w in re.findall(r'\b[0-9A-F]{4}\b', t)}
            print(f'## {cpu(f):04X} ({len(F[f])}, locals {65536 - R.w(f + 3) & 0xffff})')
            print(' ; '.join((f'[{cpu(a):04X}] ' if f'{cpu(a):04X}' in T else '') + t.replace(' args)', ')') for a, (n, t) in F[f]))
        return
    calls = collections.Counter(); args = collections.defaultdict(collections.Counter); inner = collections.Counter()
    for f, L in F.items():
        for i, (a, (n, t)) in enumerate(L):
            m = re.match(r'call ([0-9A-F]{4})(?: \((\d+) args\))?', t)
            if m:
                v = int(m[1], 16); k = int(m[2] or 0); calls[v] += 1; inner[v] += f >= top
                args[v][k] += 1
    for f in lib:
        v = cpu(f); hi = max([int(m) for _, (n, t) in F[f] for m in re.findall(r'\barg(\d+)\b', t)] + [0])
        print(f'{v:04X} {len(F[f]):4} instr, {calls[v]:4} calls ({inner[v]} from the library), args {dict(args[v])}, uses up to arg{hi}')
if __name__ == '__main__': main()
