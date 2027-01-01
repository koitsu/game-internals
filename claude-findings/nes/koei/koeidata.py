"""Reads the data of Suikoden - Tenmei no Chikai (J): texts, kanji, portraits, people, regions, saved games.

  python koeidata.py text [all]      every text that a script gives to a print routine; `all` prints them, otherwise only the check
  python koeidata.py kanji           the kanji that the game has; also a picture of all: work/koei/kanji.png
  python koeidata.py faces           all ready-made portraits: work/koei/faces.png
  python koeidata.py people | regions
  python koeidata.py scenarios       the four starts of the game
  python koeidata.py save FILE       checks the saved game in a battery file (.sav)
The formats are explained in README-data.md.
"""
import sys, re, zlib, struct, os, collections
from koei import Rom, options, given
R = Rom('Suikoden'); D = R.d; CHR = R.chr
def bank(b, a): return ((b & 31) << 13) + (a & 0x1fff)   # PRG offset of address a in bank b ($E0-$FF)
def w(o): return D[o] | D[o + 1] << 8
KANJI = {D[o + 1] << 8 | D[o]: D[o + 2:o + 10] for o in range(bank(0xf1, 0xa004), bank(0xf1, 0xa004) + 4570, 10)}   # 457; one more entry (FDFC) is behind the end
def sj(c):
    try: return bytes([c >> 8, c & 255]).decode('shift_jis')
    except UnicodeDecodeError: return f'<{c:04X}>'
PRINT = {0xC223: 1, 0xC7B5: 2, 0xC687: 1, 0xCB82: 2, 0xCF36: 2, 0xCF56: 1, 0xCF8C: 2, 0xCF9A: 1}
def text(o):
    """(readable text, problems) of the text at PRG offset o"""
    t = ''; bad = []; kata = False
    while D[o]:
        c = D[o]; o += 1
        if c == 27:
            c = D[o]; o += 1
            if c == 0x3d: t += f'{{={D[o + 1] - 32},{D[o] - 32}}}'; o += 2
            elif chr(c) in 'CM': t += f'{{{chr(c)}{chr(D[o])}}}' if D[o] != 37 else '{%s%%}' % chr(c); o += D[o] != 37
            elif chr(c) in 'ER': t += f'{{{chr(c)}{D[o] - 32}}}' if D[o] != 37 else '{%s%%}' % chr(c); o += D[o] != 37
            elif chr(c) in 'HKTW*': t += '{%c}' % c; kata = c == 0x4b if c in b'HK' else kata
            else: bad.append(f'ESC {c:02X}')
        elif 0x80 <= c <= 0x9f or 0xe0 <= c <= 0xfc:
            k = c << 8 | D[o]; o += 1; t += sj(k)
            if k not in KANJI: bad.append(f'kanji {k:04X}')
        elif c == 10: t += '/'
        elif 32 <= c < 127: t += chr(c)
        elif 0xa0 <= c <= 0xdf: t += bytes([c]).decode('shift_jis')
        elif c < 32: t += f'<{c}>'   # no effect: the printers skip these bytes
        else: bad.append(f'{c:02X}')
    return t, bad
def texts():
    """{PRG offset: size} of the texts given to a print routine directly or through a list of addresses"""
    T = {}; lists = {}; other = 0
    for f in R.starts:
        L = [t for a, (n, t) in R.func(f).items()]
        def at(a): return len(D) - 0x4000 + (a - 0xc000) if a >= 0xc000 else (f & ~0x1fff) + a - R.base(f) if a >= 0x8000 else None
        for i, t in enumerate(L):
            m = re.match(r'call ([0-9A-F]{4})', t)
            if not m or int(m[1], 16) not in PRINT: continue
            z = PRINT[int(m[1], 16)]; q = re.match(r'push \$([0-9A-F]{4})$', L[i - 1]); o = at(int(q[1], 16)) if q else None
            if o is not None: T[o] = z
            elif L[i - 1] == 'push A' and L[i - 2] == 'A=[A]' and (q := re.match(r'B=\$([0-9A-F]{4})$', L[i - 4])) and at(int(q[1], 16)): lists[at(int(q[1], 16))] = (z, at)
            else: other += 1
    for l, (z, at) in lists.items():
        o = l; stop = min([x for x in list(T) + list(lists) if x > l] + [len(D)])
        while o < stop:
            p = at(w(o)) if w(o) >= 0x8000 else None
            if p is None or not l - 0x2000 < p < l + 0x2000: break
            T[p] = z; stop = min(stop, p if p > l else stop); o += 2
    return T, len(lists), other
# a usual set of NES colours
PAL = bytes.fromhex('666666002a881412a73b00a45c007e6e00406c0600561d003335000b4800005200004f0800404d000000000000000000'
 'adadad155fd94240ff7527fea01accb71e7bb53120994e006b6d003887000c9300008f32007c8d000000000000000000'
 'fffeff64b0ff9290ffc676fff36afffe6eccfe8170ea9e22bcbe0088d8005ce43045e08248cdde4f4f4f000000000000'
 'fffeffc0dfffd3d2ffe8c8fffbc2fffec4eafeccc5f7d8a5e4e594cfef96bdf4abb3f3ccb5ebf2b8b8b8000000000000')
def png(name, rows):
    """rows: lists of (r, g, b) bytes"""
    os.makedirs('work/koei', exist_ok=True); W = len(rows[0]) // 3
    ch = lambda t, b: struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b))
    open(name, 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', W, len(rows), 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(b''.join(b'\0' + bytes(r) for r in rows))) + ch(b'IEND', b''))
class Pic:
    def __init__(s, wt, ht): s.p = [bytearray(wt * 24) for _ in range(ht * 8)]
    def tile(s, x, y, tile, attr, colours):
        o = ((attr & 63) << 12) + tile * 16
        for r in range(8):
            for c in range(8):
                v = CHR[o + r] >> 7 - c & 1 | (CHR[o + r + 8] >> 7 - c & 1) << 1; q = colours[(attr >> 6) * 4 + v if v else 0] & 63
                s.p[y * 8 + r][(x * 8 + c) * 3:(x * 8 + c) * 3 + 3] = PAL[q * 3:q * 3 + 3]
def parts(n):
    """a portrait put together from 5 parts: kind (bits 10-12), upper two thirds (8-9), eyes, nose, mouth (6-7, 4-5, 2-3: small pieces), lower third (0-1)"""
    k = n >> 10 & 7; res = []
    small = [((3, 10), (3, 15), (3, 20)), ((3, 12), (3, 17), (2, 23)), ((3, 11), (1, 17), (1, 22)), ((3, 12), (2, 17), (2, 22)), ((3, 11), (1, 17), (1, 22))][k]
    for T in (0xbe10 + 80 * k, 0xbe38 + 80 * k):
        b = bytearray(30)
        for i, l, to in ((n >> 8 & 3, 20, 0), ((n & 3) + 4, 10, 20), ((n >> 6 & 3) + 8, *small[0]), ((n >> 4 & 3) + 12, *small[1]), ((n >> 2 & 3) + 16, *small[2])):
            o = bank(0xf4, w(bank(0xf0, T + 2 * i))); b[to:to + l] = D[o:o + l]
        res.append(bytes(b))
    o = bank(0xf4, 0xa5c4 + 8 * k); return *res, D[o:o + 8]
def face(n):
    """(30 tiles, 30 attributes, 8 colours) of ready-made portrait n (0-99)"""
    if n > 99: return parts(n)
    g = lambda t, k: (lambda o: D[o:o + k])(bank(0xf2, w(bank(0xf2, t + 2 * n)))); return g(0xb774, 30), g(0xb83c, 30), g(0xbc24, 8)
def person(n):
    r = D[bank(0xfb, 0x8004) + 25 * n:][:25]; z = r[:7].split(b'\0')[0]
    return ''.join(sj(z[i] << 8 | z[i + 1]) for i in range(0, len(z) - 1, 2)), r[7:17].split(b'\0')[0].decode('shift_jis', 'replace'), r[17] | r[18] << 8, r[19], r[20], tuple(r[21:24]), r[24]
def region(n): r = D[bank(0xfb, 0x98eb) + 21 * n:][:21]; return r[:5].split(b'\0')[0], r[5], r[6], r[7], r[8:12], r[12:20], r[20]
def summary(m, o):
    """year, month, sum and mark of a saved game or a start; m[o] = address $6004"""
    n = 0x17cf; return m[o + 0x11f0] | m[o + 0x11f1] << 8, m[o + 0x11f2], sum(m[o:o + n]) & 0xffff
def main():
    p = options(__doc__); sub = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    sub.add_parser('text', help='the texts').add_argument('all', nargs='?', choices=['all'], help='print them all, not only the check')
    for x in ('kanji', 'faces', 'people', 'regions', 'scenarios'): sub.add_parser(x)
    sub.add_parser('save', help='check a saved game').add_argument('file', metavar='FILE')
    opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8'); c = opt.command
    if c == 'text':
        T, l, other = texts(); bad = 0; code = collections.Counter()
        for o, z in sorted(T.items()):
            t, b = text(o); bad += bool(b); code.update(x[0] for x in re.findall(r'\{(.)', t))
            if z == 1 and any(ord(x) > 0x2fff and ord(x) < 0xff00 for x in t): b.append('kanji in small text')
            if opt.all or b: print(f'{o:05X} {z} {t}' + (f'   PROBLEM {b}' if b else ''))
        print(f'{len(T)} texts ({l} lists of addresses), {bad} with a problem; {other} print calls with a text that is calculated; codes used: {dict(code)}')
    elif c == 'kanji':
        K = list(KANJI.items()); P = Pic(64, (len(K) + 31) // 32 * 2); print(len(K), 'kanji, sorted:', K == sorted(K)); print(''.join(sj(k) for k, _ in K))
        for i, (k, q) in enumerate(K):
            for j in range(4): P.tile(i % 32 * 2 + j % 2, i // 32 * 2 + j // 2, q[2 * j], q[2 * j + 1], [15, 48, 48, 48] * 4)
        png('work/koei/kanji.png', P.p)
    elif c == 'faces':
        P = Pic(100, 30)
        for n in range(100):
            t, a, col = face(n)
            for i in range(30): P.tile(n % 20 * 5 + i % 5, n // 20 * 6 + i // 5, t[i], a[i], list(col) * 2)
        png('work/koei/faces.png', P.p); print('work/koei/faces.png')
        N = sorted({person(n)[2] for n in range(255)}); M = [n for n in N if n > 99]; print(f'{len([n for n in N if n < 100])} ready-made and {len(M)} composed portraits are used by the 255 people')
        P = Pic(100, (len(M) + 19) // 20 * 6)
        for j, n in enumerate(M):
            t, a, col = face(n)
            for i in range(30): P.tile(j % 20 * 5 + i % 5, j // 20 * 6 + i // 5, t[i], a[i], list(col) * 2)
        png('work/koei/faces2.png', P.p); print('work/koei/faces2.png')
    elif c == 'people':
        for n in range(255): print(n, *person(n))
    elif c == 'regions':
        for n in range(49): a = region(n); print(n, text(bank(0xfb, 0x98eb) + 21 * n)[0], f'castles {a[1]} at {a[2]},{a[3]}', a[4].hex(), 'neighbours', [x for x in a[5] if x != 255], a[6])
    elif c == 'scenarios':
        for b in range(0xf7, 0xfb): print(f'bank ${b:02X}: year %d month %d sum %04X' % summary(D, bank(b, 0xa004)))
    elif c == 'save':
        m = open(given(opt.file), 'rb').read(); found = 0
        for o in range(0, len(m), 0x2000):
            if m[o + 0x17d5:o + 0x17d9] == b'KOEI':
                y, mo, s = summary(m, o + 4); k = m[o + 0x17d3] | m[o + 0x17d4] << 8; found = 1; print(f'saved game at offset {o + 4:04X} of the file: year {y}, month {mo}, sum {s:04X}, noted {k:04X}:', 'good' if s == k else 'DAMAGED')
        if not found: print('no saved game (no mark KOEI)')
if __name__ == '__main__': main()
