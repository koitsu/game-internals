"""Checks koeiformats.py and koeirun.py in MesenCE: every game prints texts of its own and draws portraits, and the screen is compared with what koeirun.py says;
`records` fills a record with known numbers, the game draws its status screen, and the numbers must stand in the places that the code gives.
Then the save routines of the games write a game, and the file must have the form that README-data.md gives; the load routines must take it, and refuse it when one byte is wrong.
`events` tries the good and bad events after every third order in Gemfire and Royal Blood.

  python koeidatatest.py screen|save|records|events [ROM ...]        ROM: two letters (koeimatch.py); three emulators at a time
"""
import sys
import koeitest as K
from koei import options
w = K.w
from koeinames import GAMES
from koeiformats import Game, SAVES, check_save
from koeirun import Cpu
PPU, C = 'nesPpuMemory', 'nesMemory'; K.emulate.__defaults__ = (15, False)          # seconds: a Lua error would else cost 50
# portrait routines: PRG offset, arguments; ('place', address, value) = written to memory first
FACES = {'RB': (0x3db3b, [(4, 14, 0x60ad + 10 * n) for n in (0, 5)]), 'S2': (0x24e, [(4, 14, n) for n in (1, 140, 205, 0x8123)]), 'SG': (0x3cf92, [(4, 14, 1)], (0x78db, [3, 0])), 'BF': (0x74174, [(4, 14, n) for n in (2, 80, 0x8123)]),
         'GH': (0x60660, [(4, 14, n) for n in (0, 7)]), 'IS': (0x496, [(4, 14, n) for n in (3, 60)]), 'EJ': (0x1f6, [(4, 14, n) for n in (2, 9, 0x8123)]), 'DJ': (0x46049, [()], (0x738a, [4, 14, 5, 0])), 'GK': (0x28003, [(n, 0) for n in (0, 40)])}
FACES.update({'GF': (0x3dbac, [(4, 14, 0x60ad + 10 * n) for n in (0, 5)]), 'ZB': (0x3e73b, [(2, 3)], (0x6f5b, [60, 0])), 'NA': (0x3e76f, [(2, 3)], (0x6f5b, [60, 0])), 'R2': FACES['S2'], 'N2': FACES['SG'], 'EU': FACES['EJ'], 'UW': FACES['DJ'], 'GU': FACES['GK']})
RIGHT = {'RB': 0x6820, 'GF': 0x6820, 'SU': 0x7996, 'BK': 0x79a4, 'BF': 0x7d50, 'GH': 0x7753, 'DJ': 0x728c, 'UW': 0x728c, 'EJ': 0x7b61, 'EU': 0x7b61, 'S2': 0x7c8a, 'R2': 0x7c92, 'SG': 0x7b74, 'N2': 0x7b74, 'IS': 0x7a48}       # right edge of the text window; with 0 every letter goes to a new line
def banks(s, c, f):
    """the script puts the banks of routine f in place; the answer is the address"""
    a = c.bank(f)
    if a < 0xc000:
        if c.mmc1: s.sys(23, c.win[0] >> 1)
        else: s.sys(3, 1, c.win[0] | 0x80); s.sys(3, 2, c.win[1] | 0x80)
    return a
def script(k):
    g = Game(k); c = Cpu(GAMES[k]); s = K.S(GAMES[k], c.sysc); f = c.group; s.org, s.room = (0x7800, 0x600) if k == 'GH' else (0x6200, 0x600)        # in the table of people: the printers have variables from $681C on
    if f == 'E': s.before = 'emu.write(0x5113, 0, M); emu.write(0x90, 0, M)'
    s.before += ' for a = 0x6000, 0x7fff do emu.write(a, 0, M) end'                # as in koeirun.py: without this the memory holds chance values
    wait = lambda n=3: s.sys(17 if f == 'F' else 18, n) if f in 'EF' else [s.sys(14 if f == 'D' else 19) for _ in range(n)]
    return g, c, s, wait
def samples(g, n=8):
    """texts without commands that move or wait, spread over the game"""
    T, *_ = g.texts(); L = []
    for o, z in sorted(T.items()):
        t, bad, e = g.text(o)
        if not bad and 6 <= e - o <= 44 and '%' not in t and '{' not in t and t.count('/') < 3 and max(map(len, t.split('/'))) <= 26 and len(t) > 5: L.append((o, z, bytes(g.d[o:e]) + b'\0', t))
    return L[::max(1, len(L) // n)][:n]
def screen(k):
    g, c, s, wait = script(k); f = c.group; kind = 5 if f in 'ABC' else 6 if f == 'D' else 7; top = 0
    def clear(): s.sys(5, 0, 0xfe) if kind == 5 else s.sys(kind, 0, 0xfe, 0); wait(CLEAR)
    def look(name):
        """everything that koeirun.py saw drawn must be in the name table"""
        M = {}
        for no, a, L in c.log:
            if not L: continue
            if no == 20: x, y, wd = a[1], a[2], a[3] - a[1] + 1
            elif no in (8, 9): x, y, wd = a[0], a[1], a[2]
            else: continue
            for i, t in enumerate(L[0]): M[y + i // wd, x + i % wd] = t
        if not M: print(k, name, 'nothing drawn'); return
        wait(4); rows = sorted({y for y, x in M}); q = []; want = ''
        for y in rows:
            xs = sorted(x for yy, x in M if yy == y); q.append((PPU, 0x2000 + 32 * y + xs[0], xs[-1] - xs[0] + 1)); want += ''.join('%02x' % M[y, x] if (y, x) in M else '..' for x in range(xs[0], xs[-1] + 1))
        s.expect(name, want, *q)
    loc = next((g.N[n] for n in ('locate', 'locate_safe') if n in g.N), None); z = None
    if k in RIGHT: s.poke(RIGHT[k], [30]); c.put(RIGHT[k], [30])
    L = samples(g) + [(0, 1, b'\x1bB0AB\0', 'ESC B: the digit is printed too')] * (k in ('S2', 'R2'))
    for o, kind2, b, t in L:
        pr = next(g.N[n] for n in (('print_kanji', 'print_mode', 'print') if kind2 == 2 else ('print', 'print_mode', 'print_kanji')) if n in g.N); arg = (0x7000 + top,) + ((kind2 - 1 if kind2 else 0,) if pr == g.N.get('print_mode') else ())
        if top + len(b) > 256: break
        s.data[top:top + len(b)] = b; c.ramb = 0; c.put(0x7000 + top, b); top += len(b); clear(); c.log.clear(); adr = lambda p: 0xc000 + (p & 0x3fff)
        if loc: s.call(adr(loc), 3, 6); c.call(loc, 3, 6)
        else: s.poke(0x681c, [3, 6]); c.put(0x681c, [3, 6])
        s.call(adr(pr), *arg); c.call(pr, *arg); look(f'text {o:05X} {t}')
    if k in FACES:
        fo, A, *pre = FACES[k]
        for p in pre: s.poke(*p); c.put(*p)
        for a in A:
            clear(); c.log.clear(); ad = banks(s, c, fo); s.call(ad, *a); c.call(fo, *a)
            if c.mmc1:
                v = min(x[1][2] for x in c.log if x[0] == 1); wait(); s.expect(f'portrait {a}', bytes(c.vram[v:v + 480]).hex(), (PPU, v, 480))
            else: look(f'portrait {a}')
    R = K.run(s, 'data' + k); T = list(K.compare(s, R)); print([R[n][0] for n in R if isinstance(n, int)]) if DEBUG else None; ok = sum(x[1] for x in T); TOTAL.append((ok, len(T)))
    print(f'{k}: {ok} of {len(T)} ok' + ''.join(f'\n   {n}\n      got  {x}\n      want {y}' for n, o, x, y in T if not o) + (f"\n   {R['end']}" if 'end' in R else ''), flush=True)
# status screens: (routine, arguments, [(address, bytes)], byte of the record: its value)
def known(n, words): return [0 if i - 1 in words else 20 + i for i in range(n)]
RECORDS = {'R1': (0x6dd6, (0x6012,), 0x6012, known(17, {8})), 'GF': (0x876b, (), 0x632d, known(36, {2, 4, 6}), (0x6d0c, [0x2d, 0x63])), 'N2': (0x2cc5, (0x6066,), 0x6066, known(25, {4, 6, 8, 11, 13, 15, 18, 22}), (0x6033, [0x66, 0x60])),
           'GU': (0x179ec, (1,), 0x6dcd, known(83, set(range(20, 70, 2)))),
           # one of Genchou Hishi's people, through unit 0 ($78CC)
           'GH': (0x82d6, (0x78cc, 5, 8), 0x6005, [0x41, 0x42, 0x43] + [0] * 15 + [0x97, 0x41, 0x23, 46, 0, 0, 0, 0], (0x78cc, [5, 0x60])),
           # Top Management, company 0, with the addresses of four of its tables changed to $7000, 18, 40 and 68: development and factory, sales and stock
           **{'TM' + str(n): (f, (0x65fb,), 0x7000, [x for i in range(68) for x in (i + 100, 0)], (0x6649, [0x18, 0x70, 0x40, 0x70, 0x68, 0x70])) for n, f in enumerate((0x5082, 0x50e0))}}
def record(n, **f):
    """a record of n bytes with the values 101, 102 ...; _4=1005 puts a word at byte 4, _4=[7] one byte"""
    b = [(101 + i) & 255 for i in range(n)]
    for a, v in f.items(): i = int(a[1:]); v = v if isinstance(v, list) else [v & 255, v >> 8]; b[i:i + len(v)] = v
    return b
# Ishin: person 3; Romance II: a general (name 5) with his province and his ruler (name 9); Gemfire: a person; Nobunaga II: the whole fief screen; Bushou: the numbers of a region; Suikoden and Bandit Kings: the numbers of a region
RECORDS |= {'IS': (0x120d1, (3,), 0x6005, record(15, _5=1106, _8=0x1102, _10=[50, 51, 52], _14=[2]) * 8, (0x7999, record(6, _0=1201, _5=[3]) * 8)),
            'R2P': (0xea4e, (0x73f4, 0x6031), 0x6031, record(21, _0=0, _2=[0, 0], _7=[0], _12=1013, _14=1015, _17=[3], _19=5) + record(21, _0=0, _2=[0, 0], _7=[0], _19=9), (0x71d4, [0x46, 0x60]), (0x73f4, record(25, _0=0, _2=0x6031, _4=0, _6=0, _14=[0, 255, 0, 0]))),
            'GFP': (0xe0d6, (0x60ad,), 0x60ad, record(10, _0=0, _5=[0, 0, 1, 255])),
            'N2F': (0x20b8d, (), 0x6066, record(25, _0=0x6ad8, _2=0, _4=305, _6=307, _8=309, _11=312, _13=314, _15=1016, _18=319, _20=0x6403, _22=0x6ad8, _24=[0]), (0x6033, [0x66, 0x60]), (0x6ad8, record(14, _0=0, _7=[1, 0], _13=[4]))),
            'BF': (0xf41f, (0x6007,), 0x6007, record(32, _0=0, _2=0, _4=305, _6=307, _8=309, _11=312, _14=315, _17=318, _22=0, _24=325, _26=327, _30=[0, 0])),
            **{k: (o, (0x733a,), 0x733a, record(24, _0=0, _2=0, _4=0, _6=1007, _8=1009, _10=311, _12=313, _21=[0], _22=0)) for k, o in (('SU', 0x27c1), ('BK', 0x27c6))}}
def khan(k, place, name):
    """screens of Genghis Khan: country, its governor, children, princes, the two pages of orders. The people lie at $7000, the orders at $7050"""
    w = lambda *v: [x for n in v for x in (n & 255, n >> 8)]; who = lambda age, *v: [0x41, 0x42, 0x43] + [0] * (name - 3) + [age] + w(*v)
    man = who(44, 141, 142, 143, 144, 145, 146) + [1] + w(1) + [0, 101]; kids = who(9, 150, 1, 1) + who(10, 150, 0, 1) + [0]; princes = man[:-2] + who(45, 151, 152, 153, 154, 155, 156) + [0] + w(1) + [0]
    land = [x for i in range(10) for x in (i % 3, i + 1)] + w(*range(120, 145)) + [0] * 11 + w(0x7000); orders = w(1) + [45] + w(1, 0, 1, 0) + [2, 6, 7] + w(1, 0) + [8]; L = 0x7000
    return {'C': (place[0], (place[6],), place[6], land, (L, man)), 'G': (place[1], (place[6],), place[6], land, (L, man)), 'K': (place[2], (L,), L, kids), 'P': (place[3], (L,), L, princes),
            **({'O': (place[4], (place[6], 0x7050), 0x7050, orders), 'E': (place[5], (0x7050,), 0x7050, orders)} if place[4] else {})}
for k, v in {'GU': khan('GU', (0x3e91e, 0x3eb6d, 0x3e1d7, 0x3eacd, 0x945b, 0x9541, 0x6dcd), 13), 'GK': khan('GK', (0x3e8a0, 0x3eada, 0x3e20c, 0x3ea38, 0, 0, 0x6e13), 14)}.items(): RECORDS.update((k + n, x) for n, x in v.items())
def records(name):
    k = name[:2]; g, c, s, wait = script(k); f = c.group; kind = 5 if f in 'ABC' else 6 if f == 'D' else 7; fo, A, at, B, *pre = RECORDS[name]
    if k == 'GH': s.org = 0x6200                                                # its units lie there too
    if name[2:] and k in ('GU', 'GK'): s.org, s.room = 0x7200, 0x480           # in the table of countries
    if k == 'GF': s.org = 0x7200                                                # its record lies where our script would be
    if k in RIGHT: pre.append((RIGHT[k], [30]))
    for p in [(at, B)] + pre: s.poke(*p); c.put(*p)
    s.sys(*((5, 0, 0xfe) if kind == 5 else (kind, 0, 0xfe, 0))); wait(4); c.log.clear(); ad = banks(s, c, fo); s.call(ad, *A); c.call(fo, *A, offset=True); wait(6); s.expect('screen', '', (PPU, 0x2000, 960))
    M = {}
    for no, a, L in c.log:
        if L and no in (8, 9, 20):
            x, y, wd = (a[1], a[2], a[3] - a[1] + 1) if no == 20 else a[:3]
            for i, t in enumerate([a[4]] * len(L[0]) if kind == 7 and no == 8 else L[0]): M[y + i // wd, x + i % wd] = t & 255        # 8 is "fill" in the newer engines
    R = K.run(s, 'rec' + name); got = bytes.fromhex(R[1][1][0]) if 1 in R and R[1][1] else b''; same = sum(got[y * 32 + x] == t for (y, x), t in M.items() if got and y * 32 + x < 960)
    print(f'{name}: {same} of {len(M)} tiles the same' + (f"; {R['end']}" if 'end' in R else ''), flush=True); TOTAL.append((int(same == len(M) > 20), 1))
# Gemfire and Royal Blood: what happens in a region after its third order (Gemfire 05DBF, Royal Blood 05CE0)
EVENTS = {'GF': 0x5dbf, 'RB': 0x5ce0}
def events(k, seeds=range(1, 13)):
    """30 regions of a computer's family, balance of orders 1, 2, 3, -1, -2, -3, 0 in turn; every eighth has had only 2 orders. The game's random numbers start with a seed of ours, so MesenCE and koeirun.py must agree in every byte"""
    w = lambda v: [v & 255, v >> 8 & 255]; n = same = 0; seen = {}
    for seed in seeds:
        g, c, s, wait = script(k); s.org = 0x7200; L = []; bal = [(1, 2, 3, -1, -2, -3, 0)[i % 7] for i in range(30)]; cnt = [2 if i % 8 == 7 else 3 for i in range(30)]
        for i in range(30): L += [0, 0] + w(300) * 3 + [50, 50, 50] + w(bal[i]) + [cnt[i], 5, 0] + [255, 0, 0, 0] * 5
        men = [x for i in range(64) for x in w(0x60ad + 10 * (i + 1) if 7 <= i < 12 else 0) + [60, 60, 60, 0, 5, 1 if i == 7 else 2, 255, 0]]
        put = [(0x6028, [255, 255]), (0x6035 + 20, [3, 7, 0, 0]), (0x60ad, men), (0x632d, L), (0x6800, list((seed * 2654435761 & 0xffffffff).to_bytes(4, "little")))]
        for a, b in put: c.put(a, b); s.before += ''.join(f' emu.write({a + i}, {x}, M)' for i, x in enumerate(b))
        ad = banks(s, c, EVENTS[k])
        for i in range(30): s.call(ad, 0x632d + 36 * i); c.call(EVENTS[k], 0x632d + 36 * i)
        looks = [(0x60ad, 640), (0x632d, 1080), (0x6800, 4)]; want = [c.peek(*q) for q in looks]; s.expect('events', ''.join(x.hex() for x in want), *[(C, *q) for q in looks])
        R = K.run(s, f'ev{k}{seed}'); (_, ok, got, _), = K.compare(s, R); n += 1; same += ok
        if not ok: print(k, 'seed', seed, 'DIFFERENT', R.get('end', '')); continue
        new = bytes.fromhex(got)[640:1720]
        for i in range(30):
            a, b = bytes(L[36 * i:36 * i + 36]), new[36 * i:36 * i + 36]; q = seen.setdefault('only 2 orders' if cnt[i] == 2 else bal[i], [0, 0]); q[0] += 1; q[1] += a[:11] != b[:11] or a[16:] != b[16:]
    TOTAL.append((same, n)); print(f'{k}: {same} of {n} runs the same. Regions in which something changed (not counting people): ' + ', '.join(f'balance {x}: {q[1]} of {q[0]}' if x != 'only 2 orders' else f'{x}: {q[1]} of {q[0]}' for x, q in sorted(seen.items(), key=lambda z: str(z[0]))), flush=True)
# saved games. 'sum': the 6502 routine "copy and check" of the game (PRG offset), [(bank of cartridge RAM, last address)]; 'script': the script routines that save and load, their arguments (Genghis Khan II: place 0 of saving is place 1 of loading),
# the format itself is in koeiformats.py: SAVES
SUM = {'SG': (0x3da4a, [(1, 0x78d1)]), 'N2': (0x3dadf, [(1, 0x78d1)]), 'EJ': (0x1d15, [(1, 0x7683)]), 'EU': (0x1d60, [(1, 0x7685)]), 'S2': (0x20c03, [(3, 0x7859), (2, 0x7dac)]), 'R2': (0x20d03, [(3, 0x7858), (2, 0x7dac)])}
SCRIPT = {'GH': (0x68a12, 0x687e7, (0,), (1,)), 'GK': (0xdef, 0x16b1, (), ()), 'GU': (0xddf, 0x16b4, (), ()),
          'S1': (0x95d0, 0x55a, (), ()), 'R1': (0x9369, 0x54b, (), ()),
          'ZB': (0x239b, 0x221, (), ()), 'NA': (0x23aa, 0x21e, (), ()),
          'TM': (0x3d86c, 0x45e, (1,), ()), 'RB': (0xc8e6, 0xc92b, (), ()), 'GF': (0xc995, 0xc9dc, (), ()), 'DJ': (0x3c901, 0x4744, (), ()), 'UW': (0x3c942, 0x4737, (), ()),
          'IS': (0x16f6a, 0x4c39, (), ()), 'BF': (0xc7aa, 0x8022, (), ())}
NOSUM = ('RB', 'GF', 'DJ', 'UW', 'IS', 'BF')            # games without a sum: a changed byte must come back as it is
AT = {'TM': 0x6110, 'RB': 0x6110, 'GF': 0x6110}         # the byte that is watched, where $6F00 is not part of the saved game; (its place in the bank: SLOT)
WORK = {'BF': 2, 'DJ': 5, 'UW': 5, 'IS': 5}             # the bank of cartridge RAM that these games work in while the save routines run (the others: 0)
SLOT = {'TM': 0x1110, 'RB': 0x1110, 'GF': 0x1110}
DUMP = r'''
local tick = 0
local DONE = false           -- QUITS: these games ask next whether to stop playing; once the saved game is there, the answer is B (no)
if QUITS then emu.addEventCallback(function() if not DONE and emu.read((BANK * 8192 + MARKAT) % emu.getMemorySize(emu.memType.nesSaveRam), emu.memType.nesSaveRam) == 75 then DONE = true end end, emu.eventType.endFrame) end
emu.addEventCallback(function() tick = tick + 1; if PULSE and tick % 16 < 6 then emu.setInput(DONE and {b = true} or tick % 32 < 16 and {a = true} or {right = RIGHTKEY, left = LEFTKEY}, 0, 0) end end, emu.eventType.inputPolled)
local T, O = {}, BANK * 8192
emu.addMemoryCallback(function(a, v)
  if v == 1 then                                       -- one chip with all banks, or two chips of 8K: then the saved game is in the one that the game does not see now
    for _, t in ipairs({"nesSaveRam", "nesWorkRam"}) do local ok, n = pcall(emu.getMemorySize, emu.memType[t]); if ok and n > 0 then T[#T + 1] = {t, n} end end
    local p = T[1]
    if #T == 2 then O = 0; emu.write(ATCPU, 0x11, M); if emu.read(ATCPU & 0x1fff, emu.memType[T[1][1]]) == 0x11 then p = T[2] end end
    T = emu.memType[p[1]]; local h = {} for i = 0, 8191 do h[#h + 1] = string.format("%02x", emu.read(O + i, T)) end print("W " .. p[1] .. " " .. table.concat(h))
  end
  if v == 2 or v == 3 then local q = v == 2 and SLOT or MARKAT; emu.write(O + q, emu.read(O + q, T) ~ 1, T) end
end, emu.callbackType.write, 0x7FF0, 0x7FF0)
'''
def save(k):
    """save, clear a byte, load, damage a byte of the saved game, load again, damage the mark, load again"""
    if k in SUM: fo, parts = SUM[k]
    elif k in SCRIPT: parts = [None]
    else: return
    for i, part in enumerate(parts):
        spec = SAVES[k][i]; bank, mark = spec[0], spec[2]
        g, c, s, wait = script(k); at, slot = AT.get(k, 0x6f00), SLOT.get(k, 0xf00); s.poke(at, [0x5a]); ans = 0x7ff4; check = k != 'GH'; again = k in ('ZB', 'NA', 'RB', 'GF')            # these show a message and ask again and again: the routine does not come back
        if k == 'GH': s.poke(0x7742, [0xef, 0x0d])                                     # the mark comes with the start data
        if k in ('RB', 'GF'): s.poke(0x6765, b'KOEI')
        if k in ('EJ', 'EU'): s.poke(mark & 0x1fff | 0x6000, spec[3])
        if k in ('ZB', 'NA'): s.poke(0x6f61, [1, 0]); s.poke(0x7fd3, [2, 0])           # the bank to save to; controller 1 answers
        if k in RIGHT: s.poke(RIGHT[k], [30])
        if k in WORK: s.before = s.before.replace('emu.write(0x5113, 0, M); emu.write(0x90, 0, M)', f'emu.write(0x5113, {WORK[k]}, M); emu.write(0x90, {WORK[k]}, M)')
        if part:
            bank, last = part; size = last - 0x6003; ad = banks(s, c, fo); do = lambda load: s.call(ad, load, 1, bank, *((0x8004, 0x6004) if load else (0x6004, 0x8004)), size); good = '0200'; bad = '0000'; none = '0100'          # 0 damaged, 1 nothing saved, 2 good
            do(0)
        else:
            sa, lo, arg, load_arg = SCRIPT[k]; good = '0100'; bad = '0000|ffff'; none = bad; do = lambda load: s.call(banks(s, c, lo), *load_arg); s.call(banks(s, c, sa), *arg)
        s.mark('saved'); s.poke(at, [0]); do(1); s.store(ans); good = 'ff00' if k in ('RB', 'GF') else good; s.expect('loaded: good' + ', and the byte is back' * check, good + '5a' * check, (C, ans, 2), *([(C, at, 1)] if check else []))
        s.poke(at, [0]); do(1); s.store(ans); s.expect('one byte wrong: taken all the same', good + '5b', (C, ans, 2), (C, at, 1)) if k in NOSUM else s.expect('one byte wrong: refused', bad, (C, ans, 2))
        if not again: do(1); s.store(ans); s.expect('mark wrong: refused', none, (C, ans, 2))
        R = K.run(s, f'save{k}{bank}', f'BANK = {bank}; MARKAT = {mark & 0x1fff}; PULSE = {"true" if not part else "false"}; RIGHTKEY = {"true" if k in ("ZB", "NA") else "false"}; LEFTKEY = {"true" if k == "TM" else "false"}; QUITS = {"true" if k in ("DJ", "UW") else "false"}\n' + DUMP.replace('ATCPU', str(at)).replace('SLOT', str(slot)), 2500); T = list(K.compare(s, R)); tag = f'{k}, bank {bank}'
        if again and 'end' in R: n, o, x, y = T[-1]; T[-1] = (n + ', asks again', x is None, x, y); del R['end']
        if not R['writes']: print(tag, 'NOT SAVED', R.get('end')); TOTAL.append((0, 1)); continue
        chip, h = R['writes'][0].split(); m = bytes.fromhex(h); form = [*check_save(m, spec), m[slot] == 0x5a]
        form2 = [x for x in form if x is not None]; TOTAL.append((sum(form2) + sum(x[1] for x in T), len(form2) + len(T)))
        print(f'{tag} ({chip}): mark {form[0]}, sum {'none' if form[1] is None else form[1]}, byte in place {form[2]}; ' + '; '.join(f'{n}: {"ok" if o else f"got {x}, expected {y}"}' for n, o, x, y in T) + (' ' + R['end'] if 'end' in R else ''), flush=True)
TOTAL = []; DEBUG = 0; CLEAR = 4
def main():
    p = options(__doc__); p.add_argument('what', choices=['screen', 'save', 'records', 'events']); p.add_argument('roms', nargs='*', metavar='ROM'); opt = p.parse_args(); sys.stdout.reconfigure(encoding='utf-8')
    with K.keep_saves(): K.parallel([lambda k=k: {'screen': screen, 'save': save, 'records': records, 'events': events}[opt.what](k) for k in opt.roms or {'records': RECORDS, 'events': EVENTS}.get(opt.what, GAMES)])
    print('together', sum(a for a, b in TOTAL), 'of', sum(b for a, b in TOTAL))
if __name__ == '__main__': main()
