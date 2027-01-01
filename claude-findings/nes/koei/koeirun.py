"""Runs any routine of any Koei game in Python, without an emulator: a small 6502 with the bank switching of MMC5 and MMC1.
Questions to the system (README-system.md) that change banks or copy memory are really carried out; all others (drawing, colours, waiting, sound) are only written down.

  c = Cpu('Sengoku'); c.call(PRG offset or address in $C000-$FFFF, arg1, arg2, ...)        the answer is A
  c.log                  [(number, (arg1, arg2, ...), lists)]: lists = the (tiles, attributes) that a drawing function was given, read at that moment
  c.m                    memory $0000-$5FFF (bytearray); c.rd(a), c.wr(a, v), c.peek(a, n) work for all addresses; c.ram = cartridge RAM (8 banks of 8K)
  c.vram                 MMC1 games: picture memory, as far as function 1 (copy tiles) fills it
Not a check of the 6502 programs themselves: for that there is MesenCE (koeisys.py, koeilibtest.py).
"""
import sys, os
from koei import Rom
from koeisysmap import Sys, M as OPS, LEN
BANKS5, BANKS1 = {2, 3, 4}, {7, 16, 21, 22, 23, 24}          # the system functions that are carried out
class Endless(Exception): pass
class Cpu:
    ORG, TOP = 0x4800, 0x5bf0                                    # our own script, and the top of its stack: free addresses in every game
    def __init__(s, name):
        s.R = name if isinstance(name, Rom) else Rom(name); s.d = s.R.d; s.size = len(s.d); y = Sys(os.path.basename(s.R.file)).find(); y.funcs(); s.sysc = y.call; s.group = y.group()
        s.mmc1 = not s.R.chr; s.pass_ = BANKS5 if not s.mmc1 else BANKS1 if s.group != 'A' else BANKS1 - {23, 24}; s.reset()
    def reset(s):
        s.m = bytearray(0x6000); s.ram = [bytearray(0x2000) for _ in range(8)]; s.ramb = 0; s.vram = bytearray(0x4000); s.log = []; s.shift = []; s.b1 = 0
        s.win = [0, 1, s.size // 0x2000 - 2, s.size // 0x2000 - 1]   # which 8K bank is at $8000, $A000, $C000, $E000
        s.a = s.x = s.y = 0; s.n = 0; s.zf = s.cf = s.nf = s.vf = 0; s.sp = 0xff
    def rd(s, a):
        if a < 0x6000:
            if a < 0x2000: return s.m[a & 0x7ff]
            if a == 0x5205: return s.m[0x5205] * s.m[0x5206] & 255 if not s.mmc1 else 0
            if a == 0x5206: return s.m[0x5205] * s.m[0x5206] >> 8 if not s.mmc1 else 0
            return s.m[a]
        if a < 0x8000: return s.ram[s.ramb][a & 0x1fff]
        return s.d[s.win[a - 0x8000 >> 13] * 0x2000 + (a & 0x1fff)]
    def wr(s, a, v):
        if a < 0x2000: s.m[a & 0x7ff] = v
        elif a < 0x6000:
            s.m[a] = v
            if not s.mmc1:
                if a == 0x5113: s.ramb = v & 7
                elif 0x5114 <= a <= 0x5117: s.win[a - 0x5114] = (v & 0x7f) % (s.size // 0x2000)
        elif a < 0x8000: s.ram[s.ramb][a & 0x1fff] = v
        elif s.mmc1:
            if v & 128: s.shift = []; return
            s.shift.append(v & 1)
            if len(s.shift) == 5:
                q = sum(b << i for i, b in enumerate(s.shift)); s.shift = []; r = a >> 13 & 3
                if r == 3: s.win[0] = (q & 15) * 2 % (s.size // 0x2000); s.win[1] = s.win[0] + 1
                elif r == 1: s.ramb = q >> 3 & 1                    # the bank of cartridge RAM hangs on the picture bank lines
    def peek(s, a, n): return bytes(s.rd(a + i & 0xffff) for i in range(n))
    def w16(s, a): return s.rd(a) | s.rd(a + 1 & 0xffff) << 8
    def put(s, a, data):
        for i, b in enumerate(data): s.wr(a + i, b)
    def bank(s, o):
        """puts the bank(s) of a PRG offset in place; the answer is the address"""
        if o >= s.size - 0x4000: return 0xc000 + (o & 0x3fff)
        if s.mmc1: s.win[0] = o >> 13 & ~1; s.win[1] = s.win[0] + 1; return 0x8000 + (o & 0x3fff)
        b = o >> 13; at = s.R.base(o) - 0x8000 >> 13; s.win[at] = b
        if at == 0 and b + 1 < s.size // 0x2000 - 2: s.win[1] = b + 1
        elif at == 1 and b: s.win[0] = b - 1
        return 0x8000 + at * 0x2000 + (o & 0x1fff)
    def call(s, f, *args, limit=3000000, offset=False):
        """a script routine (arguments on the script stack); our own short script calls it.  f: PRG offset, or an address from $C000 on (offset=True: always an offset)"""
        a = s.bank(f) if offset or f < 0xc000 or f >= 0x10000 else f; w = lambda v: bytes([v & 255, v >> 8 & 255])
        sy = lambda *q: b''.join(b'\x8e' + w(v) for v in reversed(q)) + b'\xe9' + w(s.sysc) + bytes([2 * len(q)])
        c = (sy(23, s.win[0] >> 1) if 23 in s.pass_ else b'') if s.mmc1 else sy(3, 1, s.win[0] | 0x80) + sy(3, 2, s.win[1] | 0x80)     # the game's own notes of which bank is where
        c = s.R.sig + w(0) + c + b''.join(b'\x8e' + w(v) for v in reversed(args)) + b'\xe9' + w(a) + bytes([2 * len(args)])
        s.put(s.ORG, c); s.end = s.ORG + len(c); s.m[2:4] = w(s.TOP); s.m[4:6] = w(s.TOP); s.sp = 0xff; s.run(s.ORG, limit); return s.m[8] | s.m[9] << 8
    def system(s):
        n = s.m[0x50]; a = tuple(s.m[0x52 + 2 * i] | s.m[0x53 + 2 * i] << 8 for i in range(11)); L = None
        if s.mmc1:
            if n == 20: k = (a[3] - a[1] + 1) * (a[4] - a[2] + 1); L = (s.data(a[6] & 255, a[5], k), b'')
            elif n == 1: L = (s.data(a[0] & 255, a[1], min(a[3], 512) * 16), b''); s.vram[a[2] & 0x3fff:(a[2] & 0x3fff) + len(L[0])] = L[0]; s.vram = s.vram[:0x4000]
        elif n in (8, 9) and a[2] * a[3] <= 1024 and a[6] & 0xff >= 0x80:
            k = a[2] * a[3]; L = (s.data(a[6] & 255, a[4], k), s.data(a[6] & 255, a[5], k))
        s.log.append((n, a, L)); s.m[0x66] = s.m[0x67] = 0
    def data(s, b, a, n):
        """n bytes at address a, from data bank b ($FF with an address in RAM: RAM)"""
        if a < 0x8000 or a >= 0xc000 or not s.mmc1 and a < 0xa000: return s.peek(a, n)     # MMC5: the draw function only changes the bank at $A000
        o = (b << 14) + (a & 0x3fff) if s.mmc1 else ((b & 0x7f) << 13) + (a & 0x1fff); o %= s.size; return bytes(s.d[o:o + n])
    def run(s, pc, limit):
        m = s.m; rd = s.rd; n = 0; trap = (0xffde, 0xfff8, 0xfffe)
        a, x, y, sp, c, z, ng, v = s.a, s.x, s.y, s.sp, s.cf, s.zf, s.nf, s.vf
        while True:
            n += 1
            if n > limit: raise Endless(f'{pc:04X} after {limit} instructions')
            op = rd(pc)
            if op not in OPS: raise Endless(f'unknown instruction {op:02X} at {pc:04X}')
            t, k = OPS[op]; l = LEN[k]; p1 = rd(pc + 1 & 0xffff) if l > 1 else 0; p2 = rd(pc + 2 & 0xffff) if l > 2 else 0; q = pc; pc = pc + l & 0xffff
            if k == 'i': e = q + 1
            elif k == 'z': e = p1
            elif k == 'zx': e = p1 + x & 255
            elif k == 'zy': e = p1 + y & 255
            elif k == 'a': e = p1 | p2 << 8
            elif k == 'ax': e = (p1 | p2 << 8) + x & 0xffff
            elif k == 'ay': e = (p1 | p2 << 8) + y & 0xffff
            elif k == 'ix': e = m[p1 + x & 255] | m[p1 + x + 1 & 255] << 8
            elif k == 'iy': e = (m[p1] | m[p1 + 1 & 255] << 8) + y & 0xffff
            elif k == 'r':
                e = pc + (p1 - 256 if p1 > 127 else p1) & 0xffff
                if {'bne': not z, 'beq': z, 'bcc': not c, 'bcs': c, 'bpl': not ng, 'bmi': ng, 'bvc': not v, 'bvs': v}[t]: pc = e
                continue
            else: e = 0
            if t == 'lda':
                if e == s.end and k == 'iy': break                       # the interpreter wants the instruction after our call: finished
                a = rd(e); r = a
            elif t == 'sta': s.wr(e, a); continue
            elif t == 'ldy': y = rd(e); r = y
            elif t == 'ldx': x = rd(e); r = x
            elif t == 'stx': s.wr(e, x); continue
            elif t == 'sty': s.wr(e, y); continue
            elif t == 'iny': y = y + 1 & 255; r = y
            elif t == 'dey': y = y - 1 & 255; r = y
            elif t == 'inx': x = x + 1 & 255; r = x
            elif t == 'dex': x = x - 1 & 255; r = x
            elif t in ('inc', 'dec'): r = rd(e) + (1 if t == 'inc' else -1) & 255; s.wr(e, r)
            elif t in ('adc', 'sbc'):
                w = rd(e) ^ (0 if t == 'adc' else 255); r = a + w + c; v = (~(a ^ w) & (a ^ r) & 128) >> 7; c = r >> 8; a = r = r & 255
            elif t in ('cmp', 'cpx', 'cpy'): r = {'cmp': a, 'cpx': x, 'cpy': y}[t] - rd(e); c = int(r >= 0); r &= 255
            elif t == 'and': a &= rd(e); r = a
            elif t == 'ora': a |= rd(e); r = a
            elif t == 'eor': a ^= rd(e); r = a
            elif t in ('asl', 'lsr', 'rol', 'ror'):
                w = a if k in ('', 'A') else rd(e)
                if t == 'asl': r = w << 1; c, r = r >> 8, r & 255
                elif t == 'rol': r = w << 1 | c; c, r = r >> 8, r & 255
                elif t == 'lsr': c, r = w & 1, w >> 1
                else: c, r = w & 1, w >> 1 | c << 7
                if k in ('', 'A'): a = r
                else: s.wr(e, r)
            elif t == 'bit': w = rd(e); z = int(not a & w); ng = w >> 7; v = w >> 6 & 1; continue
            elif t == 'tax': x = a; r = a
            elif t == 'tay': y = a; r = a
            elif t == 'txa': a = x; r = a
            elif t == 'tya': a = y; r = a
            elif t == 'tsx': x = sp; r = x
            elif t == 'txs': sp = x; continue
            elif t == 'clc': c = 0; continue
            elif t == 'sec': c = 1; continue
            elif t == 'pha': m[0x100 + sp] = a; sp = sp - 1 & 255; continue
            elif t == 'pla': sp = sp + 1 & 255; a = m[0x100 + sp]; r = a
            elif t == 'php': m[0x100 + sp] = c | z << 1 | v << 6 | ng << 7 | 0x30; sp = sp - 1 & 255; continue
            elif t == 'plp' or t == 'rti':
                sp = sp + 1 & 255; w = m[0x100 + sp]; c, z, v, ng = w & 1, w >> 1 & 1, w >> 6 & 1, w >> 7
                if t == 'rti': pc = m[0x100 + (sp + 1 & 255)] | m[0x100 + (sp + 2 & 255)] << 8; sp = sp + 2 & 255
                continue
            elif t == 'jsr':
                r = pc - 1; m[0x100 + sp] = r >> 8; m[0x100 + (sp - 1 & 255)] = r & 255; sp = sp - 2 & 255; pc = e; continue
            elif t == 'rts': pc = (m[0x100 + (sp + 1 & 255)] | m[0x100 + (sp + 2 & 255)] << 8) + 1 & 0xffff; sp = sp + 2 & 255; continue
            elif t == 'jmp':
                if k == 'a': pc = e
                else:
                    e = p1 | p2 << 8
                    if e in trap and m[0x50] not in s.pass_:
                        s.system(); sp = sp + 1 & 255; w = m[0x100 + sp]; c, z, v, ng = w & 1, w >> 1 & 1, w >> 6 & 1, w >> 7
                        pc = m[0x100 + (sp + 1 & 255)] | m[0x100 + (sp + 2 & 255)] << 8; sp = sp + 2 & 255; continue
                    pc = rd(e) | rd(e + 1) << 8
                continue
            elif t == 'brk': raise Endless(f'BRK at {q:04X}')
            else: continue                                        # nop, sei, cli, cld, clv
            z = int(r == 0); ng = r >> 7
        s.a, s.x, s.y, s.sp, s.cf, s.zf, s.nf, s.vf, s.n = a, x, y, sp, c, z, ng, v, n
