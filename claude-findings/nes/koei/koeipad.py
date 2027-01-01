"""Every script place of a Koei game that gets the buttons, and what is done with them.

  python koeipad.py "ROM start"
Prints the routines that ask for the buttons, then the callers of the small helpers among them (followed up to 3 levels), with the code around each call.
"""
import sys, re
from koeisysmap import Sys, BUTTONS
from koei import options

def main():
    p = options(__doc__); p.add_argument('rom', metavar='ROM', help='beginning of the file name'); opt = p.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    s = Sys(opt.rom).find().funcs(); R = s.R; call = f'call {s.call:04X}'; num = f'push {BUTTONS[s.group()]}'
    F = {f: list(R.func(f).items()) for f in R.starts}
    top = len(R.d) - 0x4000
    def cpu(f): return R.base(f) + (f & 0x1fff)
    def around(L, i, b, n): return ' ; '.join(x[1][1] for x in L[max(0, i - b):i]) + '  >>  ' + ' ; '.join(x[1][1] for x in L[i:i + n])
    hit = []
    for f, L in F.items():
        for i, (a, (n, t)) in enumerate(L):
            if t.startswith(call) and i and L[i - 1][1][1] == num:
                print(f'READ {R.show(a, "")} in {f:05X} ({cpu(f):04X}, {len(L)} instr): {around(L, i, 3, 12)}'); hit.append(f)
            elif t.startswith(call) and i and not re.match(r'push \d+$', L[i - 1][1][1]): print(f'?? number not fixed: {R.show(a, t)}: {around(L, i, 3, 2)}')
    seen = set(hit); todo = [f for f in dict.fromkeys(hit)]
    for level in range(3):
        new = []
        for h in todo:
            if len(F[h]) > 60: continue                     # a whole screen, not a helper
            for f, L in F.items():
                if h < top and f >> 14 != h >> 14: continue   # helpers of a bank are called from the same bank (far calls: see below)
                for i, (a, (n, t)) in enumerate(L):
                    if t.startswith(f'call {cpu(h):04X}'):
                        print(f'{"  " * level}CALLER of {cpu(h):04X}: {R.show(a, "")} in {f:05X} ({cpu(f):04X}, {len(L)}): {around(L, i, 2, 9)}')
                        if f not in seen: seen.add(f); new.append(f)
            for f, L in F.items():
                for i, (a, (n, t)) in enumerate(L):
                    if h < top and t == f'push ${cpu(h):04X}': print(f'  FAR? {cpu(h):04X}: {R.show(a, "")} {around(L, i, 1, 5)}')
        todo = new

if __name__ == '__main__': main()
