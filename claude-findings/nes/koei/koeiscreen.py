"""Paints what a Koei game draws, without an emulator: koeirun.py runs the scripts, this script carries out the drawing functions on a picture of 32 x 30 tiles.

  python koeiscreen.py start [ROM ...] [-n STEPS]     runs the game from Reset and keeps every picture that stands still (title, menus): work/koei/start-XX.png
  python koeiscreen.py pictures [ROM ...] [-v]        every window that the scripts draw from a list with a fixed address; draws them: work/koei/pictures-XX.png
  python koeiscreen.py test [ROM ...]                 the same start in MesenCE: for each picture how many tiles, attributes (MMC1: tile pictures) and colours are the same there
  python koeiscreen.py run ROM OFFSET [ARG ...] [-m ADDRESS=HEX ...] [-o FILE]      one routine; -m puts bytes in memory first
`pictures` uses four stand-in greys, because the colours are set elsewhere: an outline that has its own colour in the game looks like a soft edge here.
One dot of the NES is one dot of the picture; -z N before the command makes each dot N x N, without smoothing.
Waiting, music and sprites are left out; the start presses A or Start whenever the game asks for the buttons again and again.  README-data.md has the results.
"""
import sys, os, re, collections, zlib
from koei import options, hex_number, Rom, given
from koeinames import GAMES
from koeirun import Cpu, Endless
from koeiformats import png

# the 64 colours of the NES, for looking at the pictures; not exact
RGB = [int(x, 16) for x in '''666666 002A88 1412A7 3B00A4 5C007E 6E0040 6C0600 561D00 333500 0B4800 005200 004F08 00404D 000000 000000 000000
ADADAD 155FD9 4240FF 7527FE A01ACC B71E7B B53120 994E00 6B6D00 388700 0C9300 008F32 007C8D 000000 000000 000000
FFFEFF 64B0FF 9290FF C676FF F36AFF FE6ECC FE8170 EA9E22 BCBE00 88D800 5CE430 45E082 48CDDE 4F4F4F 000000 000000
FFFEFF C0DFFF D3D2FF E8C8FF FBC2FF FEC4EA FECCC5 F7D8A5 E4E594 CFEF96 BDF4AB B3F3CC B5EBF2 B8B8B8 000000 000000'''.split()]
NO = {'D': dict(full=6, fill=7, draw=8, read=24, colour=10, buttons=15, rnd=12, frame=14), 'E': dict(full=7, fill=8, draw=9, read=10, colours=6, buttons=17, wait=18), 'F': dict(full=7, fill=8, draw=9, read=10, colours=6, buttons=16, wait=17),
      'A': dict(full=5, fill=12, draw=20, colour=4, buttons=6, rnd=17, frame=19, attr=8, set=13, copy=1)}
class Stop(Exception): pass
class Screen(Cpu):
    def __init__(s, name, steps=0):
        s.pal = bytearray(b'\x0f\x10\x20\x30' * 8); s.map = [[(0, 0)] * 960, [(0, 0)] * 960]; s.asked = 0; s.seed = 1; s.shots = []; s.seen = set(); s.steps = steps; s.dirty = False; s.press = None; s.blank = 0; s.still = 0; s.idle = 0; s.source = []; s.sources = []; s.last = []; s.states = []; s.live = 0
        super().__init__(name); s.no = NO.get(s.group) or NO['A']; s.by = {v: k for k, v in s.no.items()}
    def rd(s, a):
        if a == 0x2002: s.blank ^= 0x80; return s.blank                         # the picture starts and ends all the time
        return super().rd(a)
    def run(s, pc, limit):
        if not s.mmc1 and s.group == 'D':                                       # colour memory: some games write into it themselves
            from koeisysmap import Sys
            y = Sys(os.path.basename(s.R.file)).find(); y.funcs(); s.live = [v for n, m, v in y.code(y.F[10]).values() if n == 'sta' and m == 'zx'][-1]
        return super().run(pc, limit)
    def cells(s, x, y, w, h):
        """the places of a window; x from 32 on is the second screen"""
        for j in range(h):
            for i in range(w):
                X = x + i; yield s.map[X >> 5 & 1], ((y + j) % 30) * 32 + (X & 31)
    def system(s):
        m = s.m; n = m[0x50]
        if s.live:
            new = bytes(b & 63 for b in m[s.live:s.live + 32])
            if new != bytes(s.pal): s.pal[:] = new; s.still = 0
        a = [m[0x52 + 2 * i] | m[0x53 + 2 * i] << 8 for i in range(11)]; r = 0; k = s.by.get(n)
        if k in ('frame', 'wait'):
            s.still += a[0] if k == 'wait' else 1
            if s.still >= 30 and s.dirty and any(b & 15 < 13 and b != s.pal[0] for b in s.pal[:16]): s.shot()
        elif k and k not in ('rnd', 'buttons'): s.still = 0; s.idle = 0
        if s.mmc1: s.system1(k, a)
        elif k == 'full': s.map[a[0] & 1][:] = [(a[1] & 255, a[2] & 255)] * 960; s.dirty = True
        elif k == 'fill':
            for M, p in s.cells(*a[:4]): M[p] = (a[4] & 255, a[5] & 255)
            s.dirty = True
        elif k == 'draw' and a[2] * a[3] <= 2048:
            T = s.data(a[6] & 255, a[4], a[2] * a[3]); A = s.data(a[6] & 255, a[5], a[2] * a[3]); s.dirty = True
            for (M, p), t, q in zip(s.cells(*a[:4]), T, A): M[p] = (t if a[4] else M[p][0], q if a[5] else M[p][1])      # address 0: leave them as they are
            if a[2] * a[3] >= 50 and a[4] >= 0x8000: s.source.append(f'{a[2]}x{a[3]} ${a[6] & 255:02X}:{a[4]:04X} {a[5]:04X}')
        elif k == 'read' and a[2] * a[3] <= 2048 and a[4] < 0x8000:
            L = [M[p] for M, p in s.cells(*a[:4])]; a[4] and s.put(a[4], [t for t, q in L]); a[5] and s.put(a[5], [q for t, q in L])
        elif k == 'colours':
            for i, b in enumerate(s.data(0xff, a[0], a[2]) if a[0] < 0x8000 or a[0] >= 0xc000 else s.peek(a[0], a[2])): s.pal[a[1] + i & 31] = b & 63
        if k == 'colour':
            s.pal[a[0] & 31] = a[1] & 63
            if s.live: m[s.live + (a[0] & 31)] = a[1] & 255
        if k == 'rnd': s.seed = s.seed * 1103515245 + 12345 & 0x7fffffff; r = s.seed >> 16
        if k == 'buttons': r = s.button()
        m[0x66], m[0x67] = r & 255, r >> 8; s.log.append((n, tuple(a), None))
        if len(s.log) > 200000: del s.log[:100000]
    def system1(s, k, a):
        if k == 'full': s.map[a[0] & 1][:] = [(a[1] & 255, c[1]) for c in s.map[a[0] & 1]]; s.dirty = True
        elif k == 'attr': s.map[a[0] & 1][:] = [(c[0], a[1] & 3) for c in s.map[a[0] & 1]]
        elif k in ('fill', 'draw', 'set') and a[3] >= a[1] and a[4] >= a[2]:
            w, h = a[3] - a[1] + 1, a[4] - a[2] + 1
            if w * h > 2048: return
            if k == 'draw' and w * h >= 50 and a[5] >= 0x8000: s.source.append(f'{w}x{h} ${a[6] & 255:02X}:{a[5]:04X}')
            T = s.data(a[6] & 255, a[5], w * h) if k == 'draw' else [a[5] & 255] * (w * h); M = s.map[a[0] & 1]; s.dirty = True
            for j in range(h):
                for i in range(w):
                    p = (a[2] + j) % 30 * 32 + (a[1] + i & 31); M[p] = (M[p][0], a[5] & 3) if k == 'set' else (T[j * w + i], M[p][1])
        elif k == 'copy':
            D = s.data(a[0] & 255, a[1], min(a[3], 512) * 16)
            for i, b in enumerate(D): s.vram[(a[2] + i) & 0x3fff] = b
            if a[2] < 0x2000: s.dirty = True; s.source.append(f'tiles ${a[0] & 255:02X}:{a[1]:04X} {a[3]} to {a[2]:04X}')
    def button(s):
        """when the game asks often without drawing, it waits for us"""
        s.asked += 1
        if s.press: return s.press(s)
        if s.dirty and s.asked % 12 == 11: s.shot()
        if s.steps and s.asked > s.steps: raise Stop
        s.idle += 1; q = s.idle % 24; return 0 if q < 12 else (8 if s.idle // 24 % 3 == 2 else 1) if q < 14 else 0
    def shot(s):
        light = sum(b >> 4 for b in s.pal[:16] if b & 15 < 13 or b == 0x30)
        if not light: return                                                    # faded out: wait for the light
        s.dirty = False
        for i in (0, 1):
            x = zlib.crc32(repr(s.map[i]).encode())
            if x in s.seen or len(set(s.map[i])) <= 12: continue
            s.seen.add(x); new = sum(a != b for a, b in zip(s.map[i], s.last)) if s.last else 960; s.last = s.map[i][:]
            z = (i, s.map[i][:], bytes(s.pal[:16]), bytes(s.vram[:0x2000]) if s.mmc1 else b'')
            if new > 30: s.shots.append(s.paint(i)); s.sources.append(list(dict.fromkeys(s.source))); s.source = []; s.states.append(z)
            elif s.shots and light >= sum(b >> 4 for b in s.states[-1][2] if b & 15 < 13 or b == 0x30): s.shots[-1] = s.paint(i); s.states[-1] = z                              # nearly the same picture: keep the later one
    def tile(s, t, q):
        if s.mmc1: p = 0x1000 * s.half + 16 * t; return bytes(s.vram[p:p + 16])
        p = (t | (q & 63) << 8) * 16 % len(s.R.chr); return s.R.chr[p:p + 16]
    def paint(s, i=0, box=(0, 0, 32, 30)):
        """(width, height, pixels as numbers of NES colours)"""
        s.half = 1 if s.mmc1 and sum(s.vram[0x1000:0x2000]) else 0; x0, y0, w, h = box; px = bytearray(w * 8 * h * 8)
        for y in range(h):
            for x in range(w):
                t, q = s.map[i][(y + y0) * 32 + x + x0]; b = s.tile(t, q); z = (q if s.mmc1 else q >> 6) * 4
                for r in range(8):
                    lo, hi = b[r], b[r + 8]
                    for c in range(8): v = (lo >> 7 - c & 1) | (hi >> 7 - c & 1) << 1; px[(y * 8 + r) * w * 8 + x * 8 + c] = s.pal[z + v if v else 0]
        return w * 8, h * 8, px
def fixed(c, b, a, n):
    """a list in the ROM: bank b, address a"""
    if not c.mmc1 and 0x8000 <= a < 0xa000: c.win[0] = (b & 0x7f) % (c.size // 0x2000)
    return c.data(b & 255, a, n)
def grey(R, w, h, T, A):
    """a picture from two lists, in four greys (its colours are set somewhere else)"""
    px = bytearray(w * 8 * h * 8)
    for n, (t, q) in enumerate(zip(T, A)):
        b = R.chr[(t | (q & 63) << 8) * 16 % len(R.chr):][:16]
        for r in range(8):
            for c in range(8): px[(n // w * 8 + r) * w * 8 + n % w * 8 + c] = (0x0f, 0x00, 0x10, 0x30)[(b[r] >> 7 - c & 1) | (b[r + 8] >> 7 - c & 1) << 1]
    return w * 8, h * 8, px
ZOOM = 1
def zoom(p, k):
    w, h, px = p; return w * k, h * k, bytearray(b''.join(bytes(v for v in px[r * w:(r + 1) * w] for _ in range(k)) * k for r in range(h)))
def sheet(name, L, width=1100):
    """several pictures on one sheet"""
    if ZOOM > 1: L = [zoom(p, ZOOM) for p in L]; width *= ZOOM
    x = y = row = 0; P = []
    for w, h, px in L:
        if x + w > width and x: x = 0; y += row + 6; row = 0
        P.append((x, y, w, h, px)); x += w + 6; row = max(row, h)
    W = max([a + w for a, b, w, h, p in P] + [8]); H = y + row; out = bytearray(b'\x80' * (W * H * 3))
    for a, b, w, h, px in P:
        for r in range(h): out[((b + r) * W + a) * 3:((b + r) * W + a + w) * 3] = b''.join(RGB[c & 63].to_bytes(3, 'big') for c in px[r * w:(r + 1) * w])
    import struct
    c = lambda t, b: struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b)); raw = b''.join(b'\0' + bytes(out[r * W * 3:(r + 1) * W * 3]) for r in range(H))
    os.makedirs(os.path.dirname(name) or '.', exist_ok=True)
    with open(name, 'wb') as f: f.write(b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)) + c(b'IDAT', zlib.compress(raw, 6)) + c(b'IEND', b''))
def start(k, steps):
    """from Reset, with the game's own 6502 code"""
    from koeiversions import vector
    c = Screen(GAMES[k], steps); c.end = -1; why = ''
    try: c.run(vector(c.R, 0xfffc), 5000000)
    except Stop: why = 'asked for the buttons often enough'
    except Endless as e: why = str(e)
    c.shot(); return c, why
LUA = r'''
local f, old = 0, ""
local function hex(t, a, n) local h = {} for i = 0, n - 1 do h[#h + 1] = string.format("%02x", emu.read(a + i, t)) end return table.concat(h) end
emu.addEventCallback(function()
  f = f + 1
  if f % 8 == 0 then
    local n = hex(emu.memType.nesPpuMemory, 0x2000, 0x800); local c = hex(emu.memType.nesPaletteRam, 0, 16)
    if n .. c ~= old then
      old = n .. c; local x = ""
      if emu.memType.nesMapperRam then local ok, v = pcall(hex, emu.memType.nesMapperRam, 0, 960); if ok then x = v end end
      print("S " .. f .. " " .. n .. " " .. c .. " x" .. x .. " c" .. (CHR and hex(emu.memType.nesPpuMemory, 0, 0x2000) or ""))
    end
  end
  if f > FRAMES then emu.stop(0) end
end, emu.eventType.endFrame)
emu.addEventCallback(function() local q = f % 150; emu.setInput(f > 700 and q < 4 and (f // 150 % 3 == 2 and {start = true} or {a = true}) or {}, 0, 0) end, emu.eventType.inputPolled)
'''
def test(k, frames):
    """the same start in MesenCE: is every picture of ours on its screen at some time?"""
    import koeitest as K
    c, why = start(k, 600); best = [(0, 0, 0, 0)] * len(c.states)
    q = K.emulate(f'FRAMES={frames}\nCHR={"true" if c.mmc1 else "false"}\n' + LUA, c.R.file, 'start' + k, 40); S = [l.split(' ') for l in q.stdout.splitlines() if l.startswith('S ')]
    for _, f, n, col, x, ch in S:
        n = bytes.fromhex(n); col = bytes.fromhex(col); x = bytes.fromhex(x[1:]); ch = bytes.fromhex(ch[1:])
        for j, (i, M, pal, vr) in enumerate(c.states):
            t = sum(n[i * 1024 + y] == M[y][0] for y in range(960)) / 9.6
            if t < 90: continue
            a = (sum(x[y] == M[y][1] for y in range(960)) / 9.6 if len(x) >= 960 else -1) if not c.mmc1 else sum(ch[z:z + 16] == vr[z:z + 16] for h in (0x1000 * (1 if sum(vr[0x1000:]) else 0),) for z in {h + 16 * t for t, _ in M}) * 100 / len({t for t, _ in M})
            best[j] = max(best[j], (t, a, sum(u == v or g % 4 == 0 and g > 0 for g, (u, v) in enumerate(zip(col, pal))), int(f)))
    return f'{k}: {len(S)} states in MesenCE; ' + ', '.join(f'{j + 1}: ' + (f'{t:.0f}%/{a:.0f}%/{p} of 16' if t else '-') for j, (t, a, p, f) in enumerate(best))
def pictures(k):
    """{(bank, tiles, attributes, width, height): [(offset of the call, x, y)]}: windows drawn with fixed addresses"""
    from koeiformats import Game
    g = Game(k); c = Cpu(GAMES[k]); n = NO.get(c.group, NO['A'])['draw']; out = collections.defaultdict(list)
    for f in g.R.starts:
        for t, a in g.calls(f):
            v = [x[1] if x and x[0] == 'c' else None for x in a]
            if c.mmc1:
                if len(v) >= 8 and t == g.top + c.sysc - 0xc000 and v[0] == n and None not in v[2:8]: out[v[7], v[6], 0, v[4] - v[2] + 1, v[5] - v[3] + 1].append((f, v[2], v[3]))
            elif len(v) >= 8 and t == g.top + c.sysc - 0xc000 and v[0] == n and None not in v[3:8]: out[0x80 | f >> 13 if 0x8000 <= v[5] < 0xa000 else v[7], v[5], v[6], v[3], v[4]].append((f, v[1], v[2]))
    return c, out
def main():
    global ZOOM
    p = options(__doc__); p.add_argument('-z', type=int, default=1, choices=range(1, 9), metavar='N', help='enlarge N times (1)'); sub = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    q = sub.add_parser('start', help='title and first screens'); q.add_argument('roms', nargs='*', metavar='ROM'); q.add_argument('-n', type=int, default=600, metavar='STEPS', help='how often the game may ask for the buttons (600)'); q.add_argument('-v', action='store_true', help='where the data of each picture lie')
    q = sub.add_parser('pictures', help='all pictures with a fixed address'); q.add_argument('roms', nargs='*', metavar='ROM'); q.add_argument('-v', action='store_true', help='list them')
    q = sub.add_parser('test', help='compare the start with MesenCE'); q.add_argument('roms', nargs='*', metavar='ROM'); q.add_argument('-f', type=int, default=3600, metavar='N', help='pictures to run (3600)')
    q = sub.add_parser('run', help='one routine'); q.add_argument('rom', metavar='ROM'); q.add_argument('offset', type=hex_number, metavar='OFFSET'); q.add_argument('args', nargs='*', type=lambda x: int(x, 0), metavar='ARG'); q.add_argument('-m', action='append', default=[], metavar='ADDRESS=HEX'); q.add_argument('-o', metavar='FILE', help='default: work/koei/run.png in the project folder')
    opt = p.parse_args(); ZOOM = opt.z
    if opt.command == 'test':
        import koeitest as K
        J = [k for k in GAMES if not opt.roms or k in opt.roms]
        with K.keep_saves(): K.parallel([lambda k=k: print(test(k, opt.f), flush=True) for k in J])
        return
    for k in GAMES:
        if opt.command == 'run':
            if opt.rom != k and not GAMES[k].startswith(opt.rom): continue
            c = Screen(GAMES[k], 200)
            for x in opt.m: a, b = x.split('='); c.put(int(a, 16), bytes.fromhex(b))
            try: print('answer', c.call(opt.offset, *opt.args, offset=True))
            except (Stop, Endless) as e: print('stopped:', e or 'it waits for a button')
            o = given(opt.o) if opt.o else 'work/koei/run.png'; sheet(o, [c.paint(0)]); print(o); return
        if opt.roms and not any(x == k or GAMES[k].startswith(x) for x in opt.roms): continue
        if opt.command == 'start':
            c, why = start(k, opt.n); print(f'{k}: {len(c.shots)} pictures in work/koei/start-{k}.png; {why}', flush=True)
            if opt.v:
                for i, x in enumerate(c.sources): print(f'   {i + 1}: ' + ', '.join(x))
            if c.shots: sheet(f'work/koei/start-{k}.png', c.shots)
        else:
            c, P = pictures(k); L = []
            for (b, t, a, w, h), F in sorted(P.items(), key=lambda x: -x[0][3] * x[0][4]):
                if not 0 < w * h <= 1024 or w > 64: continue
                if opt.v: print(f'   {w:2} x {h:2}  ${b & 255:02X}:{t:04X} {a:04X}  ' + ' '.join(f'{f:05X}({x},{y})' for f, x, y in F[:5]))
                if not c.mmc1: L.append(grey(c.R, w, h, fixed(c, b, t, w * h), fixed(c, b, a, w * h)))
            print(f'{k}: {len(P)} pictures with a fixed address' + (f', drawn in work/koei/pictures-{k}.png' if L else ''), flush=True)
            if L: sheet(f'work/koei/pictures-{k}.png', L)
if __name__ == '__main__': main()
