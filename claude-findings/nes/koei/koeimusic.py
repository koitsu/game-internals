"""Music of Koei's MMC5 games: lists the songs and tracks, and checks that every track reads from start to end.

  python koeimusic.py "ROM start" [SONG]      all songs, one line each; with SONG (decimal) its four tracks in full
Needs the sound bank at 8K bank -4 ($FC) and -3 ($FD) of the ROM, as in Suikoden - Tenmei no Chikai (songs $8500, instruments $A700).
The format is explained in README-6502.md.
"""
import sys
from koei import Rom, options
NOTE = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def track(M, LEN, p, noise):
    """(list of texts, address after the end, frames, problem)"""
    T = []; last = None; fr = 0
    def dur(c, p):
        c &= 31
        return (LEN[c], p) if c else (M(p), p + 1)
    while True:
        if p >= 0xc000: return T, p, fr, 'runs out of the bank'
        c = M(p); p += 1
        if c == 0xff: T.append('END'); return T, p, fr, ''
        if c == 0xfe: T.append('FINE')
        elif c >= 0xf9 or c == 0xeb: T.append(f'nop{c:02X}')
        elif c >= 0xf5: T.append(f'ending{c - 0xf4}')
        elif c >= 0xee: T.append(f':|x{c - 0xec}')
        elif c == 0xed: T.append(':|')
        elif c == 0xec: T.append('|:')
        elif c == 0xea: T.append('TO_CODA')
        elif c == 0xe9: T.append('D.C.')
        elif c == 0xe8: T.append('D.S.')
        elif c == 0xe7: T.append('SEGNO')
        elif c == 0xe6: T.append(f'tail{M(p)}'); p += 1
        elif c == 0xe5: T.append(f'instr{M(p)}'); p += 1
        elif c >= 0xd5: T.append(f'vol{c - 0xe4}')
        elif noise and c < 0x40: T.append(f'drum{c}')
        elif 0x60 <= c < 0x80: n, p = dur(c, p); fr += n; T.append(f'rest:{n}')
        elif noise: n, p = dur(c, p); fr += n; T.append(f'hit:{n}')
        else:
            k = c & 127; name = NOTE[k % 12] + str(k // 12 + 2); bad = '' if 9 <= k <= 72 else '?'
            if c & 128:
                b = M(p); n, p = dur(b, p + 1); g = b >> 5; last = n
                T.append(f'{name}{bad}:{n}' + ('' if g == 0 else '~' if g == 7 else '.' if g == 6 else f'-{g}'))
            elif last is None: return T, p, fr, 'note without a length'
            else: n = last; T.append(name + bad)
            fr += n
def songs(R):
    o = len(R.d) - 0x8000; M = lambda a: R.d[o + a - 0x8000]; W = lambda a: M(a) | M(a + 1) << 8
    LEN = [0] + [M(0x83a3 + i) for i in range(31)]; p = 0x8500; n = 0
    while p < 0xa700 and 10 <= W(p) < 0x2000:
        yield n, p, [(p + W(p + 2 + 2 * i), track(M, LEN, p + W(p + 2 + 2 * i), i == 3)) for i in range(4)], p + W(p); p += W(p); n += 1
if __name__ == '__main__':
    p = options(__doc__); p.add_argument('rom', metavar='ROM', help='beginning of the file name'); p.add_argument('song', metavar='SONG', type=int, nargs='?', help='show this song in full'); opt = p.parse_args()
    sys.stdout.reconfigure(encoding='utf-8'); R = Rom(opt.rom); one = opt.song
    for n, p, T, e in songs(R):
        if one is None:
            gap = [T[i + 1][0] - T[i][1][1] for i in range(3)] + [e - T[3][1][1]]
            print(f'song {n} at {p:04X}-{e - 1:04X}: frames {[t[1][2] for t in T]} gaps {gap} {[t[1][3] for t in T if t[1][3]] or ""} odd notes {sum(x.count("?") for t in T for x in t[1][0])}')
        elif n == one:
            for i, (a, t) in enumerate(T): print(f'-- {["pulse 1", "pulse 2", "triangle", "noise"][i]} {a:04X}:', ' '.join(t[0]))
