"""Turns the jumps of a script routine into if, else, while, do, loop and switch. `koei.py "ROM" code OFFSET` prints it; README-script.md explains how to read it.

  python koeiblocks.py [ROM ...]       checks all routines (ROM: beginning of the file name; none = all 27 images)

The check reads the printed text back, works out from it where every instruction goes next, and compares that with the jumps in the ROM.
"""
import sys, os, re, collections
from koei import Rom, koei_roms, options

STORE = re.compile(r'^(32: )?(byte )?(v-?\d+|arg\d+|\[\$\w+\]|byte\[\$\w+\])=A$|\[B\]=A$')
USES_A = ('push A', 'if', 'A=A', 'A=[A]', 'A=byte[A]', 'A=!A', 'A=-A', 'A=~A', 'A=bits', 'switch', 'case', 'B=', 'swap', 'call [A]')
def control(t): return 'jmp' if t.startswith('jmp') else 'if' if t.startswith('if') else 'switch' if t.startswith(('switch', 'case')) else ''

class Blocks:
    """the tree of one routine. Places are numbers in the list of its instructions"""
    def __init__(s, R, f):
        s.R = R; L = R.func(f); O = list(L); is_jump = lambda o: o in L and L[o][1].startswith('jmp')
        def last(o):
            seen = set()
            while is_jump(o) and o not in seen: seen.add(o); o = R.step(o)[2][0]
            return o
        over = {last(o) for o in O if is_jump(o) and is_jump(last(o))}          # a jump to itself stays
        def dead(n): return is_jump(O[n]) and O[n] not in over and n > 0 and (L[O[n - 1]][1] == 'return' or control(L[O[n - 1]][1]) in ('jmp', 'switch'))   # every jump to it goes on at once
        s.O = [o for n, o in enumerate(O) if not dead(n)]; s.T = [L[o][1] for o in s.O]; s.N = [L[o][0] for o in s.O]; s.K = [control(t) for t in s.T]
        s.at = {o: i for i, o in enumerate(s.O)}; s.J = [[s.at[last(j)] for j in R.step(o)[2]] if k else [] for o, k in zip(s.O, s.K)]
        s.into = collections.defaultdict(list)
        for i, J in enumerate(s.J):
            for j in J: s.into[j].append(i)
        s.tree = s.seq(0, len(s.O), len(s.O), None)
    def res(s, i):
        """follows jumps that lead to jumps"""
        seen = set()
        while i < len(s.O) and s.K[i] == 'jmp' and i not in seen: seen.add(i); i = s.J[i][0]
        return i
    def same(s, a, b): return s.res(a) == s.res(b)
    def cut(s, k):
        """does a new line begin after instruction k?"""
        t = s.T[k]; n = s.T[k + 1] if k + 1 < len(s.T) else ''
        return bool(s.K[k] or k + 1 in s.into or s.O[k] + s.N[k] != (s.O[k + 1] if n else -1) or STORE.search(t) or t == 'return' or t.startswith('call') and not n.startswith(USES_A))
    def piece(s, lo, c):
        """start of the line that ends with instruction c"""
        while c > lo and not s.cut(c - 1): c -= 1
        return c
    def plain(s, a, b):
        """instructions a..b-1 have no jump, and nobody jumps to a..b"""
        return all(not s.K[k] and s.T[k] != 'return' for k in range(a, b)) and not any(k in s.into for k in range(a, b + 1))
    def words(s, C, T, flip):
        """the conditions C = [(first, if instruction)] as [(first, if, not?, and/or)]; T = where the last one goes on; flip: for 'if ... goto' """
        out = []
        for n, (a, c) in enumerate(C):
            early = s.same(s.J[c][0], T) and n < len(C) - 1                    # jumps to the body: or
            jump_if = s.T[c].startswith('if A')
            good = jump_if if early else not jump_if                            # the condition that leads to the body
            if flip: good = not good
            out.append((a, c, not good, '' if n == len(C) - 1 else 'or' if early != flip else 'and'))
        return out
    def chain(s, a, c, hi):
        """conditions from instruction c on that belong together: (list, place after them, where they jump to)"""
        C = [(a, c)]; k = c + 1
        while True:
            m = k
            while m < hi and not s.K[m] and s.T[m] != 'return': m += 1
            if m >= hi or s.K[m] != 'if' or not s.plain(k, m): break
            C.append((k, m)); k = m + 1
        while len(C) > 1:
            T = C[-1][1] + 1; F = s.J[C[-1][1]][0]; D = [s.J[c][0] for _, c in C[:-1]]
            if not s.same(F, T) and all(s.same(d, T) or s.same(d, F) for d in D):
                mixed = any(s.same(d, T) for d in D); other = s.K[F - 1] == 'jmp' and F > T and s.J[F - 1][0] >= F
                if mixed or other or not any(STORE.search(s.T[k]) for a, c in C[1:] for k in range(a, c)): break
            C.pop()
        return C, C[-1][1] + 1, s.J[C[-1][1]][0]
    def late_test(s, i, hi):
        """'jmp test; body; test; if A jmp body' at i: (test, conditions, last instruction), or None"""
        x = s.J[i][0]; b = i + 1; E = [e for e in s.into.get(b, ()) if b < e < hi]
        if not E or not b < x <= max(E) or s.K[max(E)] != 'if': return None
        e = max(E); C = []; a = c = x
        while True:
            while c < e and not s.K[c] and s.T[c] != 'return': c += 1
            if s.K[c] != 'if' or not s.plain(a + 1 if a == x else a, c) or a != x and a in s.into: return None
            yes = s.same(s.J[c][0], b); C.append((a, c, s.T[c].startswith('if A') != yes, '' if c == e else 'or' if yes else 'and'))
            if c == e: return x, C, e
            if not yes and not s.same(s.J[c][0], e + 1): return None
            a = c = c + 1
    def jump(s, d, loop):
        """a jump to d that is not a block"""
        r = s.res(d)
        if r < len(s.O) and s.T[r] == 'return': return 'return'
        if loop:
            leave, test = loop
            if r == s.res(leave): return 'break'
            if r == s.res(test): return 'continue'
        return ('goto', r)
    def cases(s, c, lo, end, after, loop):
        """the cases of the switch at c, whose code is lo..end-1"""
        J = s.J[c]; keys = [int(x) for x in re.findall(r'(-?\d+)(?:\(\$-?\w+\))?:[0-9A-F]{4}\b', s.T[c])]; J, other = (J[1:], J[0]) if s.T[c].startswith('switch') else (J[:-1], J[-1])
        starts = sorted({j for j in J + [other] if lo <= j < end}); B = []; group = collections.OrderedDict()
        for key, j in zip(keys, J): group.setdefault(j, []).append(key)
        if lo < (starts[0] if starts else end): B.append((None, False, s.seq(lo, starts[0] if starts else end, after, loop)))
        for a, b in zip(starts, starts[1:] + [end]): B.append((group.pop(a, []), a == other, s.seq(a, b, after, loop)))
        for j, ks in group.items(): B.append((ks, j == other, [] if s.same(j, after) else [('jump', s.jump(j, loop))]))
        if other not in starts and other not in group and not s.same(other, after): B.append(([], True, [('jump', s.jump(other, loop))]))
        return B
    def seq(s, lo, hi, follow, loop, head=None):
        """the tree of instructions lo..hi-1; follow = where it goes on after them; loop = (after it, place of 'continue')"""
        out = []; i = lo; tail = None
        if not s.same(hi, follow) and hi > lo and s.K[hi - 1] not in ('jmp', 'switch') and s.T[hi - 1] != 'return': tail = ('jump', s.jump(hi, loop)); follow = hi   # runs on into the code after it
        while i < hi:
            back = [b for b in s.into.get(i, ()) if i <= b < hi and not (i == head)]
            if back:                                                            # a loop from i to the last jump back to i
                e = max(back); leave = e + 1 if e + 1 < hi else follow
                if s.K[e] == 'if':
                    a = s.piece(i, e); C = [(a, e)]
                    while a - 1 > i and s.K[a - 1] == 'if' and s.plain(a, C[0][1]) and (s.same(s.J[a - 1][0], i) or s.same(s.J[a - 1][0], leave)):
                        c = a - 1; a = s.piece(i, c); C.insert(0, (a, c))
                        if a == i: break
                    # the last condition leads back to i by jumping: early jumps to i are 'or', early jumps to the exit are 'and'
                    W = []
                    for n, (a, c) in enumerate(C): yes = s.same(s.J[c][0], i); W.append((a, c, s.T[c].startswith('if A') != yes, '' if n == len(C) - 1 else 'or' if yes else 'and'))
                    a = C[0][0]; out.append(('do', i, s.seq(i, a, a, (leave, a)), W))
                else:
                    c = i
                    while c < e and not s.K[c] and s.T[c] != 'return' and not s.cut(c): c += 1
                    W = None
                    if s.K[c] == 'if' and s.K[e] == 'jmp':
                        C, T, F = s.chain(i, c, e)
                        if T <= e and not i <= F <= e: W = s.words(C, T, False)
                    L = (F if W else leave, i)
                    if W:
                        out.append(('while', i, W, s.seq(T, e, i, L, i)))
                        if not s.same(F, leave): out.append(('jump', s.jump(F, loop)))
                    else: out.append(('loop', i, s.seq(i, e if s.K[e] == 'jmp' else e + 1, i, L, i)))
                i = e + 1; continue
            c = i
            while c < hi - 1 and not s.cut(c): c += 1
            k = s.K[c]
            if not k or k == 'jmp' and c > i:
                if k: c -= 1
                out.append(('line', i, c)); i = c + 1
                continue
            if k == 'jmp' and (w := s.late_test(i, hi)):
                x, W, e = w; out.append(('while', x, W, s.seq(i + 1, x, x, (e + 1 if e + 1 < hi else follow, x)))); i = e + 1; continue
            if k == 'jmp' and i + 1 < (x := s.J[i][0]) < hi:                     # the table of a switch can stand after its cases
                m = x
                while m < hi and not s.K[m] and s.T[m] != 'return': m += 1
                if m < hi and s.K[m] == 'switch' and s.plain(x + 1, m) and not (m > x and m in s.into) and any(i < j < x for j in s.J[m]):
                    out.append(('switch', x, m, s.cases(m, i + 1, x, m + 1 if m + 1 < hi else follow, loop))); i = m + 1; continue
            if k == 'jmp':
                i += 1
                if i < hi or not s.same(c, follow): out.append(('jump', s.jump(c, loop)))
                continue
            if k == 'if':
                C, T, F = s.chain(i, c, hi)
                t = F if T <= F < hi else hi if s.same(F, follow) else None
                if t is None: out.append(('ifjump', i, s.words(C, T, True), s.jump(F, loop))); i = T; continue
                end = t; no = None
                if t - 1 >= T and s.K[t - 1] == 'jmp' and (t < hi):
                    u = s.J[t - 1][0]
                    if t < u < hi: end = u
                    elif s.same(u, follow) and not (loop and s.same(follow, loop[1])): end = hi
                after = follow if end == hi else end
                yes = s.seq(T, t, after, loop)
                if end > t: no = s.seq(t, end, after, loop)
                out.append(('if', i, s.words(C, T, False), yes, no)); i = end; continue
            # switch
            J = s.J[c]
            inside = sorted({j for j in J if c < j < hi}); votes = collections.Counter()
            for a, b in zip(inside, inside[1:] + [hi]):
                for m in ([b - 1] if b < hi else range(a, hi)):
                    if s.K[m] == 'jmp' and (s.J[m][0] > c or s.same(m, follow)): votes[hi if s.same(m, follow) else s.J[m][0]] += 1
            good = [v for v in votes if (v < hi or v == hi and s.same(hi, follow) or v == hi and s.K[hi - 1] in ('jmp', 'switch')) and v > max([x for x in inside if x != v], default=c)]; end = max(good, key=lambda v: (votes[v], v)) if good else hi
            out.append(('switch', i, c, s.cases(c, c + 1, end, follow if end == hi else end, loop))); i = end
        return out + [tail] if tail else out

def code(R, f):
    """the lines of the routine at f: [(PRG offset or None, text)]"""
    b = Blocks(R, f); out = []; cpu = lambda i: R.base(b.O[i]) + (b.O[i] & 0x1fff); marks = set()
    def line(depth, i, text, calls=()):
        names = []
        for a, c in calls:
            for k in range(a, c + 1):
                if b.T[k].startswith('call ') and ';' in (x := R.show(b.O[k], b.T[k], b.T[max(0, k - 3):k])[13:]): names.append(x.split('   ; ')[-1]) if '   ; ' in x else None
        out.append((None if i is None else b.O[i], '  ' * depth + text + ('   # ' + ', '.join(names) if names else '')))
    def jump(j):
        if isinstance(j, str): return j
        marks.add(b.O[j[1]]); return f'goto {cpu(j[1]):04X}'
    def cond(W): return ' '.join(('not ' if no else '') + '(' + (' ; '.join(b.T[a:c]) or 'A') + ')' + (' ' + w if w else '') for a, c, no, w in W), [(a, c) for a, c, _, _ in W]
    def show(L, d):
        for x in L:
            k = x[0]
            if k == 'line': line(d, x[1], ' ; '.join(b.T[x[1]:x[2] + 1]), [(x[1], x[2])])
            elif k == 'jump': line(d, None, jump(x[1]))
            elif k == 'ifjump': t, c = cond(x[2]); line(d, x[1], f'if {t} {jump(x[3])}', c)
            elif k == 'if':
                word = 'if'
                while True:
                    t, c = cond(x[2]); line(d, x[1], f'{word} {t} {{', c); show(x[3], d + 1); no = x[4]
                    if no and len(no) == 1 and no[0][0] == 'if': x = no[0]; word = '} else if'; continue
                    break
                if no is not None: line(d, None, '} else {'); show(no, d + 1)
                line(d, None, '}')
            elif k == 'while': t, c = cond(x[2]); line(d, x[1], f'while {t} {{', c); show(x[3], d + 1); line(d, None, '}')
            elif k == 'loop': line(d, x[1], 'loop {'); show(x[2], d + 1); line(d, None, '}')
            elif k == 'do': line(d, x[1], 'do {'); show(x[2], d + 1); t, c = cond(x[3]); line(d, x[3][0][0], f'}} while {t}', c)
            else:
                line(d, x[1], 'switch (' + (' ; '.join(b.T[x[1]:x[2]]) or 'A') + ') {', [(x[1], x[2])])
                for keys, other, body in x[3]:
                    line(d, None, 'apart:' if keys is None else ', '.join((['case ' + ', '.join(str((k & 0xffff) - (0x10000 if k & 0xffff > 0xff00 else 0)) for k in keys)] if keys else []) + (['else'] if other else [])) + ':'); show(body, d + 1)
                line(d, None, '}')
    show(b.tree, 0); return out, marks
def text(R, f):
    """the routine as printed: '>' marks the lines that a goto leads to"""
    L, marks = code(R, f)
    return [f'routine {f:05X} {R.base(f) + (f & 0x1fff):04X}, locals {65536 - R.w(f + 3) & 0xffff}'] + [(f'{o:05X} {R.base(o) + (o & 0x1fff):04X} {">" if o in marks and o not in [x for x, _ in L[:n]] else " "} ' if o is not None else ' ' * 13) + t for n, (o, t) in enumerate(L)]

def read(R, f, lines):
    """reads printed lines back: {PRG offset: where it goes next}. Knows nothing about how they were made"""
    L = [(int(x[:5], 16) if x[:5].strip() else None, x[13:].split('   # ')[0].strip()) for x in lines[1:]]; p = 0; nxt = {}; used = []
    cpu = {}; place = lambda o: R.base(o) + (o & 0x1fff)
    def take(o, t):
        """the instructions of a line, each compared with the ROM; the place after them"""
        for y in t.split(' ; ') if t != 'A' else []:
            n, real, _ = R.step(o); assert real == y, f'{o:05X}: {y} is {real}'; used.append(o); cpu[place(o)] = o; yield o, y; o += n
        yield o, None
    def conds(o, t):
        """[(instructions, if, not?, word)] of '(..) and not (..)', and the rest of the text"""
        out = []
        while True:
            no = t.startswith('not '); t = t[4:] if no else t; assert t[0] == '('; d = 0
            for n, c in enumerate(t):
                d += (c == '(') - (c == ')')
                if d == 0: break
            I = [x for x, _ in take(o, t[1:n])]; c = I.pop(); assert R.step(c)[1].startswith('if'), hex(c); used.append(c); cpu[place(c)] = c; t = t[n + 1:].strip()
            w = next((w for w in ('and', 'or') if t.startswith(w + ' ')), ''); t = t[len(w):].strip(); out.append((I, c, no, w)); o = c + 2 if R.d[c] > 0xe2 else c + 3
            if not w: return out, t
    def block():
        nonlocal p
        out = []
        while p < len(L):
            o, t = L[p]
            if t.startswith('}') or re.fullmatch(r'(case [-\d, ]+(, else)?|else|apart):', t): return out
            p += 1
            if t.startswith('if '):
                C, r = conds(o, t[3:])
                if r != '{': out.append(('ifjump', C, r)); continue
                top = x = ['if', C, None, []]
                while True:
                    x[2] = block(); o, t = L[p]; p += 1
                    if t.startswith('} else if '): C, r = conds(o, t[10:]); y = ['if', C, None, []]; x[3] = [y]; x = y; continue
                    if t == '} else {': x[3] = block(); t = L[p][1]; p += 1
                    assert t == '}'; break
                out.append(top)
            elif t.startswith('while '): C, r = conds(o, t[6:]); B = block(); assert L[p][1] == '}' and r == '{'; p += 1; out.append(('while', C, B))
            elif t == 'loop {': B = block(); assert L[p][1] == '}'; p += 1; out.append(('loop', B, o))
            elif t == 'do {': B = block(); o, t = L[p]; p += 1; assert t.startswith('} while '); C, r = conds(o, t[8:]); assert not r; out.append(('do', B, C))
            elif t.startswith('switch ('):
                I = [x for x, _ in take(o, t[8:-3])]; c = I.pop(); used.append(c); cpu[place(c)] = c; B = []
                while L[p][1] != '}': h = L[p][1]; p += 1; B.append((h, block()))
                p += 1; out.append(('switch', I, c, B))
            elif o is None: out.append(('jump', t))
            else: out.append(('line', [x for x, y in take(o, t)][:-1]))
        return out
    tree = block(); assert p == len(L)
    def start(B, after):
        """where a block begins"""
        if not B: return after
        x = B[0]; k = x[0]; rest = lambda: start(B[1:], after)
        if k == 'line': return x[1][0]
        if k == 'jump': return ('jump', x[1])
        if k in ('if', 'ifjump', 'while'): I, c = x[1][0][:2]; return I[0] if I else c
        if k == 'switch': return x[1][0] if x[1] else x[2]
        if k == 'loop': return start(x[1], ('loop', x[2]))
        I, c = x[2][0][:2]; return start(x[1], I[0] if I else c)
    def go(x, loop):
        if not isinstance(x, tuple): return x
        if x[0] in ('loop', 'cpu'): return x
        t = x[1]
        if t == 'return': return 'return'
        if t[:5] == 'goto ': return ('cpu', int(t[5:], 16))
        return go(loop[('break', 'continue').index(t)], loop[2])
    def row(I, n):
        for a, b in zip(I, I[1:] + [n]): nxt[a] = b
    def test(C, yes, no):
        """conditions in a row: or = true goes to yes at once, and = false goes to no at once"""
        for n, (I, c, neg, w) in enumerate(C):
            row(I, c); later = (C[n + 1][0] + [C[n + 1][1]])[0] if w else None; a, b = (yes, later) if w == 'or' else (later, no) if w == 'and' else (yes, no); nxt[c] = (b, a) if neg else (a, b)
    def walk(B, after, loop):
        for n, x in enumerate(B):
            k = x[0]; f2 = go(start(B[n + 1:], after), loop)
            if k == 'line': row(x[1], f2)
            elif k == 'ifjump': test(x[1], go(('jump', x[2]), loop), f2)
            elif k == 'if': test(x[1], go(start(x[2], f2), loop), go(start(x[3], f2), loop)); walk(x[2], f2, loop); walk(x[3], f2, loop)
            elif k == 'while': h = start([x], None); l = (f2, h, loop); test(x[1], go(start(x[2], h), l), f2); walk(x[2], h, l)
            elif k == 'loop': h = start([x], None); h = go(h, (f2, h, loop)); l = (f2, h, loop); walk(x[1], h, l)
            elif k == 'do': I, c = x[2][0][:2]; t = I[0] if I else c; l = (f2, t, loop); h = go(start(x[1], t), l); walk(x[1], t, l); test(x[2], h, f2)
            elif k == 'switch':
                row(x[1], x[2]); M = {}; other = f2
                for h, body in x[3]:
                    s0 = go(start(body, f2), loop); walk(body, f2, loop)
                    for y in re.findall(r'-?\d+', h): M[int(y) & 0xffff] = s0
                    if h.endswith('else:'): other = s0
                nxt[x[2]] = (M, other)
    walk(tree, None, None); return nxt, used, {k: v for k, v in cpu.items()}
def check(R, f):
    """True if the printed text of the routine at f says exactly what the ROM does"""
    nxt, used, cpu = read(R, f, text(R, f)); F = R.func(f); to = lambda o: final(o)
    def final(o):
        seen = set()
        while o in F and F[o][1].startswith('jmp') and o not in seen: seen.add(o); o = R.step(o)[2][0]
        return 'return' if o in F and F[o][1] == 'return' else 'ever' if o in seen else o
    def said(x):
        if isinstance(x, tuple): x = 'ever' if x[0] == 'loop' else cpu.get(x[1])
        return final(x) if isinstance(x, int) else x
    assert sorted(used) == [o for o in F if not F[o][1].startswith('jmp')], 'lines missing or twice'
    for o, (n, t) in F.items():
        if t.startswith('jmp') or t == 'return': continue
        J = R.step(o)[2]; k = control(t)
        if not k: a, b = final(o + n), said(nxt[o])
        elif k == 'if': yes, no = final(J[0]), final(o + n); a = (yes, no) if t.startswith('if A') else (no, yes); b = tuple(said(x) for x in nxt[o])
        else:
            table = t.startswith('switch'); keys = [(i - R.w(o + 1)) & 0xffff for i in range(R.w(o + 3))] if table else [R.w(o + 3 + 4 * i) for i in range(R.w(o + 1))]; J, other = (J[1:], J[0]) if table else (J[:-1], J[-1])
            a = {x: final(j) for x, j in reversed(list(zip(keys, J)))}, final(other); M, e = nxt[o]; b = {x: said(y) for x, y in M.items()}, said(e)
        assert a == b, f'{o:05X} {t}: ROM {a}, text {b}'
def main():
    p = options(__doc__); p.add_argument('roms', nargs='*', metavar='ROM'); names = p.parse_args().roms; bad = total = 0
    for name in koei_roms():
        if names and not any(name.startswith(n) for n in names): continue
        R = Rom(name); c = collections.Counter(); wrong = []
        for f in R.starts:
            try: check(R, f)
            except Exception as e: wrong.append(f'   {f:05X}: {type(e).__name__} {e}'); continue
            T = text(R, f); g = sum('goto ' in x for x in T); c['goto'] += g; c['clean'] += not g
            for x in T[1:]:
                for w in ('if', 'else', 'while', 'do', 'loop', 'switch'): c[w] += bool(re.match(rf'(\}} )?{w} ' if w != 'while' else 'while ', x[13:].strip()))
        total += len(R.starts); bad += len(wrong)
        print(f"{name[:50]:51}{len(R.starts) - len(wrong):>5} of {len(R.starts):>5} routines right; without goto {c['clean']:>5}; goto {c['goto']:>4}, if {c['if']}, while {c['while']}, do {c['do']}, loop {c['loop']}, switch {c['switch']}", *wrong[:3], sep='\n' if wrong else ' ', flush=True)
    print(f'{total - bad} of {total} routines right')
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
