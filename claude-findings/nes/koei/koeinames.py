"""Reads koeinames.json, the only place where the routines of Koei's engine, the system functions and the ROM images get their names.

koei.py shows the names behind the calls ("call D1A7 (1 args)   ; person_name"). koeimatch.py finds the routines in the other games and writes the `found` parts.
  python koeinames.py           the library by its addresses in Suikoden, as Markdown tables (README-library.md)
  python koeinames.py games     which game has which routine of the library, and the addresses (README-library.md)
  python koeinames.py pairs     the routines that only one pair of games has (README-games.md)
  python koeinames.py check     compares the checksums with the ROMs, and looks for mistakes in the file
"""
import os, re, sys, glob, hashlib, json
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.path.join(HERE, 'koeinames.json'); ROMS = os.path.join(HERE, '..', '..', '..', 'roms')
def text(x, depth=0):
    """the data as JSON, with one name on each line"""
    js = lambda v: json.dumps(v, ensure_ascii=False); pad = '  ' * (depth + 1)
    if isinstance(x, list): return '[\n' + ',\n'.join(pad + js(v) for v in x) + '\n' + '  ' * depth + ']'
    return '{\n' + ',\n'.join(f'{pad}{js(k)}: ' + (text(v, depth + 1) if isinstance(v, dict) and v or k == 'about' else js(v)) for k, v in x.items()) + '\n' + '  ' * depth + '}'
def once(pairs):
    """JSON takes the last one if a key is there twice, without a word; here it is an error"""
    d = dict(pairs)
    if len(d) < len(pairs): seen = set(); raise ValueError('twice in koeinames.json: ' + ', '.join(k for k, v in pairs if k in seen or seen.add(k)))
    return d
with open(FILE, encoding='utf-8') as f: DATA = json.load(f, object_pairs_hook=once)
ROM = DATA['roms']; GAMES = {k: r['file'] for k, r in ROM.items() if 'of' not in r}                   # {two letters: file name}, without the "Rev 1" images
SHARED = {n: (c, x, h) for h, t in DATA['shared'].items() for n, (c, x) in t.items()}                # {name: (name(arguments), what it does, heading)}
SYSTEM = {g: dict(enumerate(L)) for g, L in DATA['system'].items()}                                  # {group: {number: name}}
HASHES = ('md5', 'sha1', 'sha256'); CACHE = {}

def rom(path):
    """(key, size of the program) of a ROM file, by its checksums; (None, size) for a file that is not in koeinames.json"""
    path = os.path.abspath(path)
    if path not in CACHE:
        with open(path, 'rb') as f: d = f.read()
        h = {a: hashlib.new(a, d).hexdigest() for a in HASHES}; k = next((k for k, r in ROM.items() if all(r[a] == h[a] for a in HASHES)), None); CACHE[path] = k, d[4] * 16384
        if k is None and any(r['file'] == os.path.basename(path) for r in ROM.values()): print(f'{os.path.basename(path)}: other checksums than in koeinames.json, so no names', file=sys.stderr)
    return CACHE[path]
def offset(a, size):
    """PRG offset of an address as it is written in koeinames.json"""
    if a[0] == '/': return int(a[1:], 16)
    if ':' in a: b, a = a.split(':'); return ((int(b, 16) << 13) % size) + (int(a, 16) & 0x1fff)
    return size - 0x4000 + int(a, 16) - 0xc000
def write(o, size): return f'{0xc000 + o - size + 0x4000:04X}' if o >= size - 0x4000 else f'/{o:05X}'
def names(path):
    """{name: (PRG offset, 'read', percent or '6502')} of one game"""
    k, size = rom(path); r = ROM.get(k, {}); return {n: (offset(a, size), 'read') for n, a in r.get('read', {}).items()} | {n: (offset(a, size), how) for n, (a, how) in r.get('found', {}).items()}
def load(path):
    """{PRG offset: name}"""
    return {o: n for n, (o, how) in names(path).items()}
def path_of(key): return next(p for p in glob.glob(os.path.join(glob.escape(ROMS), '**', '*.nes'), recursive=True) if os.path.basename(p) == ROM[key]['file'])
def other_games():
    """{file name: names} of all images except Suikoden"""
    return {r['file']: names(path_of(k)) for k, r in ROM.items() if k != 'SU'}
def write_found(F):
    """puts {key: {name: [address, how]}} in the place of the `found` parts; everything else in the file stays as it is"""
    for k, L in F.items(): ROM[k]['found'] = L
    new = text(DATA) + '\n'                                                # complete before the old file is opened for writing
    with open(FILE, 'w', encoding='utf-8', newline='\n') as f: f.write(new)

# ---- tables
def cell(key, n):
    """address of a name in one game, with a note how it was found"""
    import koei; p = path_of(key); x = names(p).get(n)
    if not x: return ''
    R = LOADED.setdefault(key, None) or LOADED.__setitem__(key, koei.Rom(ROM[key]['file'])) or LOADED[key]; o = x[0]; a = R.base(o) + (o & 0x1fff)
    return (f'{a:04X}' if a >= 0xc000 else f'{o >> 13:02X}:{a:04X}') + (' 6502' if o not in R.starts else ' r' if x[1] == 'read' else '' if x[1] == 100 else ' ~')
LOADED = {}
def library():
    L = ROM['SU']['read']; h = None
    for n, (c, x, g) in SHARED.items():
        if n not in L: continue
        if g != h: print(f'\n### {g}\n\n| Address | Name | What it does |\n|---|---|---|'); h = g
        print(f'| ${L[n]} | `{c}` | {x} |')
def games():
    L = [k for k in GAMES if k != 'SU']; has = {k: names(path_of(k)) for k in L}; order = [n for n in SHARED if any(n in has[k] for k in L)]
    for part in (L[1:7], L[7:14], L[14:]):
        print('\n| Name | ' + ' | '.join(ROM[k]['title'] for k in part) + ' |\n' + '|---' * (len(part) + 1) + '|')
        for n in order:
            if any(n in has[k] for k in part): print(f'| `{n}` | ' + ' | '.join(cell(k, n) for k in part) + ' |')
    print('\nOnly in Bandit Kings:', ', '.join(f'`{n}`' for n in order if [k for k in L if n in has[k]] == ['BK']))
def own(key):
    """the names in `read` that are not in the library, in the order of their addresses"""
    k, size = rom(path_of(key)); return sorted((n for n in ROM[key].get('read', {}) if n not in SHARED), key=lambda n: offset(ROM[key]['read'][n], size))
def pairs():
    print('## Names that several games use\n\n| Name | What it does |\n|---|---|')
    for n, (c, x) in DATA['several'].items():
        if not n.startswith('sys_'): print(f'| `{c}` | {x} |')
    print('| `sys_...(...)` | only calls the system function of that name |')
    for p, t in DATA['pairs'].items():
        K = p.split('-'); X = t.get('names', {}); L = [n for n in own(K[0]) if n in X or n in DATA['several'] and not any(K[0] in q.split('-')[1:] for q in DATA['pairs'])]; L += [n for n in X if n not in L]
        print(f'\n## {t["title"]}\n\nRecords: {t["records"]}.\n\n| ' + ' | '.join(ROM[k]['title'] for k in K) + ' | Name | What it does |\n|' + '---|' * (len(K) + 2))
        for n in L: print('| ' + ' | '.join(cell(k, n).replace(' r', '') for k in K) + f' | `{X[n][0] if n in X else n}` | {X[n][1] if n in X else "see above"} |')
def check():
    bad = []
    for k, r in ROM.items():
        try: p = path_of(k)
        except StopIteration: bad.append(f'{k}: no ROM with the name {r["file"]}'); continue
        if rom(p)[0] != k: bad.append(f'{k}: {r["file"]} has other checksums'); continue
        known = set(SHARED) | set(DATA['several']) | {n for q, t in DATA['pairs'].items() if r.get('of', k) in q.split('-') for n in t.get('names', {})}; seen = {}
        bad += [f'{k}: {n} has no description' for n in names(p) if n not in known]; bad += [f'{k}: {n} is in read and in found' for n in r.get('read', {}) if n in r.get('found', {})]; bad += [f'{k}: unknown name in "not": {n}' for n in r.get('not', []) if n not in SHARED]
        for n, (o, h) in names(p).items():
            if o in seen: bad.append(f'{k}: {seen[o]} and {n} are at the same address')
            seen[o] = n
    print('\n'.join(bad) or f'{len(ROM)} ROMs, all checksums right; {sum(len(r.get("read", {})) + len(r.get("found", {})) for r in ROM.values())} names with an address, no mistakes'); return bool(bad)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]; W = {'games': games, 'pairs': pairs, 'check': check}
    if len(a) > 1 or a and a[0] not in W: sys.exit(__doc__)
    sys.exit(W[a[0]]() if a else library())
