"""What the bytes of the records in memory are for: follows the addresses of records through variables, arguments and calls of all script routines of a game.

  python koeifields.py tables [ROM ...]              the tables of records: address, size, number of places that use them
  python koeifields.py fields ROM [ADDRESS] [-v]     each byte of a record: read, written, compared with what, printed with which words; -v with the routines
  python koeifields.py uses ROM ADDRESS BYTE         every instruction that uses this byte (-1 = every address in this table)
A table is found where a script calculates  number x size + address.  README-data.md has the results.
"""
import sys, re, collections
from koei import options, hex_number
from koeinames import GAMES
from koeiformats import Game

def add(a, b, k=1):
    t = dict(a[1])
    for x, n in b[1]:
        t[x] = t.get(x, 0) + k * n
    return a[0] + k * b[0], tuple(sorted(((x, n) for x, n in t.items() if n), key=repr))
def con(n): return n, ()
def atom(*x): return 0, ((x, 1),)
# pointers that lie ready in the ROM data and are never calculated: {game: {(table, byte): table}}, by addresses
READY = {k: {(0x733a, b): 0x6005 for b in (0, 2, 4, 22)} | {(0x6005, 0): 0x6005} for k in ('SU', 'BK')}
MASK = lambda n: n - 65536 if n > 32767 else n

class Fields:
    """values are  number + sum of (atom x factor); atoms: P = address of a record, F = byte or word of a record, V = local, A = argument, R = answer of a routine, G = memory"""
    def __init__(s, k):
        s.g = g = Game(k); s.R = g.R; s.k = k; s.seed = collections.Counter(); s.T = {}; s.types = collections.defaultdict(set); s.vals = collections.defaultdict(set); s.objs = collections.defaultdict(set)
        s.code = {f: [(o, n, t, s.R.step(o)[2] if t.startswith(('jmp', 'if', 'switch', 'case')) else []) for o, (n, t) in s.R.func(f).items()] for f in s.R.starts}
        s.print_ = g.texts()[3]; s.names = {o: n for n, o in g.N.items()}; s.far = g.N.get('far_call'); s.phase = 0; s.bases = {}
        s.first = collections.defaultdict(set); s.steps = collections.defaultdict(set)
        for f in s.code: s.walk(f)
        for x, K in s.steps.items():                                            # a local that starts at an address and steps by the size of a record
            for c in s.first.get(x, ()):
                for n in K: s.seed[n, c] += 1
        by = collections.defaultdict(list)
        for (size, a), n in s.seed.items(): by[size].append(a)
        for size, L in by.items():                                              # the same size, and addresses that are closer than one record: one table
            L.sort(); b = None
            for a in L:
                if b is None or a >= b + size: b = a
                s.T[size, a] = (b, size)
        B = {T for T in s.T.values()}
        for a, T in list(s.T.items()):                                          # numbers from 1: the same table, one record earlier
            if (T[0] + T[1], T[1]) in B and T[1] > 6: s.T[a] = (T[0] + T[1], T[1])
        s.bases = {T[0]: T for T in s.T.values() if T[1] > 2}
        s.phase = 1; by = {T[0]: T for T in s.T.values() if T[1] > 2}
        for (a, b), to in READY.get(k, {}).items():
            if a in by and to in by: s.types['F', by[a], b, 2].add((by[to], 0))
        for _ in range(12):
            before = sum(len(x) for d in (s.types, s.vals, s.objs) for x in d.values())
            for f in s.code: s.walk(f)
            if before == sum(len(x) for d in (s.types, s.vals, s.objs) for x in d.values()): break
        s.phase = 2; s.use = collections.defaultdict(list)                       # (table, byte): [(offset, routine, what)]
        for f in s.code: s.walk(f)
    def norm(s, v):
        """number x size + address -> address of a record"""
        c, t = v; u = c & 0xffff
        if s.phase == 0 or u < 0x6000: return v
        for x, n in t:
            if (n, u) in s.T and n > 2 and x[0] != 'P':
                T = s.T[n, u]; return (u - T[0], tuple(sorted([(y, m) for y, m in t if y != x] + [(('P',) + T, 1)], key=repr)))
        return v
    def ptrs(s, v):
        """{(table, byte)} that this value can be the address of"""
        c, t = v; out = {(s.bases[c & 0xffff], 0)} if not t and c & 0xffff in s.bases else set()
        for x, n in t:
            if n != 1 or any(y != x and y[0] in 'PFVARGL' and abs(m) == 1 for y, m in t): continue      # address + unknown number
            if x[0] == 'P': out.add((x[1:], c % x[2] if abs(c) < 4 * x[2] else None))
            else: out |= {(T, (o + c) % T[1]) for q in (x[1] if x[0] == 'L' else ()) for T, o in s.types.get(q, ()) if o is not None and abs(c) < 4 * T[1]} | {(T, (o + c) % T[1]) for T, o in s.types.get(x, ()) if o is not None and abs(c) < 4 * T[1]}
        return {x for x in out if x[1] is not None}
    def things(s, v):
        """the lists in memory or in locals that this value can be the address of"""
        out = {x for x, n in v[1] if x[0] == '?' and len(x) == 3 and str(x[2])[0] == '&'}
        if not out:
            for x, n in v[1]: out |= s.objs.get(x, set())
        u = v[0] & 0xffff
        return out or ({('G', u)} if 0x6000 <= u < 0x8000 and not any(x[0] == 'P' for x, n in v[1]) else set())
    def fields(s, v):
        """{(table, byte)} whose contents are in this value"""
        out = set()
        for x, n in v[1]: out |= {(x[1], x[2])} if x[0] == 'F' else set().union(*[s.vals.get(q, set()) for q in x[1]]) if x[0] == 'L' else s.vals.get(x, set())
        return out
    def keep(s, x, v):
        if s.phase != 1: return
        own = any(y == x for y, n in v[1])                                       # a step to the next record or byte
        for d, q in ((s.types, s.ptrs(v)), (s.vals, s.fields(v)), (s.objs, s.things(v))):
            if own and d is s.types: q = set()
            if len(d[x] | q) <= 6: d[x] |= q
    def note(s, L, o, f, what):
        if s.phase == 2:
            if len({T for T, b in L}) > 1 or len(L) > 2: what = ('unsure',)
            for T, b in L: s.use[T, b].append((o, f, what))
    def load(s, v, w, o, f):
        p = s.ptrs(v)
        if p:
            s.note(p, o, f, ('read', w))
            T, b = sorted(p, key=repr)[0]; return atom('F', T, b, w)
        if not v[1]: return atom('G', v[0] & 0xffff)
        q = s.things(v); return atom('L', tuple(sorted(q, key=repr))) if q else atom('?', o)
    def store(s, v, x, w, o, f):
        p = s.ptrs(v)
        if p:
            c = f'={x[0]}' if not x[1] else '+-' if any(y[0] == 'F' and (y[1], y[2]) in p for y, n in x[1]) else ''
            s.note(p, o, f, ('write', w, c))
            for T, b in p: s.keep(('F', T, b, w), x)
        elif not v[1]: s.keep(('G', v[0] & 0xffff), x)
        else:
            for q in s.things(v): s.keep(q, x)
    def walk(s, f):
        A = B = atom('?', f); S = []; cur = {}; saved = {}; L = s.code[f]; targets = {j for x in L for j in x[3]}; live = True; text = ''
        loc = lambda n: ('A', f, int(n[3:])) if n.startswith('arg') else ('V', f, n)
        get = lambda n: cur.get(n) or (0, ((loc(n), 1),))
        addr = lambda n: atom('?', f, n)
        for o, n, t, J in L:
            if o in targets:
                cur = {}
                if not live: S = list(saved.get(o, [])); A = atom('?', o); B = atom('?', o, 1)
                elif o in saved: A = atom('?', o)
            live = True
            if J:
                for j in J: saved.setdefault(j, list(S))
                if t.startswith(('switch', 'case')): s.note(s.fields(A), o, f, ('switch',))
                elif t.startswith('if'): s.note(s.fields(A), o, f, ('test',))
                live = t.startswith('if'); continue
            w = 1 if 'byte' in t else 2; u = t.replace('byte ', '').replace('byte[', '[')
            if t.startswith('32: '): A = atom('?', o); continue
            if u == 'return': s.keep(('R', f), A); live = False; continue
            if m := re.fullmatch(r'(A|B|push )=?(.*)', u) if re.match(r'(A=|B=|push )', u) else None:
                r, x = m[1], m[2]
                if x in ('A',): v = A
                elif re.fullmatch(r'-?\d+', x): v = con(int(x))
                elif x[0] == '$': v = con(int(x[1:], 16))
                elif x[0] == '&': v = addr(x)
                elif re.fullmatch(r'(v-?\d+|arg\d+)', x): v = get(x)
                elif x == '[A]': v = s.load(A, w, o, f)
                elif x[:2] == '[$': v = s.load(con(int(x[2:-1], 16)), w, o, f)
                elif re.fullmatch(r'A(==|!=|<=|>=|<|>)B( u)?', x):
                    op = re.sub(r'[AB ]', '', x).replace('u', '')
                    if not B[1]: s.note(s.fields(A), o, f, ('compare', op + str(MASK(B[0] & 0xffff))))
                    elif not A[1]: s.note(s.fields(B), o, f, ('compare', op + str(MASK(A[0] & 0xffff))))
                    else: s.note(s.fields(A) | s.fields(B), o, f, ('compare', 'other'))
                    v = atom('?', o)
                elif x == '-A': v = add(con(0), A, -1)
                elif x.startswith('bits[A]'): p = s.ptrs(A); v = s.load(A, 1, o, f); s.note(p, o, f, ('bits', x[7:]))
                else: v = atom('?', o)
                v = s.norm(v)
                if r == 'A': A = v
                elif r == 'B': B = v
                else: S.append(v)
                continue
            if m := re.fullmatch(r'(v-?\d+|arg\d+)=A', u):
                x = loc(m[1])
                if s.phase == 0:
                    if not A[1] and 0x6000 <= A[0] & 0xffff < 0x8000: s.first[x].add(A[0] & 0xffff)
                    if A[1] == ((x, 1),) and 4 <= A[0] < 200: s.steps[x].add(A[0])
                cur[m[1]] = A; s.keep(x, A); continue
            if m := re.fullmatch(r'\[\$(\w+)\]=A', u): s.store(con(int(m[1], 16)), A, w, o, f); continue
            if u == 'pop B': B = S.pop() if S else atom('?', o); continue
            if u == 'pop B; [B]=A': B = S.pop() if S else atom('?', o); s.store(B, A, w, o, f); continue
            if u.startswith('bits[B]=A'): s.note(s.ptrs(B), o, f, ('write bits', u[9:])); continue
            if u == 'swap A,B': A, B = B, A; continue
            if m := re.fullmatch(r'A\+=(-?\d+|\$\w+|B)', u):
                x = B if m[1] == 'B' else con(int(m[1][1:], 16) if m[1][0] == '$' else int(m[1])); A = add(A, x)
                if s.phase == 0 and 0x6000 <= A[0] & 0xffff:
                    for y, k in A[1]:
                        if k > 2: s.seed[k, A[0] & 0xffff] += 1
                A = s.norm(A); continue
            if u == 'A-=B': A = add(A, B, -1); continue
            if u in ('A++', 'A--'): A = add(A, con(1 if u == 'A++' else -1)); continue
            if u == 'A*=2': A = (A[0] * 2, tuple((x, 2 * n) for x, n in A[1])); continue
            if u == 'A*=B':
                if A[1] and B[1]: A = (0, tuple((x, 1) for x, n in A[1] + B[1] if x[0] in 'FV') or (('?', o), 1) and (((('?', o)), 1),)); continue
                a, b = (A, B) if not B[1] else (B, A); A = (a[0] * b[0], tuple((x, n * b[0]) for x, n in a[1] if b[0])); continue
            if u in ('A&=B', 'A|=B', 'A^=B'):
                if not B[1]: s.note(s.fields(A), o, f, ('bits', f'{u[1]}{B[0] & 0xffff:02X}'))
                A = (0, tuple((x, n) for x, n in A[1] if x[0] in 'FV')) if A[1] else atom('?', o); continue
            if re.match(r'A(/|%|<<|>>)=B', u):
                if not A[1] and not B[1] and B[0]: A = con({'/': A[0] // B[0], '%': A[0] % B[0], '<': A[0] << (B[0] & 15), '>': A[0] >> (B[0] & 15)}[u[1]])
                elif u[1] == '<' and not B[1]: A = (A[0] << B[0], tuple((x, n << B[0]) for x, n in A[1]))
                else: A = (0, tuple((x, 1) for x, n in A[1] if x[0] in 'FV')) if A[1] else atom('?', o)
                continue
            if m := re.match(r'call (\w{4})(?: \((\d+) args\))?$', t):
                k = int(m[2] or 0); a = S[len(S) - k:][::-1] if k and len(S) >= k else []; S = S[:len(S) - k] if k else S; q = int(m[1], 16); q = s.g.at(f, q) if q >= 0x8000 else None
                if q is not None and q == s.far:
                    q, rest = s.g.far(f, [('c', x[0] & 0xffff) if not x[1] else None for x in a]); a = a[len(a) - len(rest):] if q else a
                for i, x in enumerate(a): s.keep(('A', q, i + 1), x)
                if s.phase == 2:
                    P = s.print_.get(q, {}); here = ''
                    for i in P:
                        if i <= len(a) and not a[i - 1][1] and (z := s.g.at(f, a[i - 1][0] & 0xffff)) is not None and z < len(s.R.d): here = s.g.text(z)[0]
                    for i, x in enumerate(a):
                        if F := s.fields(x): s.note(F, o, f, ('print' if P else 'give', (here or text)[-60:] if P else f'{s.names.get(q) or (q is not None and "%05X" % q)} arg{i + 1}' + (f' "{text[-24:]}"' if text else '')))
                    if here: text = here
                A = atom('R', q) if q is not None else atom('?', o); B = atom('?', o, 2); continue
            if t.startswith('call [A]'):
                m = re.search(r'clean (\d+)', t); S = S[:max(0, len(S) - int(m[1]) // 2)] if m else S; A = atom('?', o); continue
            if t.startswith('drop'): x = int(re.findall(r'-?\w+$', t)[0].strip('$'), 16 if '$' in t else 10) // 2; S = S[:max(0, len(S) - x)]; continue
            if u in ('nothing',): continue
            A = atom('?', o)
    def tables(s):
        c = collections.Counter()
        for (T, b), L in s.use.items(): c[T] += len(L)
        return c
    def line(s, T, b):
        L = s.use.get((T, b), []); c = collections.defaultdict(collections.Counter)
        for o, f, w in L: c[w[0]][' '.join(str(x) for x in w[1:])] += 1
        r = [f"{k} {sum(v.values())}" + ('' if k in ('test', 'switch') else ' (' + ', '.join(f'{x}' + (f' x{n}' if n > 1 else '') for x, n in v.most_common(9 if k in ('print', 'give') else 6)) + ')') for k, v in c.items()]
        return '; '.join(r)
def main():
    p = options(__doc__); sub = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    q = sub.add_parser('tables', help='the tables of a game'); q.add_argument('roms', nargs='*', metavar='ROM')
    q = sub.add_parser('fields', help='the bytes of a record'); q.add_argument('rom', metavar='ROM'); q.add_argument('address', type=hex_number, nargs='?', metavar='ADDRESS'); q.add_argument('-v', action='store_true', help='with the routines')
    q = sub.add_parser('uses', help='who uses a byte'); q.add_argument('rom', metavar='ROM'); q.add_argument('address', type=hex_number, metavar='ADDRESS'); q.add_argument('byte', type=int, metavar='BYTE')
    opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
    for k in GAMES:
        if opt.command == 'tables':
            if opt.roms and not any(x == k or GAMES[k].startswith(x) for x in opt.roms): continue
            s = Fields(k); print(f'{k}: ' + ', '.join(f'${T[0]:04X} x {T[1]} ({n})' for T, n in s.tables().most_common(14)), flush=True); continue
        if k != opt.rom and not GAMES[k].startswith(opt.rom): continue
        s = Fields(k); C = s.tables()
        for T in sorted(C, key=lambda t: -C[t]):
            if opt.address is not None and not T[0] <= opt.address < T[0] + T[1] or opt.address is None and C[T] < 20: continue
            if opt.command == 'uses':
                for b in range(T[1]):
                    for o, f, w in s.use.get((T, b), []) if opt.byte in (-1, b) else []: print(f'{b:3} in {f:05X} {s.names.get(f, ""):16} {o:05X}', *w)
                continue
            print(f'## ${T[0]:04X}, {T[1]} bytes each, {C[T]} uses')
            for b in range(T[1]):
                if r := s.line(T, b): print(f'{b:3}  {r}' + ('  | ' + ' '.join(sorted({f"{f:05X}" for o, f, w in s.use[T, b]})[:16]) if opt.v else ''))
        break
if __name__ == '__main__': main()
