"""Calls the system functions of Koei's games from a script of our own in MesenCE (see koeitest.py) and shows or compares what they do.

  python koeisys.py                                  everything below, one image of each game
  python koeisys.py [basic] [more] [split] [sound] [hang] [reset]     Suikoden in depth: prints what came out, with the expectation from the code
  python koeisys.py games ["ROM start" ...] [-v]     every function of the other games too, compared with the code;  all: also Rev 1;  -v: every line
`split` also writes pictures to work/koei/split-N.png. The functions are explained in README-system.md and README-script.md. Saved games are put back afterwards.
"""
import sys
from koei import koei_roms, options
from koeisysmap import Sys
from koeitest import S, run, show, compare, parallel, keep_saves, w, NT, C, PPU, PAL, OAM

# ---- Suikoden in depth
def rnd(st):
    """the random number as read at $FBF3: 48 bits, st = -(st | 1) * K; the answer is the top 15 bits"""
    st = -((st | 1) * 0xE0900E0187C5) % (1 << 48); return st, (st >> 32) & 0x7fff

def basic(out):
    """drawing, banks, colours, sprites, scrolling, cursor, music, random numbers, and a few 6502 and shared routines"""
    s = S(); d = s.R.d; s.data = bytearray(range(1, 241)) + bytearray([0] * 16); s.data[0xf0:0xf8] = bytes(range(0x30, 0x38))
    s.mark('start: bank registers as the game keeps them ($070C-$070F), mode of the extra memory ($0711), stack, NMI', (C, 0x70c, 4), (C, 0x711, 1), (C, 2, 2), (C, 0x70, 2))
    s.sys(6, 0, 0x41, 0x55); s.mark('6 fill screen 0 with tile 41, attribute 55: first and last bytes', (NT, 0, 4), (NT, 0x3bc, 8))
    s.sys(7, 5, 3, 6, 2, 0x22, 0x66); s.mark('7 fill 6 x 2 at 5,3 with 22: rows 3, 4, 5', (NT, 0x60, 14), (NT, 0x80, 14), (NT, 0xa0, 14))
    s.sys(8, 10, 10, 4, 3, 0x7000, 0x7020, 0xe1); s.mark('8 draw 4 x 3 at 10,10 (tiles 01.., attributes 21..): rows 10-13', (NT, 0x14a, 4), (NT, 0x16a, 4), (NT, 0x18a, 4), (NT, 0x1aa, 4))
    s.sys(24, 9, 10, 6, 3, 0x7100, 0x7140, 0xe1); s.mark('24 read 6 x 3 back at 9,10: tiles, attributes', (C, 0x7100, 18), (C, 0x7140, 18))
    s.sys(8, 10, 10, 2, 2, 0, 0x7030, 0xe1); s.sys(24, 10, 10, 2, 2, 0x7100, 0x7140, 0xe1); s.mark('8 with tiles = 0: attributes only; read back', (C, 0x7100, 4), (C, 0x7140, 4))
    s.sys(8, 40, 2, 2, 2, 0x7000, 0x7020, 0xe1); s.mark('8 at x=40 (second screen): both screens, place 8,2', (NT, 0x48, 2), (NT, 0x448, 2))
    s.sys(4, 1); s.store(0x7200); s.sys(3, 1, 0x85); s.sys(4, 1); s.store(0x7202); s.sys(3, 1, 0xe0); s.mark('4, 3: window 1 before and after setting it to 85', (C, 0x7200, 4))
    s.sys(10, 3, 0x16); s.wait(); s.mark('10 colour 3 = 16', (PAL, 0, 4))
    s.sys(9, 5, 100, 0x40, 2, 0x33); s.wait(); s.mark('9 sprite 5: x 100, y 40, attribute 2, tile 33 (y, tile, attribute, x)', (OAM, 20, 4))
    s.sys(9, 5, 101, 0x41, 0xff, 0xff); s.wait(); s.mark('9 again with FF for attribute and tile', (OAM, 20, 4))
    s.sys(18, 0, 0x12, 1, 0x34); s.mark('18 scroll (0, 12, 1, 34): $0708-$070B, $70', (C, 0x708, 4), (C, 0x70, 1)); s.sys(18, 1, 0, 2, 0); s.mark('18 with x screen 1, y screen 2', (C, 0x708, 4), (C, 0x70, 1)); s.sys(18, 0, 0, 0, 0)
    s.sys(25, 0x801, 0x5040, 0x2221, 0x2423, 1); s.wait(3); s.mark('25 cursor on, sprite 8, x 40, y 50, tiles 21-24', (C, 0x72a, 4), (C, 0x71a, 16)); s.wait(14); s.mark('  some frames later: sprites 8-11', (OAM, 32, 16)); s.wait(10); s.mark('  10 frames later', (OAM, 32, 16)); s.sys(25, 0, 0, 0, 0, 0)
    s.sys(28); s.wait(3); s.sys(29); s.store(0x7200); s.sys(26, 0); s.sys(29); s.store(0x7202); s.sys(4, 1); s.store(0x7204); s.sys(4, 2); s.store(0x7206); s.wait(20); s.mark('28, 29, 26: playing before, after starting song 0; windows 1 and 2; notes of the 4 tracks', (C, 0x7200, 8), (C, 0x761, 16))
    s.sys(28); s.sys(29); s.store(0x7200); s.mark('28 stop: still playing?', (C, 0x7200, 2))
    for i in range(4): s.c += b'\x8a' + w(0) + b'\xa8' + w(0x98 + 2 * i) if i < 3 else b''
    for i in range(5): s.sys(12); s.store(0x7200 + 2 * i)
    s.mark('12 five random numbers, all of the state 0 before', (C, 0x7200, 10));
    q = 0x7200
    for a in (0, 1, 99, 100, 10000, 32767, 32768): s.call(0xe3b9, a); s.store(q); q += 2
    s.mark('$E3B9 square root of 0, 1, 99, 100, 10000, 32767, 32768 (expected 0 1 9 10 100 181 0)', (C, 0x7200, 14))
    s.call(0xf29f, 5, 0x8001); s.store(0x7200); s.call(0xf2a3, 5, 0x8001); s.store(0x7202); s.call(0xf29f, 9, 3); s.store(0x7204); s.mark('$F29F smaller, $F2A3 larger of 5 and 8001, smaller of 9 and 3', (C, 0x7200, 6))
    s.call(0xdc77, 0x7200, 5, 0xee); s.mark('$DC77 fill 5 bytes with EE', (C, 0x71ff, 7))
    s.call(0xdc9a, 0x7210, 0x70f0); s.call(0xdcc1, 0x7210, 0x70f4); s.call(0xdcf5, 0x7210); s.store(0x7200); s.call(0xdd18, 0x67); s.store(0x7202); s.mark('$DC9A copy text 01234567, $DCC1 add 4567; $DCF5 length; $DD18 g to capital', (C, 0x7210, 13), (C, 0x7200, 4))
    show(s, run(s, 'basic'), out); out.insert(0, 'K in the ROM: ' + d[0x3fc46:0x3fc4c][::-1].hex())
    st = 0; o = []
    for _ in range(5): st, v = rnd(st); o.append('%02x%02x' % (v & 255, v >> 8))
    out.append('   expected: ' + ''.join(o) + ' (only if no frame passed in between: the counter adds to the state)')

def more(out):
    s = S(); d = s.R.d; ch = s.R.chr; tab = [0, 1, 2, 3, 40, 41, 127, 64]; s.data = bytearray(tab) + bytearray(248)
    s.sys(5, 0x7000); s.wait(); s.mark('5 picture banks ' + str(tab) + ': 4 bytes of each 1K; expected ' + ' '.join(ch[b * 1024 + 0x188:b * 1024 + 0x18c].hex() for b in tab), *[(PPU, k * 0x400 + 0x188, 4) for k in range(8)])
    s.sys(1, 0x44, 1); s.sys(6, 0, 0x11, 0); s.sys(6, 1, 0x22, 0); s.wait(); s.mark('1 name tables 44, screen 0 = 11, screen 1 = 22: $2000, $2400, $2800, $2C00', (PPU, 0x2000, 2), (PPU, 0x2400, 2), (PPU, 0x2800, 2), (PPU, 0x2c00, 2))
    s.sys(11, 0x77, 2); s.sys(1, 0xff, 1); s.wait(); s.mark('11 fill mode tile 77, colour 2, name tables FF: $2000, $23C0', (PPU, 0x2000, 2), (PPU, 0x23c0, 2)); s.sys(1, 0, 1)
    look = ((PAL, 0, 4), (C, 0xaf, 4), (C, 0xcf, 4), (C, 0x7d, 1))
    s.sys(10, 1, 0x21); s.wait(); s.sys(13, 1); s.wait(); s.sys(10, 2, 0x22); s.wait(); s.mark('10 colour 1 = 21, 13(1), 10 colour 2 = 22: colours, $AF, $CF, $7D', *look)
    s.sys(13, 0); s.wait(); s.mark('13(0)', *look); s.sys(13, 0); s.wait(); s.mark('13(0) again', *look)
    s.sys(15); s.store(0x7200); s.mark('15 without buttons; $9E; counter. Then A + Up on 1, B on 2', (C, 0x7200, 2), (C, 0x9e, 1), (C, 0x98, 4), ('PAD', 17, 1)); s.wait(4); s.sys(15); s.store(0x7200); s.mark('15 with them; $6E, $6F; $9E; counter', (C, 0x7200, 2), (C, 0x6e, 2), (C, 0x9e, 1), (C, 0x98, 4)); s.wait(5); s.mark('   5 frames later: counter', (C, 0x98, 4), ('PAD', 0, 0))
    s.poke(0x6000, b'\x20' + w(s.R.interp) + w(0) + b'\x8a' + w(0xbeef) + b'\xcf')
    s.sys(2, 0, 5); s.store(0x7200); s.sys(4, 0); s.store(0x7202); s.mark('2 starts window 0 (cartridge RAM), where a script answers BEEF; window 0 afterwards', (C, 0x7200, 4))
    for n in (19, 20, 21): s.sys(n)
    s.mark('19, 20, 21 come back')
    s.poke(0x7238, (5, 9, 7, 1, 2, 3, 4, 6, 8, 10, 11))
    for i, v in enumerate((7, 11, 12)): s.call(0xc169, v); s.store(0x7200 + 2 * i)
    s.mark('$C169 place of 7, 11, 12 (expected 2, 10, 255)', (C, 0x7200, 6))
    E = [d[0x22004 + 10 * k:0x2200e + 10 * k] for k in range(458)]; s.sys(3, 2, 0xf1); s.c += b'\x8a' + w(458) + b'\xa8' + w(0x79b0)
    for k, q in ((0, 0x7210), (200, 0x7218), (456, 0x7220)): s.call(0xc003, int.from_bytes(E[k][:2], 'little'), q)
    s.call(0xc003, 0x8252, 0x7228); s.mark('$C003 entries 0, 200, 456 and a code that is not there; expected ' + ' '.join(E[k][2:].hex() for k in (0, 200, 456)), *[(C, 0x7210 + 8 * i, 8) for i in range(4)])
    s.sys(3, 2, 0xe1); s.call(0xf2d6, 2, 0xf1, 0xa004, 0x7230, 10); s.sys(4, 2); s.store(0x7200); s.mark('$F2D6 (window 2, bank F1, from A004, to 7230, 10 bytes); window 2 afterwards (expected e1); expected ' + E[0].hex(), (C, 0x7230, 10), (C, 0x7200, 1))
    show(s, run(s, 'more'), out)

def split(out):
    s = S(); s.data = bytearray(256)
    for c, v in ((0, 0x0f), (1, 0x16), (2, 0x2a), (3, 0x30)): s.sys(10, c, v)
    s.sys(6, 0, 0x10, 0)                                                # all tiles 10 (digit), attribute 0
    for y in range(0, 30, 3): s.sys(7, 0, y, 32, 1, 0x10, 0x21 + y // 3)   # every third row: attribute = a letter, which only the split part can show
    regs = (C, 0x712, 1); s.wait(4); s.mark('split off', ('SHOT', 0, 0), regs)
    s.sys(23, 1, 0, 8, 0); s.wait(4); s.mark('23 on, side 0, width 8, bank 0', ('SHOT', 0, 0), regs)
    s.sys(23, 1, 1, 24, 0); s.wait(4); s.mark('23 on, side 1, width 24, bank 0', ('SHOT', 0, 0), regs)
    s.sys(23, 1, 0, 15, 31); s.wait(4); s.mark('23 on, side 0, width 15, bank 31, as the game does', ('SHOT', 0, 0), regs)
    s.sys(23, 1, 0, 16, 0); s.sys(22, 2, 1); s.wait(4); s.mark('22 by 2, direction 1', ('SHOT', 0, 0), regs)
    s.sys(22, 3, 0xffff); s.wait(4); s.mark('22 by 3, direction -1 (from 2: expected 1d = 29)', ('SHOT', 0, 0), regs)
    s.sys(22, 0, 1); s.mark('22 by 0', regs); s.sys(22, 31, 1); s.mark('22 by 31 (expected 0)', regs)
    s.sys(23, 0, 0, 16, 0); s.wait(4); s.mark('23 off', ('SHOT', 0, 0), regs)
    R = run(s, 'split', 'emu.addMemoryCallback(function(a, v) print(string.format("W %d %04X=%02X", frame, a, v)) end, emu.callbackType.write, 0x5200, 0x5202)\n')
    show(s, R, out); out.append('   writes: ' + ' / '.join(R['writes']))

def sound(out):
    s = S(); s.data = bytearray(256)
    s.data[0:10] = bytes([0xdf, 0x42, 0x00, 0x9f, 0x80, 0x19, 0xdf, 0x21, 0x10, 0]); s.data[16:20] = bytes([0x5f, 0x99, 0x01, 0]); s.data[32:39] = bytes([0x1f, 0x0c, 0, 0x1a, 0x05, 0x18, 0])
    s.sys(28); s.mark('before'); s.sys(30, 0x7000, 0x7010, 0x7020); s.mark('30 three rows at once')
    s.sys(30, 0x7009, 0x7009, 0x7009); s.mark('30 three empty rows')
    s.sys(30, 0xf44a, 0xf44d, 0xf44d); s.mark('30 as the cursor of the game: df 42 00')
    tr = ((C, 0x761, 2), (C, 0x765, 2)); s.sys(26, 0); s.frames(10); s.mark('song 0 is playing: places of the tracks', *tr); s.sys(30, 0x7000, 0x7010, 0x7020); s.mark('30 meanwhile: places of the tracks', *tr); s.sys(28)
    def song(t, *n):
        for f, v in n: s.sys(f, v)
        s.frames(450); s.sys(29); s.store(0x7200); s.mark(t, (C, 0x7200, 2))
    song('27(0), song 13 (384 frames); 450 frames later: playing?', (27, 0), (26, 13)); song('27(1), song 13; 450 frames later', (27, 1), (26, 13)); song('   another 450 frames later'); song('27(0) while it plays; 450 frames later', (27, 0))
    log = '''local function g(a, v) print(string.format("W %d %04X=%02X", frame, a, v)) end
emu.addMemoryCallback(g, emu.callbackType.write, 0x5000, 0x5007)
emu.addMemoryCallback(function(a, v) if emu.getState()["cpu.pc"] >= 0xFE8C then g(a, v) end end, emu.callbackType.write, 0x400C, 0x400F)
'''
    R = run(s, 'sound', log); show(s, R, out); F = {}
    for x in R['writes']: f, y = x.split(' '); F.setdefault(int(f), []).append(y)
    out.append('   writes of function 30 by frame: ' + ' / '.join(f'{f}: ' + ' '.join(y) for f, y in F.items()))

def hang(out):
    s = S(); s.sys(16, 0x1122, 0x3344, 0x5566, 0x7788); s.mark('16 leaves its order: $0700, $A5', (C, 0x700, 8), (C, 0xa5, 1)); s.sys(17); s.mark('17 came back'); show(s, run(s, 'hang', limit=400), out)
def reset(out):
    s = S(); s.mark('before 0'); s.sys(0); s.mark('0 came back'); show(s, run(s, 'reset', limit=120), out)

# ---- all games
def order(g):
    v = [x for i, m, x in g.code(g.F[16]).values() if i == 'sta']; return (C, v[0], 8), (C, v[1], 1)
def effect(g, n):
    """where the two tracks of a sound effect begin: the list at $8600 of the first sound bank, read as function 26 (25) does"""
    d = g.R.d; W = [v for i, m, v in g.code(g.F[30 if 30 in g.F else len(g.F) - 2]).values() if i == 'lda' and m == 'i' and v >= 0xf0]
    b = (W[0] if len(g.F) != 28 else g.b(0xf8fb)) & (len(d) // 0x2000 - 1)
    q = lambda a: d[b * 0x2000 + a - 0x8000] | d[b * 0x2000 + a - 0x7fff] << 8
    a = 0x8600
    for _ in range(n): a += q(a)
    return w(a + q(a + 4)).hex() + w(a + q(a + 8)).hex()
def build(name):
    """the tests of one game, by its group: what a function must do is taken from README-system.md"""
    g = Sys(name).find().funcs(); s = S(name, g.call); f = g.group(); s.g = g
    if f == 'E': s.before = 'emu.write(0x5113, 0, M); emu.write(0x90, 0, M)'      # these games begin without cartridge RAM
    def wait(n=2):
        if f in 'EF': s.sys(17 if f == 'F' else 18, n)
        else:
            for _ in range(n): s.sys(14 if f == 'D' else 19)
    s.data[:] = bytes(range(1, 241)) + bytes(range(0x10, 0x20)); d = s.data
    hx = lambda *a: bytes(a).hex()
    if f in 'DEF':
        L = f in 'EF'; emp = f == 'F'
        s.sys(1, 0x44, 1, 1) if L else s.sys(1, 0x44, 1); wait()
        a, b, c, r = (7, 8, 9, 10) if L else (6, 7, 8, 24)
        s.sys(a, 0, 0x41, 0x55); wait(); s.expect(f'{a} fill screen 0 with 41', '41' * 8, (PPU, 0x2000, 4), (PPU, 0x23bc, 4))
        s.sys(b, 5, 3, 6, 2, 0x22, 0x66); wait(); s.expect(f'{b} fill 6 x 2 at 5,3 with 22', '41' + '22' * 6 + '41' + '41' * 8, (PPU, 0x2064, 8), (PPU, 0x20a4, 8))
        s.sys(c, 10, 10, 4, 3, 0x7000, 0x7020, 0x81); wait(4); s.expect(f'{c} draw 4 x 3 at 10,10', '01020304 05060708 090a0b0c 41414141', *[(PPU, 0x2000 + y * 32 + 10, 4) for y in (10, 11, 12, 13)])
        s.sys(r, 10, 10, 4, 3, 0x7100, 0x7140, 0x81); wait(4); s.expect(f'{r} read it back, tiles and attributes', bytes(d[:12]).hex() + bytes(d[32:44]).hex(), (C, 0x7100, 12), (C, 0x7140, 12))
        s.get(4, 0x7200, 1); s.sys(3, 1, 0x85); s.get(4, 0x7202, 1); s.expect('3, 4 bank of window 1: 85', '....85', (C, 0x7200, 3))
        s.sys(5, 0x70f0); wait()
        s.expect('5 banks of sprite pictures come back', '')
        s.poke(0x6000, b'\x20' + w(g.R.interp) + w(0) + b'\x8a' + w(0xbeef) + b'\xa8' + w(0x7300) + b'\xcf'); s.sys(4, 0); s.c += b'\xb3\x60\x62\xe9' + w(s.syscall) + bytes([6]); s.done.add(2); s.expect('2 starts window 0 (cartridge RAM), where a script of ours writes BEEF', 'efbe', (C, 0x7300, 2))
        if L: s.sys(6, 0x70f4, 5, 3); wait(); s.expect('6 three colours from place 5', '141516', (PAL, 5, 3))
        else: s.sys(10, 5, 0x16); wait(); s.expect('10 colour 5 = 16', '16', (PAL, 5, 1)); s.sys(13, 1); wait(); s.sys(13, 0); wait(); s.expect('13 swap colours twice', '16', (PAL, 5, 1))
        s.sys(11, 0x77, 2); s.sys(1, 0xff, 1, 1) if L else s.sys(1, 0xff, 1); wait(); s.expect('11 fill mode tile 77', '7777', (PPU, 0x2000, 2)); s.sys(1, 0x44, 1, 1) if L else s.sys(1, 0x44, 1)
        if L:
            s.sys(13, 0x7000, 20, 1, 5, 7) if not emp else s.sys(13, 0x7000, 20, 1); wait()
            s.expect('13 copy a group of sprites' + ('' if emp else ', moved by 5, 7'), '01020304' if emp else hx(1 + 7, 2, 3, 4 + 5), (OAM, 80, 4))
            if not emp: s.sys(14, 20, 0x55, 0x66); wait(); s.expect('14 sprite 20 to x 55, y 66', hx(0x66, 2, 3, 0x55), (OAM, 80, 4))
            s.sys(12, 20, 1); wait(); s.expect('12 hide sprite 20', 'f8', (OAM, 80, 1))
            if emp:
                s.sys(14, 0x801, 0x5040, 0x2221, 0x2423, 1); wait(14); s.expect('14 blinking cursor comes back', ''); s.sys(14, 0, 0, 0, 0, 0)
            else: s.sys(15, 1, 0x7000, 8); wait(4); s.expect('15 blinking group of 4 sprites: first picture', bytes(v & 0xe3 if i % 4 == 2 else v for i, v in enumerate(d[:16])).hex(), (OAM, 32, 16)); wait(10); s.expect('   10 frames later: gone', 'f8......f8', (OAM, 32, 5)); s.sys(15, 0, 0, 0)
            n = 15 if emp else 16; s.sys(n, 0x214a, 0x7180, 4); s.expect(f'{n} read 4 bytes of picture memory', '01020304', (C, 0x7180, 4))
            sc, mu = (18, 24) if emp else (19, 25)
            s.sys(sc, 0x112, 0x134); wait(); s.expect(f'{sc} scroll to 112, 134', '12..34..', (C, 0x729, 4)); s.expect('   bits of the two screens in $2000 ($68): both set', '.3|.7|.b|.f', (C, 0x68, 1)); s.sys(sc, 0, 0)
            p = 16 if emp else 17; s.get(p, 0x7200, 0); s.expect(f'{p} buttons: none', '00', (C, 0x7200, 1), ('PAD', 17, 1)); wait(3); s.get(p, 0x7200, 0); s.get(p, 0x7202, 1); s.expect(f'{p} A + Up on 1, B on 2', '11..02', (C, 0x7200, 3), ('PAD', 0, 0))
            h = 26 if emp else 27; s.poke(0x7300, bytes.fromhex('ee107360')); s.poke(0x7310, [0]); s.sys(h, 1, 0x7300); wait(5); s.sys(h, 0, 0); wait(2); s.expect(f'{h} ' + ('leaves an order that nothing takes: our program does not run' if emp else 'a program of ours runs in each picture (5 or 6 times)'), '00' if emp else '05|06', (C, 0x7310, 1))
            a, b = (23, 24) if emp else (24, 25); st = 21 if emp else 22
            s.sys(a); s.get(b, 0x7200); s.sys(st, 0); wait(3); s.get(b, 0x7202); s.sys(a); s.get(b, 0x7204); s.expect(f'{a}, {b}, {st} music: playing before, after the start, after the stop', '00..01..00', (C, 0x7200, 5))
            fx = 25 if emp else 26; s.sys(fx, 2); s.expect(f'{fx} sound effect 2: places of its two tracks', effect(g, 2), (C, 0x7b8, 2), (C, 0x7bc, 2)); s.sys(st + 1, 1); wait(20)
            a = 20 if emp else 21; s.sys(19 if emp else 20, 0, 1); s.sys(a, 0, 0, 16, 0); wait(); s.expect(f'{a - 1}, {a} split screen come back', '')
        else:
            s.sys(9, 20, 100, 0x40, 2, 0x33); wait(); s.expect('9 sprite 20', hx(0x40, 0x33, 2, 100), (OAM, 80, 4))
            s.sys(18, 0, 0x12, 1, 0x34); s.sys(18, 0, 0, 0, 0); s.expect('18 scroll comes back', '')
            one = any(x in name for x in ('Bandit', 'Ishin', 'Suikoden'))
            s.expect('buttons on', '', ('PAD', 17, 1)); wait(3)
            if one: s.get(15, 0x7200); s.expect('15 A + Up on 1 and B on 2: together', '13', (C, 0x7200, 1), ('PAD', 0, 0))
            else: s.get(15, 0x7200, 0); s.get(15, 0x7202, 1); s.expect('15 A + Up on 1, B on 2', '11..02', (C, 0x7200, 3), ('PAD', 0, 0))
            s.sys(25, 0x801, 0x5040, 0x2221, 0x2423, 1); wait(14); s.sys(25, 0, 0, 0, 0, 0); s.expect('25 cursor comes back', '')
            s.sys(28); s.get(29, 0x7200); s.sys(26, 0); s.get(29, 0x7202); s.sys(28); s.get(29, 0x7204); s.expect('28, 29, 26 music: playing before, after the start, after the stop', '00..01..00', (C, 0x7200, 5))
            if 'Three Kingdoms II' not in name: s.poke(0x7380, b'\x5f\x99\x01\0'); s.sys(30, 0x7380, 0x7380, 0x7383); s.expect('30 a short row of sounds comes back', '')
            else: s.sys(30, 2); s.expect('30 sound effect 2: places of its two tracks', effect(g, 2), (C, 0x7b9, 2), (C, 0x7bd, 2))
            for i in range(3): s.get(12, 0x7200 + 2 * i)
            s.expect('12 three random numbers', '', (C, 0x7200, 6)); s.sys(27, 0); s.sys(23, 1, 0, 8, 0); s.sys(22, 1, 1); wait(); s.sys(23, 0, 0, 8, 0); s.expect('27, 23, 22 come back', '')
            for i in (19, 20, 21, 17): s.sys(i)
            s.expect('19, 20, 21 (nothing) and 17 come back', '')
            s.sys(16, 1, 2, 3, 4); wait(3); s.expect('16 leaves its order, and nothing takes it: the 8 bytes are still there, and so is the mark', '0100020003000400 01', *order(g))
            if 'Bandit' in name: s.sys(31, 0x214a, 0x7180, 4); s.expect('31 read 4 bytes of picture memory', '01020304', (C, 0x7180, 4))
    else:
        T = f == 'C'
        for i in ((15, 21, 22, 28, 29) if T else (2, 11, 14, 15)): s.sys(i)
        s.expect('the functions that do nothing come back', '')
        s.sys(5, 0, 0x41); s.sys(8, 0, 0x55); s.expect('5, 8 fill screen 0 with 41, attributes 55', '41' * 8 + '55' * 4, (PPU, 0x2000, 4), (PPU, 0x23bc, 8))
        s.sys(12, 0, 5, 3, 10, 4, 0x22); s.expect('12 fill from 5,3 to 10,4 with 22', '41' + '22' * 6 + '41' + '41' * 8, (PPU, 0x2064, 8), (PPU, 0x20a4, 8))
        s.sys(20, 0, 10, 10, 13, 12, 0x7000, 1); s.expect('20 draw from 10,10 to 13,12', '01020304 05060708 090a0b0c 41414141', *[(PPU, 0x2000 + y * 32 + 10, 4) for y in (10, 11, 12, 13)])
        s.sys(13, 0, 4, 4, 7, 5, 2); s.expect('13 colour 2 for the tiles from 4,4 to 7,5', '555a55', (PPU, 0x23c8, 3))
        if f != 'A': s.sys(27, 0, 8, 8, 0x7000, 3); s.expect('27 three attribute bytes from 8,8', '55010203', (PPU, 0x23d1, 4))
        s.sys(1, 1, 0x7000, 0x1800, 2); s.expect('1 two tiles to picture memory 1800', bytes(d[:32]).hex(), (PPU, 0x1800, 32))
        s.sys(3, 20, 100, 0x40, 2, 0x33); wait(); s.expect('3 sprite 20', hx(0x40, 0x33, 2, 100), (OAM, 80, 4))
        s.sys(4, 5, 0x16); wait(); s.expect('4 colour 5 = 16', '16', (PAL, 5, 1))
        s.sys(18, 1); s.sys(4, 5, 0x21); s.sys(18, 0); wait(); s.expect('18 other set of colours and back: 5 is still 21', '21', (PAL, 5, 1))
        s.sys(16, 1, 0x7000, 0x7100, 12); s.expect('16 copy 12 bytes', bytes(d[:12]).hex(), (C, 0x7100, 12))
        for i in range(3): s.get(17, 0x7200 + 2 * i)
        s.expect('17 three random numbers', '', (C, 0x7200, 6))
        s.get(6, 0x7200, 0); s.expect('6 buttons: none', '00', (C, 0x7200, 1), ('PAD', 17, 1)); wait(3); s.get(6, 0x7200, 0); s.get(6, 0x7202, 1); s.expect('6 A + Up on 1, B on 2', '11..02', (C, 0x7200, 3), ('PAD', 0, 0))
        s.after = 'for i, b in ipairs({0x20,%d,%d,0,0,0x8a,0xef,0xbe,0xa8,0,0x73,0xcf}) do emu.write(0x14000 + i - 1, b, emu.memType.nesPrgRom) end' % (g.R.interp & 255, g.R.interp >> 8)
        s.sys(7, 5); s.expect('7 starts bank 5, where a script of ours writes BEEF', 'efbe', (C, 0x7300, 2))
        if f != 'A': s.get(24, 0x7200); s.sys(23, 5); s.get(24, 0x7202); s.expect('23, 24 set the bank to 5', '....05', (C, 0x7200, 3))
        if T:
            s.sys(14, 0, 10, 10, 4, 3); s.expect('14 copy 4 x 3 to the same place of the other screen', '01020304 05060708', (PPU, 0x254a, 4), (PPU, 0x256a, 4))
            s.sys(26, 0x2c); s.sys(18, 1); wait(); s.expect('26 all colours of the other set 2C', '2c2c2c2c', (PAL, 0, 4)); s.sys(18, 0)
            s.sys(25, 0xe0); s.expect('25 colour bits of the screen come back', 'e0|fe|f8', (C, 0x71, 1)); s.sys(25, 0)
            s.sys(10, 1); s.expect('10 repeat on: $E5', '01', (C, 0xe5, 1)); s.sys(10, 0)
            s.sys(11); s.get(2, 0x7200); s.sys(9, 0); s.get(2, 0x7202); s.sys(11); s.get(2, 0x7204); s.expect('11, 2, 9 music: playing before, after the start, after the stop', '00..01..00', (C, 0x7200, 5))
        else:
            s.after += '\nfor i = 0, 15 do for _, t in ipairs({"nesWorkRam", "nesSaveRam"}) do emu.write(0x1400 + i, 0xa0 + i, emu.memType[t]) end end'
            s.after += '\nfor i, b in ipairs(SCRIPT) do for _, t in ipairs({"nesWorkRam", "nesSaveRam"}) do emu.write(0x1800 + i - 1, b, emu.memType[t]) end end'
            s.poke(0x7400, [0] * 4); s.sys(21, 1); s.c += b'\xa5' + w(0x7400) + b'\xa8' + w(0x202); s.sys(21, 0); s.c += b'\xa5' + w(0x7400) + b'\xa8' + w(0x204)
            s.expect('21 RAM bank 1 and back to 0: byte 7400 there (a0) and here (00)', 'a0000000', (C, 0x202, 4))
            s.poke(0x7400, [0] * 4); s.get(22, 0x7200, 1, 0, 0x7400, 4); s.expect('22 copy 4 bytes from RAM bank 1 to bank 0; the sum', 'a0a1a2a3 8602', (C, 0x7400, 4), (C, 0x7200, 2))
            if f == 'B':
                s.sys(26, 0, 0, 0, 0); s.sys(25, 64, 16, 1, 2); s.sys(29); s.expect('25 scrolls 64 right and 16 up, 29 waits: x, screen, y', '4000e0', (C, 0x728, 3))
                s.sys(26, 0, 0, 0, 0); s.sys(26, 1, 0x12, 2, 0x34); s.expect('26 scroll (1, 12, 2, 34)', '12013401', (C, 0x728, 4)); s.sys(26, 0, 0, 0, 0)
                s.poke(0x7340, w(0x7360) + w(0x7360) + w(0x7360) + w(0x7360) + bytes(2)); s.poke(0x7360, [0] * 16); s.sys(9, 0, 0x7340); s.sys(10, 1, 0); wait(1); s.get(28, 0x7200); s.expect('9, 10: a song of ours starts; 28: silent? no', '00', (C, 0x7200, 1))
                s.sys(10, 0, 0); s.get(28, 0x7200); s.expect('10, 28: sound off, is it silent?', '01', (C, 0x7200, 1))
            else:
                s.poke(0x7340, bytes.fromhex('010000001002f0')); s.sys(9, 0, 1, 0x7340); s.sys(10, 0, 1); s.get(10, 0x7200, 0, 2); wait(60); s.get(10, 0x7202, 0, 2); s.expect('9, 10: a track of ours plays, and has ended 60 frames later', '01..00', (C, 0x7200, 3))
                s.sys(10, 0, 0); s.get(10, 0x7200, 0, 2); s.expect('10 (0, 2) is track 0 playing: no', '00', (C, 0x7200, 1))
            if 'Genghis Khan (USA)' in name and 'Mejika' not in name: s.sys(30, 0x40, 0x50, 16); s.sys(31); wait(4); s.expect('30, 31 blinking picture of 16 sprites: the last one', hx(0x50, 2, 0, 0x40), (OAM, 124, 4)); s.sys(32); wait(); s.expect('32 takes it away', 'f8', (OAM, 124, 1))
    return s

def game(name, out):
    s = build(name); R = run(s, 'game_%08x' % (hash(name) & 0xffffffff), limit=900); T = list(compare(s, R))
    out.append(f'## {name[:60]} (group {s.g.group().replace("F", "E" + chr(39))}): {sum(t[1] for t in T)} of {len(T)} ok; functions not called: {sorted(set(s.g.F) - s.done)}' + (' ' + R['end'] if 'end' in R else ''))
    for t, ok, got, want in T: out.append(f'   {"ok  " if ok else "BAD "} {t}' + (f' {got}' if ok and not want and got else '' if ok else f': got {got}, expected {want}'))

def main():
    sys.stdout.reconfigure(encoding='utf-8'); DEEP = dict(basic=basic, more=more, split=split, sound=sound, hang=hang, reset=reset)
    p = options(__doc__); p.add_argument('tests', metavar='TEST', nargs='*', help=', '.join(DEEP) + '; or: games [all | ROM ...]'); p.add_argument('-v', action='store_true', help='every line of `games`')
    opt = p.parse_intermixed_args(); full = opt.v; A = opt.tests; i = A.index('games') if 'games' in A else len(A); D = A[:i]; G = A[i + 1:]; N = []
    if not A: D = list(DEEP)
    if not A or i < len(A):
        N = [n for n in koei_roms() if (any(n.startswith(a) for a in G) if G and G != ['all'] else G or 'Rev 1' not in n)]
    bad = [x for x in D if x not in DEEP]
    if bad: p.error(f'unknown test: {" ".join(bad)}')
    for a in G if G != ['all'] else []:
        if not any(n.startswith(a) for n in N): p.error(f'no Koei ROM starts with "{a}"')
    O = {n: [] for n in D + N}
    with keep_saves(): parallel([lambda n=n: DEEP[n](O[n]) for n in D] + [lambda n=n: game(n, O[n]) for n in N])
    for n in D: print('##', n); print('\n'.join(O[n]))
    for n in N: print('\n'.join(l for k, l in enumerate(O[n]) if full or k == 0 or 'BAD' in l))
if __name__ == '__main__': main()
