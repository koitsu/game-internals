"""The system functions of all Koei games: finds the table in each ROM and compares the functions (see README-system.md).

  python koeisysmap.py groups              functions that are (nearly) the same program, in all games
  python koeisysmap.py "ROM start"         number, address, instructions, how often scripts call it, arguments
  python koeisysmap.py "ROM start" dis N   the 6502 code of function N, with everything it calls"""
import sys, re, collections, difflib
from koei import Rom, koei_roms, options
BUTTONS = dict(A=6, B=6, C=6, D=15, E=17, F=16)   # the function that gives the buttons, for each group
M = {}   # opcode: (name, mode)
for l in '''adc 69i 65z 75zx 6da 7dax 79ay 61ix 71iy|and 29i 25z 35zx 2da 3dax 39ay 21ix 31iy|asl 0aA 06z 16zx 0ea 1eax|bcc 90r|bcs b0r|beq f0r|bit 24z 2ca|bmi 30r|bne d0r|bpl 10r
brk 00|bvc 50r|bvs 70r|clc 18|cld d8|cli 58|clv b8|cmp c9i c5z d5zx cda ddax d9ay c1ix d1iy|cpx e0i e4z eca|cpy c0i c4z cca|dec c6z d6zx cea deax|dex ca|dey 88|eor 49i 45z 55zx 4da 5dax 59ay 41ix 51iy
inc e6z f6zx eea feax|inx e8|iny c8|jmp 4ca 6cI|jsr 20a|lda a9i a5z b5zx ada bdax b9ay a1ix b1iy|ldx a2i a6z b6zy aea beay|ldy a0i a4z b4zx aca bcax|lsr 4aA 46z 56zx 4ea 5eax|nop ea
ora 09i 05z 15zx 0da 1dax 19ay 01ix 11iy|pha 48|php 08|pla 68|plp 28|rol 2aA 26z 36zx 2ea 3eax|ror 6aA 66z 76zx 6ea 7eax|rti 40|rts 60|sbc e9i e5z f5zx eda fdax f9ay e1ix f1iy|sec 38|sed f8|sei 78
sta 85z 95zx 8da 9dax 99ay 81ix 91iy|stx 86z 96zy 8ea|sty 84z 94zx 8ca|tax aa|tay a8|tsx ba|txa 8a|txs 9a|tya 98'''.replace('\n', '|').split('|'):
    n, *r = l.split()
    for x in r: M[int(x[:2], 16)] = (n, x[2:])
LEN = {'': 1, 'A': 1, 'i': 2, 'z': 2, 'zx': 2, 'zy': 2, 'ix': 2, 'iy': 2, 'r': 2, 'a': 3, 'ax': 3, 'ay': 3, 'I': 3}
FMT = {'': '', 'A': '', 'i': ' #$%02X', 'z': ' $%02X', 'zx': ' $%02X,x', 'zy': ' $%02X,y', 'ix': ' ($%02X,x)', 'iy': ' ($%02X),y', 'r': ' $%04X', 'a': ' $%04X', 'ax': ' $%04X,x', 'ay': ' $%04X,y', 'I': ' ($%04X)'}

class Sys:
    def __init__(s, name):
        s.R = R = Rom(name); d = s.d = R.d; s.top = len(d) - 0x4000
        s.call = s.table = None; s.jumps = False
    def b(s, a): return s.d[s.top + a - 0xc000]
    def w(s, a): return s.b(a) | s.b(a + 1) << 8
    def find(s):
        """system call = the 6502 routine that the scripts call most; the table = where the code behind $FFF8 (or the call itself) takes its address from"""
        R = s.R; st = {R.base(f) + (f & 0x1fff) for f in R.starts if f >= s.top}; c = collections.Counter(); s.lines = []
        for f in R.starts:
            L = [t for a, (n, t) in R.func(f).items()]; s.lines.append((f, L))
            for t in L:
                m = re.match(r'call ([C-F][0-9A-F]{3})', t)
                if m and int(m[1], 16) not in st: c[int(m[1], 16)] += 1
        s.call = [a for a, _ in c.most_common() if s.b(a) == 0xa0 and [s.w(a + 2), s.w(a + 4), s.w(a + 6)] == [0x02b1, 0x4e99, 0x8800]][0]; s.top6502 = c.most_common(4)
        s.use = collections.Counter(); s.args = collections.defaultdict(collections.Counter)
        for f, L in s.lines:
            for i, t in enumerate(L):
                if t.startswith('call %04X' % s.call) and i:
                    m = re.match(r'push (\$[0-9A-F]+|\d+)$', L[i - 1]); v = (int(m[1][1:], 16) if m[1][0] == '$' else int(m[1])) if m else -1; s.use[v] += 1; s.args[v][int(re.search(r'\((\d+)', t)[1]) - 1 if '(' in t else 0] += 1
        return s
    def group(s):
        """group of games as in README-system.md (F = E'), after funcs()"""
        return 'C' if s.table == 0xc28c else {23: 'A', 30: 'B', 33: 'B', 31: 'D', 32: 'D', 28: 'E', 27: 'F'}[len(s.F)]
    def code(s, a, seen=None, depth=0, stop=()):
        """{address: (name, mode, operand)} of everything that can be reached from a"""
        L = {} if seen is None else seen; todo = [a]
        while todo:
            a = todo.pop()
            while 0xc000 <= a < 0xfffa and a not in L and a not in stop:
                q = M.get(s.b(a))
                if not q: L[a] = ('??', '', s.b(a)); break
                n, m = q; k = LEN[m]; v = s.b(a + 1) if k == 2 else s.w(a + 1) if k == 3 else None
                if m == 'r': v = a + 2 + (v - 256 if v > 127 else v); todo.append(v)
                L[a] = (n, m, v)
                if n in ('jsr', 'jmp') and m == 'a': todo.append(v)
                if n in ('jmp', 'rts', 'rti', 'brk'): break
                a += k
        return dict(sorted(L.items()))
    def text(s, L): return [f'{a:04X} {n}' + (FMT[m] % v if v is not None and m else '') for a, (n, m, v) in L.items()]
    def row(s, L):
        o = []
        for n, m, v in L.values():
            if n in ('jsr', 'jmp') or m == 'r': o.append(n)
            elif m == 'i': o.append(f'{n} #{v:02X}')
            elif m in ('a', 'ax', 'ay') and 0x2000 <= v < 0x6000: o.append(f'{n} {v:04X}')
            else: o.append(n + m[-1:] if m not in ('z', 'a') else n + ' m')
        return o
    def funcs(s):
        """{number: address}; also s.table, s.jumps (a row of jmp instead of addresses)"""
        V = [v for n, m, v in s.code(s.call).values() if m == 'I'][0]; L = list(s.code(s.w(V)).values()); F = {}
        x = [v for n, m, v in L if n == 'lda' and m == 'ax' and v > 0xc000]
        if x: s.table = x[0]; s.jumps = False
        else: a = [v for n, m, v in L if n == 'adc' and m == 'i']; s.table = a[0] | a[1] << 8; s.jumps = True
        a = s.table
        while True:
            if s.jumps:
                if s.b(a) != 0x4c: break
                F[len(F)] = s.w(a + 1); a += 3
            else:
                if F and a >= min([v for v in F.values() if v > s.table] + [0x10000]) or s.w(a) < 0xc000: break
                F[len(F)] = s.w(a); a += 2
        s.F = F; s.rows = {n: s.row(s.code(a)) for n, a in F.items()}; return s
def like(a, b):
    if len(a) + len(b) == 0: return 1
    m = difflib.SequenceMatcher(None, a, b, autojunk=False); return m.ratio() if min(len(a), len(b)) * 2 / (len(a) + len(b)) > .5 else 0
def groups(G, limit=.9):
    """[(first member, [(game, number, likeness)])], members of one group are nearly the same program"""
    Q = []
    for g, s in G.items():
        for n, r in s.rows.items():
            best = max(((like(r, G[q[0][0]].rows[q[0][1]]), i) for i, q in enumerate(Q)), default=(0, 0))
            if best[0] >= limit: Q[best[1]].append((g, n, best[0]))
            else: Q.append([(g, n, 1)])
    return Q
if __name__ == '__main__':
    p = options(__doc__); p.add_argument('game', metavar='groups | ROM', help='the groups of all games, or the beginning of a file name')
    p.add_argument('command', metavar='dis', nargs='?', choices=['dis'], help='show 6502 code'); p.add_argument('numbers', metavar='N', type=int, nargs='*', help='numbers of the functions')
    opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
    if opt.command and not opt.numbers: p.error('dis needs the number of a function')
    N = list(koei_roms()); N.sort(key=lambda n: not n.startswith('Suikoden'))
    if opt.game == 'groups':
        N = [n for n in N if 'Rev 1' not in n]; G = {n: Sys(n).find().funcs() for n in N}; short = {n: n.split(' (')[0][-14:] + ('/U' if 'USA' in n else '') for n in N}
        for n, s in G.items(): print(f'{short[n]:18} table {s.table:04X}{" jumps" if s.jumps else ""}, {len(s.F)} functions')
        for q in groups(G): print(f'[{q[0][1]:2}] {len(G[q[0][0]].rows[q[0][1]])} instr:', ' '.join(f'{short[g]}:{n}' + ('' if r == 1 else f'({r:.2f})') for g, n, r in q))
    else:
        N = [n for n in N if n.startswith(opt.game)]
        if not N: p.error(f'no Koei ROM starts with "{opt.game}"')
        s = Sys(N[0]).find().funcs()
        if opt.command:
            for n in opt.numbers:
                if n not in s.F: p.error(f'this game has the functions 0-{len(s.F) - 1}')
                T = s.text(s.code(s.F[n])); print(f'== {opt.game} function {n} at {s.F[n]:04X}, called {s.use[n]} times, arguments {dict(s.args[n])}'); print(' | '.join(T))
        else:
            for n, a in s.F.items(): print(n, f'{a:04X}', len(s.rows[n]), s.use[n], dict(s.args[n]))