"""Reads the data of every Koei game: texts, kanji, pictures, records, saved games. For Suikoden koeidata.py knows more.

  python koeiformats.py texts [ROM ...] [-v]        every text that scripts hand to a print routine; -v prints them, otherwise only the check
  python koeiformats.py records [ROM ...] [-v]      tables of names in the ROM: people, regions, countries; -v prints every record: name and the other bytes
  python koeiformats.py faces [ROM ...]             draws the portraits: work/koei/faces-XX.png (the routines of the game draw them, run by koeirun.py)
  python koeiformats.py save ROM FILE               is there a good saved game in this file (.sav: the cartridge RAM)?
README-data.md explains the formats.
"""
import sys, re, os, json, collections
from koei import Rom, rom_file, koei_roms, options, given
import koeinames
from koeinames import GAMES

# the kanji lists: PRG offset and number of kanji. 10 bytes each: Shift-JIS code (low byte first), 4 x tile and picture bank
KANJI = {'SU': (0x22004, 457), 'BK': (0x22004, 457), 'RB': (0x273C6, 0), 'GF': (0x273C6, 0), 'BF': (0x60004, 0), 'GH': (0x74004, 0), 'S2': (0x2A004, 0), 'SG': (0x2EDBE, 0), 'IS': (0x2A004, 0)}
CODES = {k: 'HKW' if k == 'GK' else 'W' if k == 'GU' else '' if k in 'S1 R1 TM ZB NA'.split() else '=RECKHTWM*' if k in ('SU', 'BK') else '=RECKHW' if k in ('S2', 'R2') else '=RECKHTW*' + {'RB': 'F', 'GF': 'FD', 'BF': 'FI', 'GH': 'FI'}.get(k, '') for k in GAMES}

# printers that take a text at $A000 or higher from a data bank: PRG offset of the routine, bank
FROM = {'DJ': (0x7d56b, 0xfa), 'UW': (0x7d56b, 0xfa)}

# tables of names: (what, PRG offset, size of a record, place of the name, number of records). Without a number: until a name is no text. Many tables follow each other without a gap
RECORDS = {
    'SU': [('people', 0x36004, 25, 0, 255), ('regions', 0x378eb, 21, 0, 49)], 'BK': [('people', 0x36004, 24, 0, 255), ('regions', 0x377ec, 27, 0, 49)],
    'RB': [('people', 0x26004, 14, 0), ('regions', 0x26392, 21, 7, 29), ('troops', 0x265fa, 18, 0, 23), ('families', 0x26798, 11, 0)], 'BF': [('people 1', 0x42004, 20, 0), ('people 2', 0x44004, 20, 0), ('regions', 0x416ac, 13, 4, 48)],
    'GH': [('wives', 0x70004, 17, 0), ('countries', 0x3e8ce, 17, 0)], 'DJ': [('ports', 0x752d4, 19, 0)], 'UW': [('ports', 0x74fd8, 19, 0)],
    'EJ': [('countries', 0x34004, 9, 0, 15), ('towns', 0x3408b, 31, 0, 46), ('people', 0x3461d, 16, 0)], 'EU': [('countries', 0x34004, 10, 0, 15), ('towns', 0x3409a, 32, 0, 46), ('people', 0x3465a, 17, 0)], 'S2': [('people', 0x34004, 15, 0)],
    'SG': [('people 1', 0x30004, 22, 0), ('people 2', 0x32004, 22, 0), ('regions', 0x2e004, 30, 0)], 'N2': [('people 1', 0x30004, 30, 0), ('people 2', 0x32004, 30, 0), ('regions', 0x2e004, 30, 0)],
    'IS': [('family names', 0x2f166, 7, 0), ('first names', 0x30328, 10, 0)], 'GK': [('countries', 0x1c004, 17, 4), ('rulers', 0x1c1db, 32, 0)], 'GU': [('countries', 0x1c004, 17, 4)],
    'S1': [('people', 0x3a304, 15, 0), ('provinces', 0x3b530, 12, 0)], 'R1': [('people', 0x3a304, 13, 0), ('provinces', 0x3b330, 10, 0)],
    'ZB': [('lords, 50 fiefs', 0xd7ab, 9, 0, 53), ('fiefs, 50', 0xd988, 10, 0), ('lords, 17 fiefs', 0xf7ab, 9, 0), ('fiefs, 17', 0xf988, 10, 0)]}
RECORDS.update(GF=RECORDS['RB'], NA=RECORDS['ZB'])
# saved games: (bank of cartridge RAM, place of the 16-bit sum, place of the mark, mark, the sum is from, to, without)
_s = lambda bank, last, sig=b'KOEI\0': (bank, last - 6, last - 4, sig, 0x6004, last - 6, None); _k = lambda a: (1, a, a + 2, b'KOEI', 0x6001, a, 0x7000)
SAVES = {'SU': [_s(1, 0x77d2)], 'BK': [_s(1, 0x77d2)], 'SG': [_s(1, 0x78d1)], 'N2': [_s(1, 0x78d1)], 'EJ': [_s(1, 0x7683, b'KOEI')], 'EU': [_s(1, 0x7685, b'KOEI')], 'S2': [_s(3, 0x7859), _s(2, 0x7dac)], 'R2': [_s(3, 0x7858), _s(2, 0x7dac)],
         'GH': [(b, 0x7744, 0x7742, b'\xef\x0d', 0x6004, 0x7744, None) for b in (1, 2)], 'GK': [_k(0x7fab)], 'GU': [_k(0x7f09)], 'S1': [_k(0x7fcc)], 'R1': [_k(0x7fcc)], 'ZB': [_k(0x7feb)], 'NA': [_k(0x7feb)],
         'TM': [(0, None, 0x7004, b'KOEI', 0, 0, None)],
         'RB': [(0, None, 0x7765, b'KOEI', 0, 0, None), (0, None, 0x7f65, b'KOEI', 0, 0, None)], 'DJ': [(1, None, 0x7060, b'K', 0, 0, None)], 'UW': [(1, None, 0x7060, b'K', 0, 0, None)], 'IS': [(1, None, 0x7a3a, b'K', 0, 0, None)], 'BF': [(0, None, 0x7d5d, b'k', 0, 0, None)]}
SAVES['GF'] = SAVES['RB']
def check_save(m, spec):
    """(is the mark there, is the sum right; None = this game has no sum) for the 8K of the bank"""
    bank, su, mark, sig, a, b, skip = spec; at = lambda x: x & 0x1fff
    return m[at(mark):at(mark) + len(sig)] == sig, None if su is None else sum(m[at(x)] for x in range(a, b) if x != skip) & 0xffff == m[at(su)] | m[at(su) + 1] << 8
# portraits: PRG offset of the routine, the arguments for number n, how many, and what is written to memory first: f(n) -> (address, bytes)
_f = lambda n: (4, 14, n)
FACES = {'RB': (0x3db3b, lambda n: (4, 14, 0x60ad + 10 * n), 64), 'GF': (0x3dbac, lambda n: (4, 14, 0x60ad + 10 * n), 64), 'S2': (0x24e, lambda n: _f(n + 1), 228), 'SG': (0x3cf92, lambda n: (4, 14, int(n < 65)), 90, lambda n: (0x78db, [n, 0])), 'BF': (0x74174, _f, 72),
         'GH': (0x60660, _f, 80), 'IS': (0x496, _f, 87), 'EJ': (0x1f6, _f, 93), 'DJ': (0x46049, lambda n: (), 46, lambda n: (0x738a, [4, 14, n, 0])), 'GK': (0x28003, lambda n: (n, 0), 83), 'GU': (0x28003, lambda n: (n, 0), 61), 'ZB': (0x3e73b, lambda n: (2, 3), 17, lambda n: (0x6f5b, [n + 53, 0])), 'NA': (0x3e76f, lambda n: (2, 3), 17, lambda n: (0x6f5b, [n + 53, 0]))}
FACES.update(R2=FACES['S2'], N2=FACES['SG'], EU=FACES['EJ'], UW=FACES['DJ'])
def png(name, W, H, px):
    import zlib, struct
    c = lambda t, b: struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b)); raw = b''.join(b'\0' + bytes(px[y * W:(y + 1) * W]) for y in range(H))
    with open(name, 'wb') as f: f.write(b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + c(b'IDAT', zlib.compress(raw, 9)) + c(b'IEND', b''))
def faces(k, per=20):
    """draws all portraits of a game in four greys; the answer is their number"""
    from koeirun import Cpu, Endless
    f, arg, n, *pre = FACES[k]; c = Cpu(GAMES[k]); L = []
    for i in range(n):
        if pre: a, b = pre[0](i); c.put(a, b)
        c.log.clear(); c.vram = bytearray(0x4000)
        try: c.call(f, *arg(i))
        except Endless: break
        if c.mmc1:
            d = [q for q in c.log if q[0] == 20]; w = 5
            if d: T = [bytes(c.vram[0x1000 + 16 * t:0x1010 + 16 * t]) for t in d[-1][2][0]]; w = d[-1][1][3] - d[-1][1][1] + 1
            else: v = min(q[1][2] for q in c.log if q[0] == 1); T = [bytes(c.vram[v + 16 * j:v + 16 * j + 16]) for j in range(30)]
        else:
            q = [q for q in c.log if q[0] in (8, 9) and q[2]][-1]; w = q[1][2]; T = [bytes(c.R.chr[(t | (a & 63) << 8) * 16 % len(c.R.chr):][:16]) for t, a in zip(*q[2])]
        L.append((w, T))
    w = L[0][0] * 8 + 2; h = len(L[0][1]) // L[0][0] * 8 + 2; W = per * w; H = -(-len(L) // per) * h; px = bytearray(W * H)
    for i, (z, T) in enumerate(L):
        for j, t in enumerate(T):
            for r in range(8):
                for x in range(8): px[(i // per * h + j // z * 8 + r) * W + i % per * w + j % z * 8 + x] = (t[r] >> 7 - x & 1 | (t[r + 8] >> 7 - x & 1) << 1) * 85
    os.makedirs('work/koei', exist_ok=True); png(f'work/koei/faces-{k}.png', W, H, px); return len(L)
class Game:
    """one game with the names of its routines; text(o) reads a text, texts() finds them"""
    def __init__(s, k):
        s.k = k; s.R = R = Rom(GAMES[k]); s.d = R.d; s.top = len(R.d) - 0x4000; s.st = set(R.starts)
        s.N = {n: o for o, n in koeinames.load(R.file).items()}
        s.kanji = {}
        if k in KANJI:
            o, n = KANJI[k]; p = -1
            while (v := R.w(o)) > p and v != 0xfdfc and (0x81 <= v >> 8 <= 0xfc): s.kanji[v] = R.d[o + 2:o + 10]; p = v; o += 10
    def at(s, f, a):
        """PRG offset of address a, seen from the routine at f"""
        if a >= 0xc000: return s.top + a - 0xc000
        return s.R.off(f, a) if a >= 0x8000 and (a & 0xe000) - s.R.base(f) in (0, 0x2000, -0x2000) else None
    def calls(s, f):
        """[(target, [arg1, arg2 ...])] of a routine. An argument: ('c', number), ('arg', n), ('list', address), ('any', [numbers]) or None"""
        L = [t for _, (n, t) in sorted(s.R.func(f).items())]; S = []; out = []
        for i, t in enumerate(L):
            if t.startswith('push '):
                x = t[5:]; v = None
                if m := re.fullmatch(r'\$([0-9A-F]{4})', x): v = ('c', int(m[1], 16))
                elif re.fullmatch(r'-?\d+', x): v = ('c', int(x) & 0xffff)
                elif m := re.fullmatch(r'arg(\d+)', x): v = ('arg', int(m[1]))
                elif x == 'A':
                    if L[i - 1] == 'A=[A]' and (q := [m for y in L[max(0, i - 5):i - 1] if (m := re.fullmatch(r'[AB]\+?=\$([0-9A-F]{4})', y))]): v = ('list', int(q[-1][1], 16))
                    elif q := [int(m[1], 16) for y in L[max(0, i - 7):i] if (m := re.fullmatch(r'A=\$([0-9A-F]{4})', y))]: v = ('any', q)
                S.append(v)
            elif m := re.match(r'call ([0-9A-F]{4})(?: \((\d+) args\))?$', t):
                n = int(m[2] or 0); a = S[len(S) - n:][::-1] if n and len(S) >= n else [None] * n; S = S[:len(S) - n] if n else S; v = int(m[1], 16)
                out.append((v if v < 0x8000 else s.at(f, v), a))
            elif m := re.match(r'call \[A\] clean (\d+)', t): S = S[:max(0, len(S) - int(m[1]) // 2)]
            elif t.startswith('jmp') and len(S) > 12: S = S[-12:]
        return out
    def far(s, f, a):
        """the routine in another bank that a call of far_call means, and its arguments"""
        v = [x[1] if x and x[0] == 'c' else None for x in a[:3]] + [None] * 3; n = 3 if s.k in ('SU', 'BK') else 2
        for b, p in ((v[0], v[1]), (v[1], v[2])):
            if None not in (b, p) and 0x8000 <= p < 0xc000:
                o = ((b << 13) + (p & 0x1fff)) % len(s.d) if b >= 0x80 else (b << 14) + (p & 0x3fff)
                if o in s.st: return o, a[3 if b is v[1] and b is not v[0] else 2:]
        return None, []
    def texts(s):
        """({PRG offset: 1 or 2 (row of tiles)}, number of lists, number of print calls with a computed address, {routine: {number of the argument that is a text}})"""
        P = collections.defaultdict(dict)
        for n, z in (('print', 1), ('print_kanji', 2), ('print_mode', 0), ('printf', 1), ('printf_kanji', 2)):
            if n in s.N: P[s.N[n]][1] = z
        if 'message_by' in s.N: P[s.N['message_by']][1] = 2
        if s.k not in ('GK', 'GU', 'ZB', 'NA') and 'format' in s.N: P[s.N['format']][1] = 0
        C = {f: s.calls(f) for f in s.R.starts}; fc = s.N.get('far_call')
        for f in C: C[f] = [(s.far(f, a) + (True,)) if fc is not None and t == fc else (t, a, False) for t, a in C[f]]
        while True:                                                          # which arguments of which routines go to a printer
            new = 0
            for f, L in C.items():
                for t, a, x in L:
                    for i, z in list(P.get(t, {}).items()):
                        if i <= len(a) and a[i - 1] and a[i - 1][0] == 'arg':
                            if z == 0 and t == s.N.get('print_mode'): z = a[1][1] + 1 if a[1] and a[1][0] == 'c' else 0
                            if a[i - 1][1] not in P[f]: P[f][a[i - 1][1]] = z; new = 1
            if not new: break
        T = {}; lists = {}; other = 0; w = FROM.get(s.k, (0, 0))
        for f, L in C.items():
            for t, a, x in L:
                for i, z in P.get(t, {}).items():
                    v = a[i - 1] if i <= len(a) else None
                    if z == 0 and t == s.N.get('print_mode') and a[1] and a[1][0] == 'c': z = a[1][1] + 1
                    if v and v[0] == 'arg': continue
                    ok = bool(v) and v[0] == 'c' and v[1] < 0x8000           # nothing, or a text in RAM
                    for p in [v[1]] if v and v[0] in ('c', 'list') else v[1] if v else []:
                        o = (w[1] << 13) + (p & 0x1fff) & len(s.d) - 1 if t == w[0] and 0xa000 <= p < 0xc000 else s.at(f, p) if not x or p >= 0xc000 else None
                        if o is None or o >= len(s.d): continue
                        ok = True
                        if v[0] == 'list': lists[o] = (z, f)
                        else: T[o] = z
                    other += not ok
        for l, (z, f) in lists.items():
            o = l; stop = min([x for x in list(T) + list(lists) + s.R.starts if x > l] + [len(s.d)])
            while o < stop:
                p = s.at(f, s.R.w(o))
                if p is None or not l - 0x4000 < p < l + 0x4000 or p >= len(s.d): break
                b = s.text(p)[1]
                if any(not x.startswith('ESC') for x in b) and not all(x.startswith('kanji 8') for x in b): break
                T[p] = z; stop = min(stop, p if p > l else stop); o += 2
        return T, len(lists), other, P
    def text(s, o):
        """(readable text, problems, end)"""
        D = s.d; t = ''; bad = []; codes = CODES[s.k]; a = o
        while o < len(D) and D[o] and o - a < 1200:
            c = D[o]; o += 1
            if c == 27 and codes:
                c = chr(D[o]); o += 1
                if c not in codes and not (ord(c) >= 0xe0 and '=' in codes): bad.append(f'ESC {c!r}')
                n = 0 if s.k in ('GK', 'GU') else {'=': 2, 'C': 1, 'M': 1, 'E': 1, 'R': 1}.get(c, 0)
                if c == '=': t += f'{{={D[o + 1] - 32},{D[o] - 32}}}'
                elif n: t += f'{{{c}{D[o] - (48 if c in "CM" else 32)}}}' if D[o] != 37 else '{%s%%}' % c; n = D[o] != 37
                elif ord(c) >= 0xe0: t += '{%02X}' % ord(c)                   # the tile of that number
                else: t += '{' + c + '}'
                o += n
            elif s.kanji and (0x80 <= c <= 0x9f or 0xe0 <= c <= 0xfc):
                v = c << 8 | D[o]; o += 1
                try: t += bytes([c, v & 255]).decode('cp932')
                except UnicodeDecodeError: t += f'<{v:04X}>'
                if v not in s.kanji: bad.append(f'kanji {v:04X}')
            elif c == 10: t += '/'
            elif 32 <= c < 127: t += chr(c)
            elif c == 0xa0: t += ' '
            elif 0xa0 < c <= 0xdf: t += bytes([c]).decode('shift_jis')
            elif c < 32: t += f'<{c}>'
            else: t += f'[{c:02X}]'; bad.append(f'{c:02X}')
        return t, bad, o
    def rest(s, found):
        """texts between the routines that texts() did not find: [(PRG offset, text)]"""
        seen = bytearray(len(s.d)); out = []
        for f in s.R.starts:
            for o, (n, t) in s.R.func(f).items(): o = (o & 0x1fff) + (f & ~0x1fff) if o >= len(s.d) else o; seen[o:o + n] = b'\1' * n
        for o in found: e = s.text(o)[2]; seen[o:e + 1] = b'\1' * (e + 1 - o)
        for m in re.finditer(rb'[^\0]{4,400}(?=\0)', bytes(s.d)):            # every stretch of bytes is read once, from its first free byte
            o = m.start()
            while o < m.end() and seen[o]: o += 1
            if m.end() - o < 4 or any(seen[o:m.end()]): continue
            t, b, e = s.text(o)
            if not b and sum(x.isalpha() or x == ' ' for x in t) > .8 * len(t) and not re.search(r'<\d', t) and len(set(t)) > 3: out.append((o, t))
        return out
def readable(b):
    """Shift-JIS with half-width kana and the kanji that Koei added ($EB9F and higher)"""
    o = ''; i = 0
    while i < len(b):
        c = b[i]
        if (0x81 <= c <= 0x9f or 0xe0 <= c <= 0xea) and i + 1 < len(b) and b[i + 1] >= 0x40:
            try: o += b[i:i + 2].decode('cp932')
            except UnicodeDecodeError: return ''
            i += 2
        elif c == 0xeb and i + 1 < len(b) and b[i + 1] >= 0x9f: o += f'<{c:02X}{b[i + 1]:02X}>'; i += 2
        elif c == 27 and i + 1 < len(b): i += 2
        elif 32 <= c < 127 or 0xa1 <= c <= 0xdf: o += bytes([c]).decode('cp932'); i += 1
        else: return ''
    return o if any(x.isalnum() or x == '<' for x in o) else ''
def records(g, o, size, at, n=999):
    """[(name, the record)]"""
    L = []
    while len(L) < n and o + size <= len(g.d) and (t := readable(bytes(g.d[o + at:o + size]).split(b'\0')[0])): L.append((t, bytes(g.d[o:o + size]))); o += size
    return L
def main():
    p = options(__doc__); sub = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    q = sub.add_parser('texts', help='the texts'); q.add_argument('roms', nargs='*', metavar='ROM', help='two letters or the beginning of the file name'); q.add_argument('-v', action='store_true', help='print them'); q.add_argument('--rest', action='store_true', help='also look for texts that no print call names')
    for n, h in (('records', 'tables of names'), ('faces', 'draws the portraits')): q = sub.add_parser(n, help=h); q.add_argument('roms', nargs='*', metavar='ROM'); q.add_argument('-v', action='store_true', help='print everything')
    q = sub.add_parser('save', help='checks a saved game'); q.add_argument('rom', metavar='ROM'); q.add_argument('file', metavar='FILE')
    opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
    if opt.command == 'save':
        m = open(given(opt.file), 'rb').read()
        for s in SAVES[opt.rom]:
            o = s[0] * 8192 if len(m) >= (s[0] + 1) * 8192 else 0; a, b = check_save(m[o:o + 8192], s); print(f'bank {s[0]}, mark at ${s[2]:04X}: ' + ('nothing saved' if not a else 'saved, this game has no sum' if b is None else 'good' if b else 'DAMAGED, the sum is wrong'))
        return
    for k in GAMES:
        if opt.roms and not any(x == k or GAMES[k].startswith(x) for x in opt.roms): continue
        if opt.command == 'faces':
            if k in FACES: print(f'{k}: {faces(k)} portraits in work/koei/faces-{k}.png', flush=True)
            continue
        g = Game(k)
        if opt.command == 'records':
            for what, o, size, at, *n in RECORDS.get(k, []):
                L = records(g, o, size, at, *n); print(f'{k} {what}: {len(L)} records of {size} bytes from {o:05X}, {L[0][0]} ... {L[-1][0]}' if L else f'{k} {what}: none', flush=True)
                if opt.v: print(*[f'   {n:16} {b.hex()}' for n, b in L], sep='\n')
            continue
        T, l, other, P = g.texts(); code = collections.Counter(); bad = collections.Counter(); nb = 0
        for o, z in sorted(T.items()):
            t, b, e = g.text(o); nb += bool(b); bad.update(b); code.update(x[0] for x in re.findall(r'\{(.)', t))
            if opt.v: print(f'{o:05X} {z} {t}' + (f'   PROBLEM {b}' if b else ''))
        print(f'{k}: {len(T)} texts ({l} lists), {nb} with a problem {dict(bad.most_common(6))}; {other} not followed; codes {dict(code)}; {len(g.kanji)} kanji; {len(P)} routines take a text', flush=True)
        if opt.rest: r = g.rest(T); print(f'   {len(r)} other texts', *([f'\n   {o:05X} {t}' for o, t in r] if opt.v else [' | '.join(f'{o:05X} {t[:14]}' for o, t in r[::max(1, len(r) // 8)])]), flush=True)
if __name__ == '__main__': main()
