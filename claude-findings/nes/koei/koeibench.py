"""Test bench for Koei's script instructions: runs small scripts on the real interpreter of a ROM in MesenCE and compares with koeisim.py.

  python koeibench.py "ROM start" ...      one or more games;  `all` = every Koei ROM image
  options:  --plain   compare with the plain documented meaning, without the known quirks (koeisim.QUIRKS)
            --v       an example for every difference, also for the side effects
How: the game runs 150 frames, then its NMI handler is replaced (in the emulator's memory only) by `jmp $0400`. There a loop in RAM runs one test
script after the other through the ROM's own interpreter. Compared after every script: A, B (32 bits each), stack, frame, the place in the script
(= which way a jump went) and all of $0500-$07FF. Results are printed per instruction; "side effects" are changes of B or of the upper halves
that the plain meaning does not mention.
"""
import sys, random, collections
from koei import Rom, OP, OP32, koei_roms, rom_file, options
from koeitest import emulate, w
from koeisim import Machine

SP = 0x0780; CODE = 0x500; SUB = 0x5c0; DUMP = 0x420; LOAD = 0x430; D1 = 0x640; D2 = 0x680
PAT = bytes((i * 37 + 11) & 255 for i in range(0x300))
E16 = [0, 1, 2, 3, 7, 15, 16, 17, 100, 255, 256, 257, 1000, 0x7fff, 0x8000, 0x8001, 0x8103, 0xff00, 0xfffb, 0xfffe, 0xffff]
E32 = [0, 1, 2, 7, 1000, 0x7fff, 0x8000, 0xffff, 0x10000, 100000, 0x7fffffff, 0x80000000, 0x80000001, 0xfffffffb, 0xffffffff, 0xffff0000]
SH32 = [0, 1, 2, 7, 8, 15, 16, 31, 32, 33, 255, 0xffffffff]           # not 0x80000000: it would shift 2^31 times
HI = 0x5a3c0000; HB = 0x1be70000                      # known upper halves, to see whether 16 bit instructions touch them

def cases():
    """(name, code after LOAD, A, B, pokes, size of locals)"""
    rnd = random.Random(1); T = []
    def t(name, code, A=0x1234, B=0x5678, pokes=(), loc=24): T.append((name, bytes(code), A, B, list(pokes), loc))
    def a16(name, code, **k): t(name, code, HI | 0x1234, HB | 0x5678, **k)
    for c in range(0x80): a16('%02X' % c, [c])
    for c in range(0x81, 0x89):
        for off in (-2, -24, -60, 11, 13, 40, 0): a16('%02X' % c, bytes([c]) + (w(off)[:1] if c & 1 else w(off)), loc=70)
        if not c & 1: a16('%02X' % c, bytes([c]) + w(-200), loc=210)
    for c in range(0x89, 0x91):
        for v in E16: a16('%02X' % c, bytes([c]) + (w(v)[:1] if c & 1 else w(v)))
    for c in range(0xa0, 0xa4):
        for off in (-1, -24, -61, 11, 12): a16('%02X' % c, bytes([c]) + w(off), loc=70)
    for c in range(0xa4, 0xac):
        for p in (D1, D1 + 1, 0x6ff): a16('%02X' % c, bytes([c]) + w(p))
    for n in (0, 1, 5, 100): t('AD', b'\xad' + w(n), HI | D1, HB | 0x6b0)
    t('AD', b'\xad' + w(300), HI | 0x530, HB | 0x540); t('AD', b'\xad' + w(256), HI | 0x540, HB | 0x530)
    for n in (2, 4, 20, 127, 128, 254): a16('AE', b'\xae' + w(n)[:1])
    for n in (2, 4, 20, -10, 200): a16('AF', b'\xaf' + w(n))
    for c in (0xb0, 0xd3):
        for p in (D1, 0x6ff): t('%02X' % c, [c], HI | p, HB | 0x5678)
    for c in (0xb1, 0xd4):
        for v in E16: t('%02X' % c, b'\x8e' + w(D1) + bytes([c]), HI | v, HB | 0x5678)
    for v in E16:
        t('B3', [0xb3], HI | v, HB); t('B4', b'\x8e' + w(v) + b'\xb4', HI, HB | 0x777)
        for c in (0xca, 0xcb, 0xcc, 0xd0, 0xd1, 0xd2, 0xcd, 0xb2): t('%02X' % c, [c], HI | v, HB | 0x5678)
    for c in [0xb5, 0xb6, 0xb8, 0xb9, 0xba, 0xbb, 0xbc, 0xbd, 0xbe, 0xbf, 0xda, 0xdb, 0xdc] + list(range(0xc0, 0xca)):
        for a in E16:
            for b in E16: t('%02X' % c, [c], HI | a, HB | b)
        for _ in range(60): t('%02X' % c, [c], HI | rnd.randrange(65536), HB | (rnd.randrange(65536) if not 0xbd <= c <= 0xbf else rnd.randrange(20)))
    base = CODE + 8                                    # address of the instruction under test
    end = b'\xac' + w(DUMP)
    for c in (0xd6, 0xd7, 0xd8):
        for a in (0, 1, 0x100, 0x8000): t('%02X' % c, bytes([c]) + w(base + 9) + end + end, HI | a, HB)
    for c in (0xe6, 0xe7, 0xe8):
        for a in (0, 1, 0x100, 0x8000): t('%02X' % c, bytes([c, 3]) + end, HI | a, HB); t('%02X' % c, bytes([c, 130]) + end + b'\xb2' * 127, HI | a, HB)
    for c in (0xe3, 0xe4, 0xe5):
        for a in (0, 1, 0x100, 0x8000): t('%02X' % c, b'\xd6' + w(base + 6) + end + bytes([c, 256 - 5]), HI | a, HB); t('%02X' % c, b'\xd6' + w(base + 133) + end + b'\xb2' * 127 + bytes([c, 256 - 132]), HI | a, HB)
    for lo in (0, 5, -3, 0x7ffe):
        k = 3; code = b'\xd5' + w(-lo) + w(k) + b''.join(w(base + 13 + 3 * i) for i in range(4)) + end * 3
        for a in (lo - 1, lo, lo + 1, lo + 2, lo + 3, lo + 300): t('D5', code, HI | a & 0xffff, HB)
    vals = [7, 0x107, 0xffff, 0, 0x700]
    code = b'\xd9' + w(5) + b''.join(w(v) + w(base + 25 + 3 * i) for i, v in enumerate(vals)) + w(base + 25 + 15) + end * 5
    for a in vals + [1, 0x7ff, 0xff07]: t('D9', code, HI | a, HB)
    t('D9', b'\xd9' + w(0) + w(base + 8) + end, HI, HB); t('D9', b'\xd9' + w(300) + b''.join(w(i) + w(0x400) for i in range(1, 30)), HI | 0, HB) if 0 else None
    for c in (0xde, 0xdf):
        for off in (-2, -24, 11, 300): a16('%02X' % c, bytes([c]) + w(off))
    for c in (0xe0, 0xe1, 0xe2):
        for wd, f in ((1, 0), (1, 15), (1, 8), (3, 0), (3, 5), (3, 6), (4, 12), (8, 0), (8, 8), (8, 4), (12, 2), (15, 1), (16, 0)):
            for v in (0, 0xffff, 0x5a5a, 0xa5a5, 0x1234):
                for x in ((0x1234,) if c < 0xe2 else (0, 0xffff, 0xa5c3)): t('%02X' % c, [c, wd, f], HI | (D1 if c < 0xe2 else x), HB | (D1 if c == 0xe2 else 0x5678), [(D1, w(v))])
    sub = lambda I: bytes([0x20]) + w(I) + w(-4) + bytes([0x0c, 0x1d, 0xbc, 0x2b, 0x2c, 0x67, 0x3a, 0xcf])   # answer arg1-arg2, kept in v-2 and arg1
    for a, b in ((9, 4), (4, 9), (0x8000, 1)):
        p = b'\x8e' + w(b) + b'\x8e' + w(a)
        t('AC+CF', p + b'\xac' + w(SUB) + b'\xae\x04', HI, HB, [(SUB, sub)])
        t('DD+CF', p + b'\x8a' + w(SUB) + b'\xdd\xaf\x04\x00', HI, HB, [(SUB, sub)])
        t('E9+CF', p + b'\xe9' + w(SUB) + b'\x04', HI, HB, [(SUB, sub)])
        t('EA+CF', p + b'\x8a' + w(SUB) + b'\xea\x04', HI, HB, [(SUB, sub)])
    # 32 bits
    def L(n, *x): return bytes([0xb7, n]) + b''.join(x)
    for n in [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 0x1e, 0x22, 0x23, 0x24, 0x29, 0x2a, 0x2b, 0x2c, 0x2e, 0x2f]:
        for a in E32:
            for b in E32: t('B7 %02X' % n, L(n), a, b)
        for _ in range(60): t('B7 %02X' % n, L(n), rnd.getrandbits(32), rnd.getrandbits(rnd.choice((8, 16, 32))))
    for n in (0x1f, 0x20, 0x2d):
        for a in E32 + [0xdeadbeef]:
            for b in SH32: t('B7 %02X' % n, L(n), a, b)
    for n in (5, 0x14, 0x1a, 0x1b, 0x1c, 0x1d, 0x21, 0x25, 0x26, 0x27, 0x28):
        for a in E32 + [0xff, 0xffffff, 0x100, 0xfffffe]: t('B7 %02X' % n, L(n), a, 0x11223344)
    for n in range(0xc, 0x10):
        for off in (-4, -24, 11, 0x20): t('B7 %02X' % n, L(n, w(off)), 0x89abcdef, 0x11223344)
    for n in range(0x10, 0x14):
        for p in (D1, D1 + 3): t('B7 %02X' % n, L(n, w(p)), 0x89abcdef, 0x11223344)
    t('B7 15', L(0x14) + L(0x15), 0x89abcdef, 0x11223344); t('B7 15', L(0x15), 0x89abcdef, 0x11223344)
    t('B7 16', L(0x16), D1, 0x11223344); t('B7 16', L(0x16), HI | D2 + 1, 0x11223344)
    t('B7 17', b'\x8e' + w(D1) + L(0x17), 0x89abcdef, 0x11223344)
    for n in (0x18, 0x19):
        for v in (0, 0x12345678, 0xfffefdfc): t('B7 %02X' % n, L(n, w(v), w(v >> 16)), 0x89abcdef, 0x11223344)
    return T

def build(T, interp):
    """whole memory image $0500-$07FF before each test"""
    out = []
    for name, code, A, B, pokes, loc in T:
        m = bytearray(PAT); c = b'\x20' + w(interp) + w(-loc) + b'\xac' + w(LOAD) + code + b'\xac' + w(DUMP)
        m[0:len(c)] = c; assert len(c) < 0xc0 or not pokes, name
        for p, d in pokes:
            if callable(d): d = d(interp)
            m[p - CODE:p - CODE + len(d)] = d
        out.append(bytes(m))
    return out

LUA = r'''
local RAM, ROM = emu.memType.nesInternalRam, emu.memType.nesPrgRom
local function W(a, v) emu.write(a, v, RAM) end
local function R(a) return emu.read(a, RAM) end
local PAT = {} for i = 0, 767 do PAT[i] = (i * 37 + 11) & 255 end
local i, frame, last, cur = 0, 0, 0, nil
local function hex(a, n) local t = {} for k = 0, n - 1 do t[#t + 1] = string.format("%02x", R(a + k)) end return table.concat(t) end
local function R4(k) return emu.read32(0x500 + k, RAM) & 0xffffffff end
local function word(t, k) return t[k] | t[k + 1] << 8 | t[k + 2] << 16 | t[k + 3] << 24 end
local PW, curw, dirty = {}, {}, {}
for k = 0, 764, 4 do PW[k] = word(PAT, k); dirty[k] = true end
local function start()
  for k, b in ipairs(BOOT) do W(0x400 + k - 1, b) end
  for k, b in ipairs({0x4C, 0x00, 0x04}) do emu.write(NMI + k - 1, b, ROM) end
end
emu.addMemoryCallback(function()
  if cur then
    local t = {} for k = 0, 764, 4 do if R4(k) ~= (curw[k] or PW[k]) then dirty[k] = true
      for q = k, k + 3 do local v = R(0x500 + q); if v ~= (cur[q] or PAT[q]) then t[#t + 1] = string.format("%x:%x", 0x500 + q, v) end end end end
    print("T " .. i .. " " .. hex(2, 14) .. " " .. table.concat(t, ","))
  end
  i = i + 1; last = frame
  local s = TESTS[i]
  if not s then print("END"); cur = nil; emu.stop(0); return end
  for k in pairs(dirty) do for q = k, k + 3 do W(0x500 + q, PAT[q]) end end         -- only what the last test changed
  cur, curw, dirty = {}, {}, {}
  for p, h in s[2]:gmatch("(%x+):(%x+)") do local q = tonumber(p, 16); for b in h:gmatch("%x%x") do cur[q] = tonumber(b, 16); W(0x500 + q, cur[q]); dirty[q & ~3] = true; q = q + 1 end end
  for k in pairs(dirty) do local v = 0; for q = 3, 0, -1 do v = v << 8 | (cur[k + q] or PAT[k + q]) end; curw[k] = v end
  local k = 0 for b in s[1]:gmatch("%x%x") do W(0x3E0 + k, tonumber(b, 16)); k = k + 1 end
  W(2, 0x80) W(3, 7) W(4, 0x23) W(5, 1) W(6, 0x67) W(7, 0x45)
end, emu.callbackType.exec, 0x409, 0x409)
emu.addEventCallback(function()
  frame = frame + 1
  if frame == 150 then start() end
  if frame > 150 and frame - last > 200 and frame > 400 then print("HANG in test " .. i); emu.stop(0) end
end, emu.eventType.endFrame)
'''
BOOT = bytes.fromhex('78a9008d0020' 'a2ff9aea' '200005' '4c0604').ljust(0x20, b'\xea') + bytes.fromhex('4c0604').ljust(0x10, b'\xea') + bytes.fromhex('a207bde0039508ca10f860')

import threading                                       # (not concurrent.futures: it would load tools/dis.py instead of Python's dis)
SLOTS = threading.Semaphore(3)                          # emulators at the same time

def run(rom, T, I, jobs=3):
    """the tests in `jobs` emulators side by side"""
    L = [None] * jobs
    def go(j):
        with SLOTS: L[j] = run1(rom, T[j::jobs], I[j::jobs], j)
    th = [threading.Thread(target=go, args=(j,)) for j in range(jobs)]
    for x in th: x.start()
    for x in th: x.join()
    res = {}
    for j, (x, _) in enumerate(L): res.update({k * jobs + j: v for k, v in (x or {}).items()})
    return res, ' '.join(n for _, n in L if n)

def run1(rom, T, I, job):
    R = Rom(rom)
    nmi = R.w(len(R.d) - 6); off = len(R.d) - 0x4000 + (nmi & 0x3fff)
    if nmi < 0xc000: return None, 'NMI at %04X is not in the last bank' % nmi
    rows = []
    for (name, code, A, B, pokes, loc), m in zip(T, I):
        d = []; k = 0
        while k < 0x300:
            if m[k] != PAT[k]:
                e = k
                while e < 0x300 and m[e] != PAT[e]: e += 1
                d.append('%x:%s' % (k, m[k:e].hex())); k = e
            else: k += 1
        rows.append('{"%s","%s"}' % ((w(A) + w(A >> 16) + w(B) + w(B >> 16)).hex(), ' '.join(d)))
    lua = 'NMI=%d\nBOOT={%s}\nTESTS={%s}\n' % (off, ','.join(map(str, BOOT)), ',\n'.join(rows)) + LUA
    q = emulate(lua, R.file, 'bench_%08x_%d' % (hash(rom) & 0xffffffff, job), 60, OPT.raw)
    if OPT.raw: print(job, q.returncode, len(q.stdout), q.stdout[:600], q.stderr[:300])
    res = {}; note = '' if 'T ' in q.stdout else 'no output from MesenCE (a Lua error is silent, or $0409 was never reached) '
    for l in q.stdout.splitlines():
        if l.startswith('T '): _, n, z, *x = l.split(' '); res[int(n) - 1] = (bytes.fromhex(z), x[0] if x else '')
        elif l.startswith(('HANG', 'Error', 'LUA')) or 'rror' in l: note += l + ' '
    return res, note

def sim(t, m, interp, real):
    name, code, A, B, pokes, loc = t; mem = bytearray(0x10000); mem[CODE:CODE + 0x300] = m
    M = Machine(mem, interp, real); M.sp = SP; M.fp = 0x123; M.ip = 0x4567
    def load(s): s.A, s.B = A, B
    M.native[LOAD] = load; M.enter(CODE); M.w16(M.fp, 0x40c); M.ignore.clear(); how = M.run(DUMP)
    ch = {a: mem[a] for a in range(CODE, CODE + 0x300) if mem[a] != m[a - CODE]}
    return how, M, ch

def main():
    global OPT; p = options(__doc__); p.add_argument('roms', metavar='ROM', nargs='+', help='beginnings of file names, or `all`')
    p.add_argument('--plain', action='store_true', help='compare without the known quirks'); p.add_argument('--v', action='store_true', help='an example for every difference')
    p.add_argument('--raw', action='store_true', help='show what MesenCE prints, and keep the Lua files'); OPT = p.parse_intermixed_args()
    sys.stdout.reconfigure(encoding='utf-8'); a = OPT.roms; real = not OPT.plain; T = cases()
    if a != ['all']:
        for n in a: rom_file(n)                         # a wrong name ends the script here
    ref = None
    roms = list(koei_roms()) if a == ['all'] else a
    if a == ['all']: roms.sort(key=lambda n: not n.startswith('Suikoden'))          # Suikoden first: the others are compared with it
    done = {}
    def go(n): done[n] = run(n, T, build(T, Rom(n).interp), 1 if len(roms) > 2 else 3)
    th = [threading.Thread(target=go, args=(n,)) for n in roms]
    for x in th: x.start()
    for rom, x in zip(roms, th):
        x.join(); R = Rom(rom); I = build(T, R.interp); res, note = done[rom]
        if res is None or not res: print(f'## {rom[:60]}: NOT RUN {note}'); continue
        bad = collections.OrderedDict(); side = collections.OrderedDict(); names = set()
        for i, t in enumerate(T):
            if i not in res: continue
            names.add(t[0]); z, x = res[i]; how, M, ch = sim(t, I[i], R.interp, real)
            g = lambda o, n: int.from_bytes(z[o - 2:o - 2 + n], 'little'); got = {int(p.split(':')[0], 16): int(p.split(':')[1], 16) for p in x.split(',') if p}
            dif = [(k, e, v) for k, e, v in (('A', M.A & 0xffff, g(8, 2)), ('sp', M.sp, g(2, 2)), ('fp', M.fp, g(4, 2)), ('ip', M.ip & 0xffff, g(6, 2))) if e != v]
            long = t[0].startswith('B7') and not (0x6 <= int(t[0][3:5], 16) <= 0xb or 0x29 <= int(t[0][3:5], 16) <= 0x2c or t[0][3:5] in ('1D', '28'))
            if M.A >> 16 != g(10, 2): (dif if long else []).append(('A upper half', M.A >> 16, g(10, 2)))
            for p in sorted(set(ch) | set(got)):
                if p not in M.ignore and ch.get(p, I[i][p - CODE]) != got.get(p, I[i][p - CODE]): dif.append(('mem %04X' % p, ch.get(p, I[i][p - CODE]), got.get(p, I[i][p - CODE])))
            if how != 'stop': dif.append(('model', 0, 0))
            eB = t[0] in ('B7 0D', 'B7 11', 'B7 15', 'B7 19', 'B7 1A')
            if M.B != g(12, 4) and (eB or (M.B ^ g(12, 4)) & 0xffff and t[0][0] in '18' or t[0] in ('A1', 'A6', 'A7', 'B4', 'CD', 'DF')): dif.append(('B', M.B, g(12, 4)))
            elif M.B != g(12, 4): side.setdefault(t[0], {}).setdefault('B', []).append((t, g(8, 4), g(12, 4)))
            if M.A >> 16 != g(10, 2) and not long: side.setdefault(t[0], {}).setdefault('A upper', []).append((t, g(8, 4), g(12, 4)))
            if dif: bad.setdefault(t[0], []).append((t, dif))
        print(f'## {rom[:60]}: {len(res)} of {len(T)} tests ran, {len(names)} instructions, wrong: {len(bad)} instructions {note}')
        for k, L in bad.items():
            o = int(k[:2], 16); nm = OP32[int(k[3:5], 16)] if k.startswith('B7') else OP[o][0]
            print(f'  {k} {nm}: {len(L)} tests differ, e.g. ' + ' | '.join('A=%X B=%X code %s: ' % (t[2], t[3], t[1][:8].hex()) + ', '.join('%s expected %X got %X' % d for d in D[:3]) for t, D in (L[:4] if OPT.v else L[:2])))
        raw = {i: (res[i][0], [p for p in res[i][1].split(',') if p]) for i in res}
        if ref is None and len(a) > 1 or a == ['all']:
            if ref is None: ref = raw; refname = rom
        if ref is not None and raw is not ref:
            df = collections.Counter(T[i][0] for i in range(len(T)) if raw.get(i) != ref.get(i)); print(f'  raw results that differ from {refname[:30]}: {dict(df) or "none"}'); continue
        print('  side effects: ' + ', '.join(f'{k} ({"+".join(v)}{" e.g. A=%X B=%X -> A=%X B=%X" % (next(iter(v.values()))[-1][0][2], next(iter(v.values()))[-1][0][3], *next(iter(v.values()))[-1][1:]) if OPT.v else ""})' for k, v in side.items()))

if __name__ == '__main__': main()
