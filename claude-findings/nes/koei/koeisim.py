"""A model of Koei's script machine in Python, written from the DOCUMENTED meaning of every instruction (README-script.md),
not from the 6502 handlers. koeibench.py runs the same small scripts here and on the real interpreter in MesenCE and compares the two.

  M = Machine(mem); M.enter(addr, sp); M.run(stop)      mem: bytearray of 64K; stops when a script calls the address `stop`
Registers: A and B (32 bits each, 16 bit instructions use and change the low half only), sp, fp, ip.
Known differences between the plain meaning and the real machine are in QUIRKS and are switched on by Machine(mem, real=True).
"""
QUIRKS = {
 'not32': '$B7 $28 (A=!A) does not store its answer: it gives A!=0, the same as $B7 $1D',
 'shift': 'shifts ($BD-$BF) count the low byte of B, and then 256 more for each step of the high byte while it is 1-$80: from $8100 on only the low byte counts',
 'sdiv32': '$B7 $02 and $1E with a negative B divide by |B|-1 (the change of sign forgets the +1)',
}
def s16(v): v &= 0xffff; return v - 0x10000 if v & 0x8000 else v
def s32(v): v &= 0xffffffff; return v - (1 << 32) if v >> 31 else v
def s8(v): return v - 256 if v & 128 else v

def udiv(a, b, bits):
    """what the shift-and-subtract loop gives; also for b = 0: all ones, and the rest is a"""
    return ((1 << bits) - 1, a) if b == 0 else (a // b, a % b)
def sdiv(a, b, bits, conv, off=0):
    """signed: cut off towards 0, the rest has the sign of a"""
    a, b = conv(a), conv(b); m = (1 << bits) - 1
    ab = (abs(b) - (off if b < 0 else 0)) & m
    q, r = udiv(abs(a), ab, bits)
    return (-q if (a < 0) != (b < 0) else q) & m, (-r if a < 0 else r) & m
def count(b):
    """how often the 16 bit shifts really shift, and the B that they leave behind"""
    n, h = b & 255, b >> 8
    while True:
        h = h - 1 & 255
        if h > 127: return n, b & 255 | h << 8
        n += 256
def shl(a, n, bits): return (a << n) & ((1 << bits) - 1) if n < bits else 0
def shr(a, n): return a >> n

class Stop(Exception): pass

class Machine:
    def __init__(s, mem, interp, real=False):
        s.m = mem; s.interp = interp; s.real = real; s.A = s.B = 0; s.sp = s.fp = s.ip = 0; s.native = {}; s.ignore = set()
    def r8(s, a): return s.m[a & 0xffff]
    def r16(s, a): return s.r8(a) | s.r8(a + 1) << 8
    def r32(s, a): return s.r16(a) | s.r16(a + 2) << 16
    def w8(s, a, v): s.m[a & 0xffff] = v & 255
    def w16(s, a, v): s.w8(a, v); s.w8(a + 1, v >> 8)
    def w32(s, a, v): s.w16(a, v); s.w16(a + 2, v >> 16)
    def push(s, v): s.sp = s.sp - 2 & 0xffff; s.w16(s.sp, v)
    def pop(s): v = s.r16(s.sp); s.sp = s.sp + 2 & 0xffff; return v
    a16 = property(lambda s: s.A & 0xffff, lambda s, v: setattr(s, 'A', s.A & 0xffff0000 | v & 0xffff))
    b16 = property(lambda s: s.B & 0xffff, lambda s, v: setattr(s, 'B', s.B & 0xffff0000 | v & 0xffff))
    def enter(s, addr):
        """a routine: jsr INTERP, size of the locals (negative). The old sp, fp, ip go to fp+2, +4, +6."""
        assert s.r8(addr) == 0x20 and s.r16(addr + 1) == s.interp, 'not a script routine: %04X' % addr
        f = s.sp - 9 & 0xffff; s.w16(f + 2, s.sp); s.w16(f + 4, s.fp); s.w16(f + 6, s.ip); s.ignore |= {f, f + 1}   # fp+0: return address in 6502
        s.sp = f + s.r16(addr + 3) & 0xffff; s.fp = f; s.ip = addr + 5
    def leave(s): f = s.fp; s.sp = s.r16(f + 2); s.fp = s.r16(f + 4); s.ip = s.r16(f + 6)
    def call(s, t, clean=0):
        if t == s.stop: s.push(s.ip); raise Stop
        s.push(s.ip)
        if t in s.native: s.native[t](s)
        else:
            d = s.fp; s.enter(t); inner = s.fp
            while True:
                if s.step(): break
        s.sp = s.sp + 2 + clean & 0xffff
    def b(s): v = s.r8(s.ip); s.ip += 1; return v
    def w(s): v = s.r16(s.ip); s.ip += 2; return v
    def run(s, stop):
        s.stop = stop
        try:
            for _ in range(5000):
                if s.step(): return 'returned'
            return 'endless'
        except Stop: return 'stop'
    def step(s):
        c = s.b(); F = s.fp
        small = lambda i: F - 24 + 2 * i if i < 12 else F + 11 + 2 * (i - 12)
        h, l = c >> 4, c & 15
        if h == 0: s.a16 = s.r16(small(l))
        elif h == 1: s.b16 = s.r16(small(l))
        elif h == 2: s.w16(small(l), s.a16)
        elif h == 3: s.push(s.r16(small(l)))
        elif h == 4: s.a16 = l
        elif h == 5: s.b16 = l
        elif h == 6: s.push(l)
        elif h == 7: s.a16 = s.a16 + l
        elif 0x81 <= c <= 0x88:
            a = F + (s8(s.b()) if c & 1 else s.w())
            k = (c - 0x81) >> 1
            if k == 0: s.a16 = s.r16(a)
            elif k == 1: s.b16 = s.r16(a)
            elif k == 2: s.w16(a, s.a16)
            else: s.push(s.r16(a))
        elif 0x89 <= c <= 0x90:
            v = s8(s.b()) if c & 1 else s.w(); k = (c - 0x89) >> 1
            if k == 0: s.a16 = v
            elif k == 1: s.b16 = v
            elif k == 2: s.push(v & 0xffff)
            else: s.a16 = s.a16 + v
        elif 0xa0 <= c <= 0xa3:
            a = F + s.w()
            if c == 0xa0: s.a16 = s.r8(a)
            elif c == 0xa1: s.b16 = s.r8(a)
            elif c == 0xa2: s.w8(a, s.A)
            else: s.push(s.r8(a))
        elif c == 0xa4: s.a16 = s.r16(s.w())
        elif c == 0xa5: s.a16 = s.r8(s.w())
        elif c == 0xa6: s.b16 = s.r16(s.w())
        elif c == 0xa7: s.b16 = s.r8(s.w())
        elif c == 0xa8: s.w16(s.w(), s.a16)
        elif c == 0xa9: s.w8(s.w(), s.A)
        elif c == 0xaa: s.push(s.r16(s.w()))
        elif c == 0xab: s.push(s.r8(s.w()))
        elif c == 0xac: s.call(s.w())
        elif c == 0xdd: s.call(s.a16)
        elif c == 0xe9: t = s.w(); s.callclean(t, s.r8(s.ip))
        elif c == 0xea: s.callclean(s.a16, s.r8(s.ip))
        elif c == 0xad:
            n = s.w()
            for i in range(n): s.w8(s.b16 + i, s.r8(s.a16 + i))
            s.a16 = s.a16 + (n & 0xff00); s.b16 = s.b16 + (n & 0xff00)            # 256 or more: both move on by the whole pages
        elif c == 0xae: s.sp = s.sp + s.b() & 0xffff
        elif c == 0xaf: s.sp = s.sp + s.w() & 0xffff
        elif c == 0xb0: s.a16 = s.r16(s.a16)
        elif c == 0xd3: s.a16 = s.r8(s.a16)
        elif c == 0xb1: s.b16 = s.pop(); s.w16(s.b16, s.a16)
        elif c == 0xd4: s.b16 = s.pop(); s.w8(s.b16, s.A)
        elif c == 0xb2: pass
        elif c == 0xb3: s.push(s.a16)
        elif c == 0xb4: s.b16 = s.pop()
        elif c == 0xcd: s.a16, s.b16 = s.b16, s.a16
        elif 0xb5 <= c <= 0xbf and c != 0xb7 or 0xda <= c <= 0xdc:
            a, b = s.a16, s.b16
            if s.real and 0xbd <= c <= 0xbf: b, s.b16 = count(b)
            s.a16 = {0xb5: lambda: a * b, 0xb6: lambda: sdiv(a, b, 16, s16)[0], 0xb8: lambda: udiv(a, b, 16)[0], 0xb9: lambda: sdiv(a, b, 16, s16)[1],
                     0xba: lambda: udiv(a, b, 16)[1], 0xbb: lambda: a + b, 0xbc: lambda: a - b, 0xbd: lambda: shl(a, b, 16), 0xbe: lambda: shr(a, b),
                     0xbf: lambda: shr(s16(a), b), 0xda: lambda: a & b, 0xdb: lambda: a | b, 0xdc: lambda: a ^ b}[c]()
        elif 0xc0 <= c <= 0xc9: s.a16 = s.cmp(c - 0xc0, s.a16, s.b16, s16)
        elif c == 0xca: s.a16 = not s.a16
        elif c == 0xcb: s.a16 = -s.a16
        elif c == 0xcc: s.a16 = ~s.a16
        elif c == 0xcf: s.leave(); return True
        elif c == 0xd0: s.a16 = s.a16 + 1
        elif c == 0xd1: s.a16 = s.a16 - 1
        elif c == 0xd2: s.a16 = s.a16 * 2
        elif c == 0xd5:
            o = s.ip; i = s.a16 = s.a16 + s.r16(o) & 0xffff                 # A is the number of the line afterwards
            s.ip = s.r16(o + 6 + 2 * i) if i < s.r16(o + 2) else s.r16(o + 4)
        elif c == 0xd9:
            n = s.w(); o = s.ip
            for i in range(n):
                if s.r16(o + 4 * i) == s.a16: s.ip = s.r16(o + 4 * i + 2); break
            else: s.ip = s.r16(o + 4 * n)
        elif 0xd6 <= c <= 0xd8:
            t = s.w(); s.jump(c - 0xd6, t)
        elif 0xe3 <= c <= 0xe5: n = s.b(); s.jump(c - 0xe3, s.ip + n - 256)
        elif 0xe6 <= c <= 0xe8: n = s.b(); s.jump(c - 0xe6, s.ip + n)
        elif c == 0xde: s.a16 = F + s.w()
        elif c == 0xdf: s.b16 = F + s.w()
        elif 0xe0 <= c <= 0xe2:
            w, f = s.b(), s.b(); m = (1 << w) - 1; p = s.a16 if c < 0xe2 else s.b16
            if c == 0xe2: s.a16 = (s.a16 & m) << f; s.w16(p, s.r16(p) & ~(m << f) | s.a16)
            else:
                v = s.r16(p) >> f & m
                if c == 0xe0 and v >> (w - 1) & 1: v |= ~m
                s.a16 = v
        elif c == 0xb7: s.long(s.b())
        else: raise ValueError('opcode %02X' % c)
    def callclean(s, t, n):
        if t == s.stop: s.push(s.ip); raise Stop
        ip = s.ip; s.call(t); s.ip = ip + 1; s.sp = s.sp + n & 0xffff
    def jump(s, k, t):
        if k == 0 or (k == 1) == (s.a16 != 0): s.ip = t & 0xffff
    def cmp(s, k, a, b, conv):
        """== != < <= > >= and the last four without sign"""
        if k < 6: a, b = conv(a), conv(b)
        else: k -= 4
        return int([a == b, a != b, a < b, a <= b, a > b, a >= b][k])
    def long(s, n):
        a, b = s.A, s.B; M = 0xffffffff; off = 1 if s.real else 0
        if n in (1, 3, 4): s.A = {1: a * b, 3: a + b, 4: a - b}[n] & M
        elif n in (2, 0x1e): s.A = sdiv(a, b, 32, s32, off)[n == 0x1e]
        elif n in (0x2e, 0x2f): s.A = udiv(a, b, 32)[n == 0x2f]
        elif n == 5: s.A = -a & M
        elif 6 <= n <= 0xb: s.a16 = s.cmp(n - 6, a, b, s32)
        elif 0x29 <= n <= 0x2c: s.a16 = s.cmp(n - 0x29 + 6, a, b, s32)
        elif 0xc <= n <= 0x13:
            p = s.w() + (s.fp if n < 0x10 else 0) & 0xffff; k = n & 3
            if k == 0: s.A = s.r32(p)
            elif k == 1: s.B = s.r32(p)
            elif k == 2: s.w32(p, a)
            else: s.sp = s.sp - 4 & 0xffff; s.w32(s.sp, s.r32(p))
        elif n == 0x14: s.sp = s.sp - 4 & 0xffff; s.w32(s.sp, a)
        elif n == 0x15: s.B = s.r32(s.sp); s.sp = s.sp + 4 & 0xffff
        elif n == 0x16: s.A = s.r32(s.a16)
        elif n == 0x17: s.b16 = s.pop(); s.w32(s.b16, a)
        elif n == 0x18: s.A = s.r32(s.ip); s.ip += 4
        elif n == 0x19: s.B = s.r32(s.ip); s.ip += 4
        elif n == 0x1a: s.A, s.B = b, a
        elif n == 0x1b: s.A = a + 1 & M
        elif n == 0x1c: s.A = a - 1 & M
        elif n == 0x1d: s.a16 = a != 0
        elif n == 0x1f: s.A = shl(a, b, 32) if b < 1 << 31 else a
        elif n == 0x20: s.A = shr(s32(a), b) & M if b < 1 << 31 else a
        elif n == 0x2d: s.A = shr(a, b) if b < 1 << 31 else a
        elif n == 0x21: s.A = a ^ M
        elif n == 0x22: s.A = a & b
        elif n == 0x23: s.A = a | b
        elif n == 0x24: s.A = a ^ b
        elif n == 0x25: s.A = s16(a) & M
        elif n == 0x26: s.A = a & 0xffff
        elif n == 0x27: pass
        elif n == 0x28: s.a16 = (a != 0) if s.real else (a == 0)
        else: raise ValueError('opcode B7 %02X' % n)
