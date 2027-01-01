"""Do the routines of a Koei game decode from end to end? Lists every byte between two routines that the decoder did not reach.

  python koeigaps.py                     all Koei ROM images, one line each
  python koeigaps.py "ROM start" [N]     the gaps of one game (first N, default 60), as opcodes
Three checks: (1) overlap: an instruction that starts inside another one; (2) gap: bytes between the first and the last instruction of a routine that
were not reached; (3) out: a jump that leaves the routine. Bytes after the last instruction (data, 6502 code) are counted apart, as 'tail'.
"""
import sys
from koei import Rom, koei_roms, options

def check(R):
    gaps = []; over = []; out = []; unk = []; ins = 0; tail = 0
    for f in R.starts:
        L = R.func(f); ins += len(L); o = f + 5
        end = R.end(f)
        for a, (n, t) in L.items():
            if t.startswith('??'): unk.append((f, a))
            if a < o: over.append((f, a, o))
            elif a > o: gaps.append((f, o, a))
            o = max(o, a + n)
            for j in R.step(a)[2]:
                if j not in L: out.append((f, a, j))
        tail += end - o
    return ins, gaps, over, out, unk, tail

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    p = options(__doc__); p.add_argument('rom', metavar='ROM', nargs='?', help='beginning of the file name; default: all, one line each'); p.add_argument('n', metavar='N', type=int, nargs='?', default=60, help='how many gaps (60)'); opt = p.parse_args()
    if opt.rom is None:
        for n in koei_roms():
            R = Rom(n); ins, g, v, o, u, t = check(R)
            print(f'{n[:62]:62} {len(R.starts):5} routines {ins:6} instr, gaps {len(g)} ({sum(b - a for _, a, b in g)} bytes), overlaps {len(v)}, out {len(o)}, unknown {len(u)}, tail {t}')
    else:
        R = Rom(opt.rom); ins, g, v, o, u, t = check(R); N = opt.n
        for f, a, b in g[:N]:
            T = []; x = a
            while x < b: n, s, _ = R.step(x); T.append(s); x += n
            print(f'gap in {f:05X}: {a:05X}-{b - 1:05X} {R.d[a:b][:16].hex(" ")}  = {" ; ".join(T[:6])}{"" if x == b else "  (does not end at the next instruction)"}')
        for f, a, e in v[:N]: print(f'overlap in {f:05X}: {a:05X} is inside the instruction that ends at {e:05X}')
        for f, a, j in o[:N]: print(f'out of {f:05X}: {R.show(a, R.step(a)[1])}')
