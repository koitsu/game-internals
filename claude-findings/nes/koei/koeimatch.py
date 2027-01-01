"""Finds the named routines of koeinames.json in all Koei games, by their code, and writes the addresses into the `found` parts of that file.

  python koeimatch.py        under a minute; prints a table, and the routines without a name go to work/koei/left.txt
In the table: a number = how alike the code is to a known version (percent, without addresses); = the address was found by reading (`read`); a = 6502 code; . = not found.
How: each script routine becomes a list of its instructions without addresses, with the system functions by what they do (their numbers differ). Routines that look
alike are compared by what they call, who calls them, their variables and their neighbours. Where a game does the same job with other code, or where the
same shape does another job, "read" and "not" in koeinames.json say so; both were made by reading. The names that only one pair of games has go from the first game
to its sister by the order of the routines. The five "Rev 1" images get their names from the first version.
"""
import sys, os, re, collections, difflib
from koei import Rom, koei_roms, rom_file, options
from koeisysmap import Sys, like
import koeinames
from koeinames import GAMES, ROM, SHARED, SYSTEM as SYS

class Game:
    """all routines of a game as lists of tokens without addresses: T[f]; C[f] = calls [(place, target)], V[f] = memory and data addresses [(place, address)]
    target: PRG offset of a script routine, or the CPU address of 6502 code as a negative number"""
    def __init__(s, name):
        s.name = name; s.sys = Sys(name).find().funcs(); s.R = R = s.sys.R; s.g = s.sys.group(); S = SYS[s.g]; top = s.top = len(R.d) - 0x4000
        s.T = {}; s.C = {}; s.V = {}; st = set(R.starts); s.ix = {f: i for i, f in enumerate(R.starts)}
        for f in R.starts:
            T = []; C = []; V = []; L = list(R.func(f).items())
            for a, (n, t) in L:
                k = len(T)
                if m := re.match(r'call ([0-9A-F]{4})(?: \((\d+) args\))?$', t):
                    v = int(m[1], 16)
                    if v == s.sys.call:
                        p = re.match(r'push (\$?)([0-9A-F]+)$', T[-1]) if T else None; q = S.get(int(p[2], 16 if p[1] else 10), '?') if p else 'variable'
                        if p: T.pop()
                        T.append('system ' + q); continue
                    o = top + v - 0xc000 if v >= 0xc000 else R.off(a, v) if v >= 0x8000 else None
                    C.append((k, o if o in st else -v)); T.append(f'call/{m[2] or 0}'); continue
                if re.match(r'(if !?A )?jmp \$', t): v = int(t[-4:], 16); T.append(t[:-5] + ('+' if v > R.base(a) + (a & 0x1fff) else '-')); continue
                if t.startswith(('switch', 'case')): T.append(re.sub(r':[0-9A-F]{4}|else [0-9A-F]{4}|\(\$[0-9A-F]+\)', '', t)); continue
                m = re.search(r'\$([0-9A-F]{4})', t)
                if m and 0x200 <= (v := int(m[1], 16)) < 0xff00 and (v >= 0x6000 or '[' in t) and '32:' not in t[:3]:
                    o = (top + v - 0xc000 if v >= 0xc000 else R.off(a, v) if v >= 0x8000 else None) if t.startswith('push $') else None      # the address of a routine, given to another one
                    (C if o in st else V).append((k, o if o in st else v)); t = t.replace(m[0], '@')
                T.append(t)
            s.T[f] = tuple(T); s.C[f] = C; s.V[f] = V
    def place(s, f): return s.R.starts.index(f) if not hasattr(s, 'ix') else s.ix[f]
    def cpu(s, f): return s.R.base(f) + (f & 0x1fff)

def by_key(games): return {k: g for k, n in GAMES.items() for g in games if os.path.basename(g.R.file) == n}
def target(G, a):
    """PRG offset of a script routine, or the address of 6502 code as a negative number (-1 outside the last two banks: not looked for)"""
    o = koeinames.offset(a, len(G.R.d)); return o if o in G.T else -max(0xc000 + o - G.top, 1)
def pairs(a, b):
    """places that belong together in two lists of tokens, and how alike they are (0-1)"""
    m = difflib.SequenceMatcher(None, a, b, autojunk=False); return [(i + k, j + k) for i, j, n in m.get_matching_blocks() for k in range(n)], m.ratio()

def seeds(games):
    """the shared names that were found by reading: {name: [(game, target)]}"""
    G = by_key(games[1:]); R = {n: [(g, target(g, ROM[k]['read'][n])) for k, g in G.items() if n in ROM[k].get('read', {})] for n in SHARED}; return {n: L for n, L in R.items() if L}
def forbidden(games):
    """names that are not looked for in a game: its own "not", and the headings that are only for Suikoden and Bandit Kings"""
    only = [n for h, q in koeinames.DATA['shared'].items() if h.endswith('Bandit Kings)') for n in q]
    return {(n, g.name) for k, g in by_key(games).items() for n in list(ROM[k].get('not', ())) + (only if k != 'BK' else [])}
def row(G, a):
    """the 6502 instructions of the routine at a, without addresses. Some begin with jsr to a common entry and the size of their variables (00 xx xx): their own code starts behind that"""
    d = G.R.d[G.top + a - 0xc000:][:4]; return tuple(G.sys.row(G.sys.code(a + 6 if d[0] == 0x20 and d[3] == 0 else a)))
def asm(games, S):
    """the 6502 routines: {name: {game: (address, likeness)}}"""
    A = games[0]; no = forbidden(games); K = collections.defaultdict(list); R = collections.defaultdict(dict)
    for n, a in ROM['SU']['read'].items():
        if (a := -target(A, a)) >= 0xc000: K[n].append(row(A, a)); R[n][A.name] = (a, 1)
    for n, L in S.items():
        for G, a in L:
            if a < 0:
                R[n][G.name] = (-a, 1)
                K[n].append(row(G, -a))
    for G in games[1:]:
        c = {-v: row(G, -v) for q in G.C.values() for _, v in q if v <= -0xc000}; P = []
        for n, L in K.items():
            if n != 'system' and G.name not in R[n] and (n, G.name) not in no: P += [(max(like(k, r) for k in L), n, a) for a, r in c.items()]
        used = {x[G.name][0] for x in R.values() if G.name in x}
        for q, n, a in sorted(P, key=lambda x: -x[0]):
            if q >= .85 and a not in used and G.name not in R[n]: R[n][G.name] = (a, q); used.add(a)
    return R

class Match:
    """B's routines for the names, by likeness to the versions known so far, and by evidence: the same calls, the same callers, the same variables"""
    def __init__(s, B, fixed=()): s.B = B; s.fixed = dict(fixed); s.M = {}; s.how = {}; s.cnt = {f: collections.Counter(t) for f, t in B.T.items()}; s.cache = {}
    def cand(s, t):
        """[(likeness, routine, pairs)], the best first"""
        if t not in s.cache:
            c = collections.Counter(t); L = []
            for f, d in s.cnt.items():
                n = len(s.B.T[f])
                if min(n, len(t)) * 2 < .5 * (n + len(t)): continue
                q = 2 * sum((c & d).values()) / (n + len(t))
                if q >= .5: L.append((q, f))
            L = sorted(L, reverse=True)[:12]; s.cache[t] = sorted([(r, f, p) for _, f in L for p, r in [pairs(t, s.B.T[f])] if r >= .45], key=lambda x: -x[0])
        return s.cache[t]
    def evidence(s, known):
        """votes from the matches so far: calls[(game, target)][target in B], and variables likewise"""
        s.calls = collections.defaultdict(collections.Counter); s.vars = collections.defaultdict(collections.Counter)
        for n, f in s.M.items():
            for G, a in known[n]:
                if G is s.B: continue
                P = dict(pairs(G.T[a], s.B.T[f])[0]); cb, vb = dict(s.B.C[f]), dict(s.B.V[f])
                for k, v in G.C[a]:
                    if P.get(k) in cb: s.calls[G.name, v][cb[P[k]]] += 1
                for k, v in G.V[a]:
                    if P.get(k) in vb: s.vars[G.name, v][vb[P[k]]] += 1
    def score(s, n, versions, where):
        """[(score, routine, likeness, for, against)]"""
        best = {}; here = {x: s.B.ix[f] for x, f in s.M.items()}
        for G, a in versions:
            if G is s.B: continue
            i = G.ix[a]; near = [(x, d) for d in (-3, -2, -1, 1, 2, 3) if 0 <= i + d < len(G.R.starts) for x in [where.get((G.name, G.R.starts[i + d]))] if x in here]      # neighbours in the ROM
            for r, f, P in s.cand(G.T[a]):
                P = dict(P); cb, vb = dict(s.B.C[f]), dict(s.B.V[f]); good = bad = 0
                for k, v in G.C[a]:                                   # what it calls
                    if P.get(k) in cb:
                        x = where.get((G.name, v))
                        if x in s.M: good, bad = (good + 1, bad) if s.M[x] == cb[P[k]] else (good, bad + 1)
                for k, v in G.V[a]:                                   # its variables
                    c = s.vars.get((G.name, v))
                    if P.get(k) in vb and c: good, bad = (good + .5, bad) if c.most_common(1)[0][0] == vb[P[k]] else (good, bad + .5)
                c = s.calls.get((G.name, a), {}); good += 2 * (c.get(f, 0) > 0); bad += 2 * (c.get(f, 0) == 0 and len(c) > 0)   # who calls it
                good += .5 * any(0 < -(here[x] - s.B.ix[f]) < 5 for x, d in near if d < 0) + .5 * any(0 < here[x] - s.B.ix[f] < 5 for x, d in near if d > 0)
                q = r + .1 * min(good, 4) - .12 * min(bad, 4) - (.25 if len(G.T[a]) < 8 and good == 0 else 0)
                if f not in best or q > best[f][0]: best[f] = (q, f, r, good, bad)
        return sorted(best.values(), reverse=True)

def first(a):
    """the likeness of one game's routines to a list of versions (in its own process)"""
    B, T = a; m = Match(B)
    for t in T: m.cand(t)
    return m.cache
def run(games, pool, rounds=3):
    """{game: {name: (routine, likeness, for, against, distance to the next best)}}"""
    A = games[0]; N = {n: f for n, a in ROM['SU']['read'].items() if (f := target(A, a)) >= 0}; no = forbidden(games); known = {n: [(A, f)] for n, f in N.items()}; S = seeds(games)
    for n, L in S.items():
        if n not in known: known[n] = []
        known[n] += [(G, a) for G, a in L if a >= 0]
    ms = [Match(B, {n: a for n, L in known.items() for G, a in L if G is B}) for B in games[1:]]; N = known
    T = list({G.T[a] for L in known.values() for G, a in L})
    for m, c in zip(ms, pool.map(first, [(B, T) for B in games[1:]], 1)): m.cache = c
    for k in range(rounds):
        for m in ms:
            for _ in range(2):
                where = {(G.name, a): n for n, L in known.items() for G, a in L}; m.evidence(known); new = {}
                for n in list(N):
                    if n in m.fixed or (n, m.B.name) in no: continue
                    S = m.score(n, known[n], where)
                    if not S: continue
                    q, f, r, g, b = S[0]; gap = q - S[1][0] if len(S) > 1 else 1
                    if q >= (.95 if k == 0 else .8) and gap >= .04 and r >= (.55 if len(m.B.T[f]) >= 8 else .95): new[n] = (f, r, g, b, gap, q)
                taken = {}
                for n, x in new.items():                                # a routine has one name
                    if x[0] not in taken or x[5] > new[taken[x[0]]][5]: taken[x[0]] = n
                m.how = {n: new[n] for n in taken.values() if new[n][0] not in m.fixed.values()} | {n: (f, 1, 0, 0, 1, 9) for n, f in m.fixed.items()}; m.M = {n: x[0] for n, x in m.how.items()}
                for n in N: known[n] = [(G, a) for G, a in known[n] if G is not m.B] + ([(m.B, m.M[n])] if n in m.M else [])
    return known, ms

def revision(G, B, M, six):
    """the names of game G in another revision B of it: the same instructions, at the nearest place. ({name: PRG offset}, {name: address})"""
    R = {}; top = collections.defaultdict(list); c = {}
    for f, t in B.T.items(): top[t].append(f)
    for n, f in M.items():
        if L := top.get(G.T[f]): S = [x for x, t in G.T.items() if t == G.T[f]]; R[n] = sorted(L)[sorted(S).index(f)] if len(S) == len(L) else min(L, key=lambda x: abs(x - f))      # several with the same instructions: in their order
    for q in B.C.values():
        for _, v in q:
            if v <= -0xc000 and v not in c: c[v] = row(B, -v)
    return R, {n: -max(L, key=lambda v: (round(like(r, c[v]), 2), -abs(-v - a))) for n, a in six.items() for r in [row(G, a)] for L in [[v for v, x in c.items() if like(r, x) > .93]] if L}

def sisters(G, B, T):
    """the routines T {address: name} of game G in its sister game B: {name: (PRG offset in B, likeness)}. The order of the routines is the same in both, so they are laid side by side"""
    X = [f for f in G.R.starts if f >= G.top]; Y = [f for f in B.R.starts if f >= B.top]; cx = {f: collections.Counter(G.T[f]) for f in X}; cy = {f: collections.Counter(B.T[f]) for f in Y}
    def like(f, g):
        n = len(G.T[f]) + len(B.T[g])
        return 0 if 2 * sum((cx[f] & cy[g]).values()) < .6 * n else pairs(G.T[f], B.T[g])[1]
    S = {(i, j): like(f, g) for i, f in enumerate(X) for j, g in enumerate(Y) if abs(i - j) <= 20}; M = [[0] * (len(Y) + 1) for _ in range(len(X) + 1)]
    gain = lambda i, j: S.get((i, j), 0) - .55
    for i in range(len(X) - 1, -1, -1):
        for j in range(len(Y) - 1, -1, -1): M[i][j] = max(M[i + 1][j], M[i][j + 1], M[i + 1][j + 1] + gain(i, j))
    i = j = 0; P = {}
    while i < len(X) and j < len(Y):
        if gain(i, j) > 0 and M[i][j] == M[i + 1][j + 1] + gain(i, j): P[X[i]] = (Y[j], S[i, j]); i += 1; j += 1
        elif M[i][j] == M[i + 1][j]: i += 1
        else: j += 1
    return {n: P[G.top + a - 0xc000] for a, n in T.items() if G.top + a - 0xc000 in P}

def own_names(games, J, base):
    """adds the names that only one pair of games has to J {file: {name: [PRG offset, how]}}; they never replace a name that is there"""
    G = by_key(games)
    def add(g, n, o, how):
        q = J[base(g)]; was = {x[0]: m for m, x in q.items()}
        if n in q or o in was: print('  clash:', base(g)[:28], n, koeinames.write(o, len(g.R.d)), 'has the name', was.get(o), '| the name is at', q.get(n)); return
        q[n] = [o, how]
    for p, t in koeinames.DATA['pairs'].items():
        keys = p.split('-'); g = G[keys[0]]; own = {k: {n: target(G[k], a) for n, a in ROM[k].get('read', {}).items() if n not in SHARED} for k in keys}
        for k in keys:
            for n, a in own[k].items():
                if n not in J[base(G[k])] or keys[1:]: add(G[k], n, a if a >= 0 else G[k].top - a - 0xc000, 'read' if a >= 0 else '6502')
        for k in keys[1:]:
            b = G[k]; T = {n: a for n, a in own[keys[0]].items() if n not in own[k]}; P = sisters(g, b, {g.cpu(a): n for n, a in T.items() if a >= 0}); c = {-v: row(b, -v) for q in b.C.values() for _, v in q if v <= -0xc000}; lost = [n for n, a in T.items() if a >= 0 and n not in P]
            for n, (o, q) in P.items(): add(b, n, o, round(q * 100))
            for n, a in T.items():
                if a >= 0: continue
                r = row(g, -a); L = [(like(r, x), -abs(v + a), v) for v, x in c.items() if like(r, x) > .9]
                if L: add(b, n, b.top + max(L)[2] - 0xc000, '6502')
                else: lost.append(n)
            print(f'{t["title"]}: {len(own[keys[0]])} names, in {k} not found:', ' '.join(lost) or 'none', '| below 80 %:', ' '.join(f'{n}:{q * 100:.0f}' for n, (o, q) in P.items() if q < .8) or 'none')

def text(G, f, known):
    """the routine on one line, with the names known so far"""
    W = {a: n for n, L in known.items() for H, a in L if H is G}; C = dict(G.C[f]); V = dict(G.V[f]); o = []
    for i, x in enumerate(G.T[f]):
        if i in C: c = C[i]; n = W.get(c) or ('%04X' % (G.cpu(c) if c >= 0 else -c)); x = x.replace('call/', 'call ' + n + '/').replace('@', '&' + n)
        elif i in V: x = x.replace('@', '%04X' % V[i])
        o.append(x)
    return ' ; '.join(o)

if __name__ == '__main__':
    import time; from multiprocessing import Pool
    sys.stdout.reconfigure(encoding='utf-8'); options(__doc__).parse_args(); t0 = time.time(); rev = [r['file'] for r in ROM.values() if 'of' in r]
    with Pool(3) as p: games = p.map(Game, list(GAMES.values()) + rev, 1); R1 = games[len(GAMES):]; games = games[:len(GAMES)]; known, ms = run(games, p)
    six = asm(games, seeds(games)); base = lambda G: os.path.basename(G.R.file); J = {}
    for m in ms:
        q = {n: [f, 'read' if m.how[n][5] == 9 else round(m.how[n][1] * 100)] for n, f in m.M.items()}; a = {n: x[m.B.name][0] for n, x in six.items() if m.B.name in x}
        q.update({n: [m.B.top + v - 0xc000, '6502'] for n, v in a.items() if n not in q}); J[base(m.B)] = q
    own_names(games[1:], J, base)
    for m in ms:
        q = J[base(m.B)]; a = {n: 0xc000 + f - m.B.top for n, (f, h) in q.items() if h == '6502'}; M = {n: f for n, (f, h) in q.items() if h != '6502'}
        for B in R1:
            if base(B).replace(' (Rev 1)', '') == base(m.B):
                x, y = revision(m.B, B, M, a); J[base(B)] = {n: [f, q[n][1]] for n, f in x.items()} | {n: [B.top + v - 0xc000, '6502'] for n, v in y.items() if n not in x}
                print(base(B), len(J[base(B)]), 'names; not the same:', [n for n in q if n not in J[base(B)]])
    F = {}; size = {base(g): len(g.R.d) for g in games + R1}
    for k, e in ROM.items():
        if k != 'SU': f = e['file']; F[k] = {n: [koeinames.write(o, size[f]), 100 if h == 'read' else h] for n, (o, h) in sorted(J[f].items(), key=lambda z: z[1][0]) if n not in e.get('read', {})}
    koeinames.write_found(F)
    print(f'{time.time() - t0:.0f} s;', {k: len(J[base(m.B)]) for k, m in zip(list(GAMES)[1:], ms)})
    print(' ' * 18 + ' '.join(k for k in GAMES if k != 'SU'))
    for n in list(dict.fromkeys(list(known) + list(six))):
        if sum(n in m.how for m in ms) + len(six.get(n, {})) > 2:
            print(f'{n[:17]:17}', ' '.join((' =' if m.how[n][5] == 9 else '!' + str(int(m.how[n][1] * 99)) if m.how[n][3] >= 1 else f'{int(m.how[n][1] * 99):2}') if n in m.how else ' a' if m.B.name in six.get(n, {}) else ' .' for m in ms))
    # what is left in the last 16K, grouped over the games
    Q = []
    for m in ms:
        used = {x[0] for x in J[base(m.B)].values()}
        for f in m.B.R.starts:
            if f < m.B.top or f in used: continue
            t = m.B.T[f]
            for q in Q:
                a = q[0][0].T[q[0][1]]
                if abs(len(a) - len(t)) <= .2 * len(a) + 1 and pairs(a, t)[1] >= (.85 if len(t) > 7 else .99): q.append((m.B, f)); break
            else: Q.append([(m.B, f)])
    calls = {G.name: collections.Counter(v for C in G.C.values() for k, v in C) for G in games}
    with open('work/koei/left.txt', 'w', encoding='utf-8') as o:
        for q in sorted(Q, key=lambda q: -len(q)):
            G, f = q[0]; o.write(f'## {len(q)}x ' + ' '.join(f'{x.name.replace("Nobunaga no Yabou - ", "").replace("Aoki Ookami to Shiroki Mejika - ", "").replace("Romance of the Three Kingdoms", "RTK")[:6].strip()}:{x.cpu(y):04X}({calls[x.name][y]})' for x, y in q) + f'\n{len(G.T[f])}: ' + text(G, f, known) + '\n')
    print(len(Q), 'groups left in the last banks, in 2 or more games:', sum(len(q) > 1 for q in Q))