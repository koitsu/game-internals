"""Disassembler for the script language (a small stack machine) of Koei's Famicom games.

Found in Suikoden - Tenmei no Chikai (J): a script routine is `jsr INTERP`, a word (size of the locals, negative), then opcodes.
The interpreter has two 16 bit registers, A ($08) and B ($0C), a stack ($02) and a frame ($04).
  python koei.py "ROM start" funcs                       every routine: PRG offset, size of the locals
  python koei.py "ROM start" dis OFFSET [COUNT]          opcodes from a PRG offset (hex)
  python koei.py "ROM start" func OFFSET                 the whole routine that starts at, or holds, this PRG offset
  python koei.py "ROM start" flat OFFSET[:FROM[:N]] ...  routines on few lines, each from CPU address FROM on, N instructions (130)
  python koei.py "ROM start" code OFFSET ... | all      whole routines with if, else, while, do, loop and switch in place of the jumps (koeiblocks.py)
  python koei.py "ROM start" find TEXT                   every routine line that holds TEXT (e.g. "call EE39")
Calls of known shared routines are shown with their names (koeinames.json).
Locals: v-2, v-4 ...; arguments: arg1, arg2 (arg1 = pushed last). The opcode meaning was read from the handlers at $EC39/$ED39.
INTERP is found by itself. Every routine of all 27 Koei ROM images decodes without an unknown opcode
or a gap (koeigaps.py), and the instructions were tested in MesenCE (koeibench.py). The language is explained in
README-script.md.
"""
import sys, os, re, glob, argparse
import koeinames
START = os.getcwd(); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))      # roms/, tools/ and work/ are in the project folder, wherever the scripts are started
def given(path):
    """a file name from the command line, seen from the folder where the script was started"""
    return os.path.join(START, path)

OP = {}
for i in range(12):
    n = f'v{2*i-24}'
    OP[i] = (f'A={n}', ''); OP[0x10+i] = (f'B={n}', ''); OP[0x20+i] = (f'{n}=A', ''); OP[0x30+i] = (f'push {n}', '')
for i in range(4):
    n = f'arg{i+1}'
    OP[12+i] = (f'A={n}', ''); OP[0x1c+i] = (f'B={n}', ''); OP[0x2c+i] = (f'{n}=A', ''); OP[0x3c+i] = (f'push {n}', '')
for i in range(16):
    OP[0x40+i] = (f'A={i}', ''); OP[0x50+i] = (f'B={i}', ''); OP[0x60+i] = (f'push {i}', ''); OP[0x70+i] = (f'A+={i}', '')
# operand kinds: b signed byte, u unsigned byte, w word, l local by byte, L local by word, r back u8, f forward u8, j absolute jump, c call abs, C call abs + clean up
OP.update({
 0x81: ('A={}', 'l'), 0x82: ('A={}', 'L'), 0x83: ('B={}', 'l'), 0x84: ('B={}', 'L'), 0x85: ('{}=A', 'l'), 0x86: ('{}=A', 'L'),
 0x87: ('push {}', 'l'), 0x88: ('push {}', 'L'), 0x89: ('A={}', 'b'), 0x8a: ('A={}', 'w'), 0x8b: ('B={}', 'b'), 0x8c: ('B={}', 'w'),
 0x8d: ('push {}', 'b'), 0x8e: ('push {}', 'w'), 0x8f: ('A+={}', 'b'), 0x90: ('A+={}', 'w'),
 0xa0: ('A=byte {}', 'L'), 0xa1: ('B=byte {}', 'L'), 0xa2: ('byte {}=A', 'L'), 0xa3: ('push byte {}', 'L'),
 0xa4: ('A=[{}]', 'w'), 0xa5: ('A=byte[{}]', 'w'), 0xa6: ('B=[{}]', 'w'), 0xa7: ('B=byte[{}]', 'w'),
 0xa8: ('[{}]=A', 'w'), 0xa9: ('byte[{}]=A', 'w'), 0xaa: ('push [{}]', 'w'), 0xab: ('push byte[{}]', 'w'),
 0xac: ('call {}', 'c'), 0xad: ('copy A->B {}', 'w'), 0xae: ('drop {}', 'u'), 0xaf: ('drop {}', 'w'),
 0xb0: ('A=[A]', ''), 0xb1: ('pop B; [B]=A', ''), 0xb2: ('nothing', ''), 0xb3: ('push A', ''), 0xb4: ('pop B', ''),
 0xb5: ('A*=B', ''), 0xb6: ('A/=B', ''), 0xb7: ('', '3'), 0xb8: ('A/=B u', ''), 0xb9: ('A%=B', ''), 0xba: ('A%=B u', ''),
 0xbb: ('A+=B', ''), 0xbc: ('A-=B', ''), 0xbd: ('A<<=B', ''), 0xbe: ('A>>=B u', ''), 0xbf: ('A>>=B', ''),
 0xc0: ('A=A==B', ''), 0xc1: ('A=A!=B', ''), 0xc2: ('A=A<B', ''), 0xc3: ('A=A<=B', ''), 0xc4: ('A=A>B', ''), 0xc5: ('A=A>=B', ''),
 0xc6: ('A=A<B u', ''), 0xc7: ('A=A<=B u', ''), 0xc8: ('A=A>B u', ''), 0xc9: ('A=A>=B u', ''), 0xca: ('A=!A', ''), 0xcb: ('A=-A', ''),
 0xcc: ('A=~A', ''), 0xcd: ('swap A,B', ''), 0xcf: ('return', ''), 0xd0: ('A++', ''), 0xd1: ('A--', ''), 0xd2: ('A*=2', ''),
 0xd3: ('A=byte[A]', ''), 0xd4: ('pop B; byte[B]=A', ''), 0xd5: ('switch', 's'), 0xd6: ('jmp {}', 'j'), 0xd7: ('if A jmp {}', 'j'),
 0xd8: ('if !A jmp {}', 'j'), 0xd9: ('case', 'k'), 0xda: ('A&=B', ''), 0xdb: ('A|=B', ''), 0xdc: ('A^=B', ''), 0xdd: ('call [A]', ''),
 0xde: ('A=&{}', 'L'), 0xdf: ('B=&{}', 'L'), 0xe0: ('A=bits[A] signed', 'B'), 0xe1: ('A=bits[A]', 'B'), 0xe2: ('bits[B]=A', 'B'),
 0xe3: ('jmp {}', 'r'), 0xe4: ('if A jmp {}', 'r'), 0xe5: ('if !A jmp {}', 'r'), 0xe6: ('jmp {}', 'f'), 0xe7: ('if A jmp {}', 'f'),
 0xe8: ('if !A jmp {}', 'f'), 0xe9: ('call {}', 'C'), 0xea: ('call [A] clean {}', 'u')})
# $B7 N: the same on 32 bits (A = $08-$0B, B = $0C-$0F). N = place in this list; L = local by word, w = address, d = constant of 4 bytes
OP32 = [None, 'A*=B', 'A/=B', 'A+=B', 'A-=B', 'A=-A', 'A=A==B', 'A=A!=B', 'A=A<B', 'A=A<=B', 'A=A>B', 'A=A>=B', 'L A={}', 'L B={}', 'L {}=A', 'L push {}',
 'w A=[{}]', 'w B=[{}]', 'w [{}]=A', 'w push [{}]', 'push A', 'pop B', 'A=[A]', 'pop B(16 bits); [B]=A', 'd A={}', 'd B={}', 'swap A,B', 'A++', 'A--',
 'A=A!=0', 'A%=B', 'A<<=B', 'A>>=B', 'A=~A', 'A&=B', 'A|=B', 'A^=B', 'A=signed 16 bits of A', 'A=unsigned 16 bits of A', 'to 16 bits (nothing)', 'A=A!=0 (meant: !A)',
 'A=A<B u', 'A=A<=B u', 'A=A>B u', 'A=A>=B u', 'A>>=B u', 'A/=B u', 'A%=B u']
HEAD = bytes.fromhex('688508688509688500688501a00738a502e9')

def options(doc):
    """the argparse parser that all scripts use; --help shows the text at the top of the script"""
    return argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
def hex_number(x): return int(x, 16)
def place(x):
    """OFFSET[:FROM[:N]] of `flat`"""
    o, a, n = (x.split(':') + ['', ''])[:3]; return x, int(o, 16), int(a or '0', 16), int(n or 130)

def rom_file(name):
    """path of the ROM with this file name, or else of the first one that starts with it"""
    L = [x for x in glob.glob('roms/**/*.nes', recursive=True) if os.path.basename(x).startswith(name)]
    if not L: sys.exit(f'no ROM starts with "{name}"')
    return next((x for x in L if os.path.basename(x) == name), L[0])
def koei_roms():
    """the file names of all ROMs with Koei's interpreter"""
    for p in sorted(glob.glob('roms/**/*.nes', recursive=True)):
        r = open(p, 'rb').read()
        if r[16:16 + r[4] * 16384].find(HEAD) >= 0: yield os.path.basename(p)

class Rom:
    """d = the program (PRG), chr = the pictures (CHR), starts = the places of all routines"""
    def __init__(s, name):
        s.file = rom_file(name)
        r = open(s.file, 'rb').read(); s.d = d = r[16:16 + r[4] * 16384]; s.chr = r[16 + len(d):]
        i = d.find(HEAD); assert i >= 0, 'no interpreter found'
        s.interp = 0xc000 | (i & 0x3fff)
        s.sig = bytes([0x20, s.interp & 255, s.interp >> 8]); s.starts = []
        i = -1
        while (i := d.find(s.sig, i + 1)) >= 0: s.starts.append(i)
    def w(s, o): return s.d[o] | s.d[o + 1] << 8
    def base(s, o):
        """CPU address of an 8K bank: fixed banks by place, others by the most common target of the jumps in it."""
        b = o >> 13
        if b == (len(s.d) >> 13) - 1: return 0xe000
        if b == (len(s.d) >> 13) - 2: return 0xc000
        if not hasattr(s, 'bs'): s.bs = {}
        if b not in s.bs:
            c = {0x8000: 0, 0xa000: 0, 0xc000: 0}
            for f in [x for x in s.starts if x >> 13 == b]:
                for a in range(f & 0x1fff, 0x1fff):
                    o2 = (b << 13) + a
                    if o2 > f + 200: break
                    if s.d[o2] in (0xd6, 0xd7, 0xd8):
                        t = s.w(o2 + 1)
                        if (t & 0xe000) in c and 0 < abs((t & 0x1fff) - a) < 400: c[t & 0xe000] += 1
            if any(c.values()): s.bs[b] = max(c, key=c.get)
            else: s.bs[b] = 0xa000 if b and s.starts and any(x >> 13 == b - 1 for x in s.starts) and s.base(o - 0x2000) == 0x8000 else 0x8000   # no jumps: the rest of the bank before it
        return s.bs[b]
    def off(s, o, v):
        """PRG offset of the jump target v, seen from offset o. A routine can run over the end of its 8K bank into the next one."""
        t = (o & ~0x1fff) + v - s.base(o)
        return t if (v & 0xe000) - s.base(o) in (0, 0x2000, -0x2000) else (o & ~0x1fff) + (v & 0x1fff)
    def step(s, o):
        """(length, text, jump targets as PRG offsets)"""
        d = s.d; bank = o & ~0x1fff; base = s.base(o); c = d[o]
        def sb(v): return v - 256 if v > 127 else v
        def sw(v): return v - 65536 if v > 32767 else v
        def loc(v): return f'arg{(v - 11) // 2 + 1}' if v >= 11 and v % 2 else f'v{v}'
        if c not in OP: return 1, f'?? {c:02X}', []
        t, k = OP[c]
        if k == '': return 1, t, []
        if k == '3':
            n = d[o+1]
            if not 0 < n < len(OP32): return 1, f'?? B7 {n:02X}', []
            t = OP32[n]; k = t[0] if t[1] == ' ' and t[0] in 'Lwd' else ''; t = '32: ' + t[2 if k else 0:]
            if k == 'd': return 6, t.format(s.w(o+2) | s.w(o+4) << 16), []
            if k: v = s.w(o+2); return 4, t.format(loc(sw(v)) if k == 'L' else f'${v:04X}'), []
            return 2, t, []
        if k == 'B': return 3, t + f' (width {d[o+1]}, from bit {d[o+2]})', []
        if k == 'b': return 2, t.format(sb(d[o+1])), []
        if k == 'u': return 2, t.format(d[o+1]), []
        if k == 'l': return 2, t.format(loc(sb(d[o+1]))), []
        if k == 'L': return 3, t.format(loc(sw(s.w(o+1)))), []
        if k == 'w': v = s.w(o+1); return 3, t.format(f'${v:04X}'), []
        if k in 'rf':
            a = o + 2 + d[o+1] - (256 if k == 'r' else 0); return 2, t.format(f'${base + a - bank:04X}'), [a]
        if k == 'j': v = s.w(o+1); return 3, t.format(f'${v:04X}'), [s.off(o, v)]
        if k == 'c': return 3, t.format(f'{s.w(o+1):04X}'), []
        if k == 'C': return 4, t.format(f'{s.w(o+1):04X}') + f' ({d[o+3] // 2} args)', []
        if k == 's':
            lo = (-s.w(o+1)) & 0xffff; n = s.w(o+3); T = [s.w(o+5)] + [s.w(o+7+2*i) for i in range(min(n, 300))]
            return 7 + 2*n, f'switch A from {lo}: ' + ' '.join(f'{lo + i & 0xffff}:{x:04X}' for i, x in enumerate(T[1:])) + f' else {T[0]:04X}', [s.off(o, x) for x in T]
        n = s.w(o+1); n = min(n, 300); T = [(s.w(o+3+4*i), s.w(o+5+4*i)) for i in range(n)]; e = s.w(o+3+4*n)
        return 5 + 4*n, 'case A ' + ' '.join(f'{a}(${a:X}):{x:04X}' for a, x in T) + f' else {e:04X}', [s.off(o, x) for _, x in T] + [s.off(o, e)]
    def end(s, f):
        """where the routine at f must have ended: the next routine or the end of the memory window ($BFFF, $FFFF)"""
        return min([x for x in s.starts if x > f][:1] + [(f | 0x1fff) + 1 + (0x2000 if s.base(f) in (0x8000, 0xc000) else 0), len(s.d)])
    def func(s, f):
        """lines of one routine, following all jumps: {offset: (length, text)}"""
        todo = [f + 5]; L = {}; end = s.end(f)
        while todo:
            o = todo.pop()
            while f < o < end and o not in L:
                n, t, J = s.step(o); L[o] = (n, t); todo += J
                if t == 'return' or t.startswith(('jmp', 'switch', 'case', '??')): break
                o += n
        return dict(sorted(L.items()))
    def name(s, o, v, before):
        """the name for a call of address v at offset o"""
        if not hasattr(s, 'names'): s.names = koeinames.load(s.file)
        top = len(s.d) - 0x4000
        if v < 0x8000: return ''
        n = s.names.get(top + v - 0xc000 if v >= 0xc000 else s.off(o, v), '')
        if n == 'far_call' and len(before) > 1:                       # the last two pushes: address, bank
            x = [int(y[5:].lstrip('$'), 16 if '$' in y else 10) if re.fullmatch(r'push (\$[0-9A-F]+|\d+)', y) else None for y in before[-3:]]
            for bank, a in ((x[-1], x[-2]), (x[-2], x[-3] if len(x) > 2 else None)):
                if None not in (bank, a) and 0x8000 <= a < 0xc000:
                    m = s.names.get(((bank << 13) + (a & 0x1fff)) % len(s.d) if len(s.d) > 0x40000 or bank >= 0x80 else (bank << 14) + (a & 0x3fff))
                    if m: return 'far_call ' + m
        return n
    def show(s, o, t, before=()):
        """one line; calls of known routines get their names (before = the texts of the lines before, for calls into other banks)"""
        n = ''
        if t.startswith('call ') and t[5] != '[': n = s.name(o, int(t[5:9], 16), before)
        return f'{o:05X} {s.base(o) + (o & 0x1fff):04X}  {t}' + (f'   ; {n}' if n else '')

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    p = options(__doc__); p.add_argument('rom', metavar='ROM', help='beginning of the file name'); sub = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    sub.add_parser('funcs', help='every routine')
    q = sub.add_parser('code', help='routines with if, while, switch in place of jumps'); q.add_argument('offsets', nargs='+', metavar='OFFSET', help='PRG offset (hex) in a routine, or: all')
    q = sub.add_parser('dis', help='opcodes from a PRG offset'); q.add_argument('offset', type=hex_number); q.add_argument('count', type=int, nargs='?', default=30)
    q = sub.add_parser('func', help='a whole routine'); q.add_argument('offset', type=hex_number)
    q = sub.add_parser('flat', help='routines on few lines'); q.add_argument('places', type=place, nargs='+', metavar='OFFSET[:FROM[:N]]')
    q = sub.add_parser('find', help='every routine line that holds a text'); q.add_argument('text')
    opt = p.parse_args(); R = Rom(opt.rom); c = opt.command
    if c == 'funcs':
        for f in R.starts: print(f'{f:05X} {R.base(f) + (f & 0x1fff):04X} locals {65536 - R.w(f+3) & 0xffff}')
    elif c == 'dis':
        o = opt.offset
        for _ in range(opt.count):
            n, t, _j = R.step(o); print(R.show(o, t)); o += n
    elif c == 'func':
        o = opt.offset; f = max(x for x in R.starts if x <= o)
        print(f'routine {f:05X} {R.base(f) + (f & 0x1fff):04X}, locals {65536 - R.w(f+3) & 0xffff}')
        L = list(R.func(f).items())
        for i, (a, (n, t)) in enumerate(L): print(R.show(a, t, [x[1][1] for x in L[max(0, i - 3):i]]))
    elif c == 'code':
        import koeiblocks
        for f in R.starts if opt.offsets == ['all'] else [max(x for x in R.starts if x <= hex_number(o)) for o in opt.offsets]: print('\n'.join(koeiblocks.text(R, f)), end='\n\n')
    elif c == 'flat':
        for q, o, start, n in opt.places:
            f = max(x for x in R.starts if x <= o); L = [(R.base(a) + (a & 0x1fff), t) for a, (_, t) in R.func(f).items()]
            print('##', q, 'in %05X' % f, '%d instr' % len(L))
            L = [x for x in L if x[0] >= start][:n]; T = {x for _, t in L for x in t.replace(':', ' ').split() if len(x) in (4, 5)}   # the targets of jumps
            print(' ; '.join(('[%04X] ' % a if '%04X' % a in T or '$%04X' % a in T else '') + t for a, t in L))
    elif c == 'find':
        for f in R.starts:
            for a, (n, t) in R.func(f).items():
                if opt.text in t: print(f'in {f:05X}:', R.show(a, t))
