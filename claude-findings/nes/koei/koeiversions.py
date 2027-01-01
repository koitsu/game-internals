"""Which version of the engine is in a Koei ROM image: interpreter, system code, music program, later additions, internal name. README-versions.md explains them.

  python koeiversions.py table [ROM ...]        the parts of each of the 27 images (ROM: beginning of the file name)
  python koeiversions.py shared [system|music|library]      how much of this code each game shares with each other game
  python koeiversions.py test [ROM ...]         MesenCE: time of a multiplication, wait at Reset, and what happens when the script stack sinks too low
"""
import sys, os, re
from koei import Rom, koei_roms, options
from koeinames import GAMES
from koeisysmap import Sys, M as OPS, LEN
ORDER = 'ZB NA GK GU S1 R1 TM S2 R2 SU BK SG N2 IS EJ EU DJ UW RB GF BF GH'.split()
# the first bytes of the music program, at the start of its bank; . = any byte
MUSIC = (('1', rb'\x20\x60\x80\xae\xff\x00'), ('2', rb'\xa2\x0c\x20\x74\x80\xca'), ('3a', rb'\xad..\xf0\x05\xa2\x14\x4c\x0c\x80\xa2\x0c'), ('3', rb'\xa5.\xf0\x05\xa2\x14\x4c\x0b\x80\xa2\x0c'))
SYSTEM = {'A': '1', 'B': '2', 'C': '3', 'D': '4', 'F': '5', 'E': '6'}          # the group of koeisysmap.py (F is E' on the pages)
def cpu(R, a): return len(R.d) - 0x10000 + a
def vector(R, a): return R.w(cpu(R, a))
def system(R):
    y = Sys(os.path.basename(R.file)).find(); y.funcs(); return y
def follow(R, entries, lo=0xc000, hi=0x10000, off=None, stop=(0, 0)):
    """6502 code that can be reached from the entries: {address: (instruction, kind, operand)}"""
    S = {}; Q = list(entries); off = cpu(R, 0) if off is None else off
    while Q:
        a = Q.pop()
        while lo <= a < hi and a not in S and not stop[0] <= a < stop[1]:
            p = off + a; op = R.d[p]
            if op not in OPS: S[a] = ('?', '', op); break
            t, k = OPS[op]; n = LEN[k]; v = int.from_bytes(R.d[p + 1:p + n], 'little'); S[a] = (t, k, v)
            if k == 'r': Q.append(a + 2 + (v - 256 if v > 127 else v))
            if t == 'jsr' or t == 'jmp' and k == 'a': Q.append(v)
            if t in ('jmp', 'rts', 'rti', 'brk'): break
            a += n
    return S
def runs(S, n=8):
    """all runs of n instructions, without addresses"""
    L = [f'{t} {k}' + (f' {v:x}' if k == 'i' else '') for a, (t, k, v) in sorted(S.items())]; return {tuple(L[i:i + n]) for i in range(len(L) - n + 1)}
def music(R):
    """(bank, code) of the music program: the bank whose first routines write most sound registers. Nobunaga's first game has it in the last bank: no code"""
    size = 0x2000 if R.chr else 0x4000; best = (0, 0, {})
    for b in range(len(R.d) // size - (2 if R.chr else 1)):
        S = follow(R, [0x8000, 0x8003], 0x8000, 0x8000 + size, b * size - 0x8000)
        w = {v for t, k, v in S.values() if k in ('a', 'ax', 'ay') and (0x4000 <= v < 0x4016 or 0x5000 <= v < 0x5016)}
        if len(w) > best[0] and sum(o[0] == '?' for o in S.values()) < 3: best = (len(w), b, S)
    return best[1] | (0x80 if R.chr else 0), best[2]
def parts(R):
    """the version of each part of a ROM image"""
    y = system(R); d = bytes(R.d); size = 0x2000 if R.chr else 0x4000; b, S = music(R)
    m = next((n for n, x in MUSIC if re.match(x, d[(b & 0x7f) * size:][:16], re.S)), '?') if S else '0'
    word = b'OVERFLOW'; text = next((o for o in range(len(d) - 0x1000, len(d) - 16) if all(d[o + i] - d[o] & 255 == word[i] - word[0] & 255 for i in range(8))), 0) - cpu(R, 0)
    nmi = follow(R, [vector(R, 0xfffa)], stop=(R.interp, y.call)).values(); over = '-' if text < 0xc000 else 'yes' if any(k in ('ax', 'ay') and text - 2 <= v <= text for t, k, v in nmi) else 'unused'
    start = vector(R, 0xfffc); wait = any(v[0] == 'bit' and v[2] == 0x2002 for a, v in follow(R, [start], stop=(R.interp, y.call)).items() if start <= a < start + 0x40)
    return dict(interpreter={0x803: '1', 0x815: '2'}.get(y.call - 0x200 - R.interp, '?'), system=SYSTEM[y.group()], group=y.group(), music=m, bank=b, overflow=over, wait=wait,
                name=''.join(chr(c) for c in d[-0x20:-0x10] if 32 <= c < 127).strip())
def chosen(names): return [f for f in koei_roms() if not names or any(os.path.basename(f).startswith(n) for n in names)]
def table(names):
    L = sorted(((parts(Rom(f)), os.path.basename(f)) for f in chosen(names)), key=lambda x: (x[0]['system'], x[0]['music'], x[0]['wait'], x[1]))
    print(f"{'ROM':50}interpreter system music (bank) overflow wait  internal name")
    for p, f in L: print(f"{f[:48]:50}{p['interpreter']:>6}{p['system']:>10}{p['music']:>6}   ({p['bank']:02X})   {p['overflow']:8}{'yes' if p['wait'] else '-':6}{p['name']}")
def shared(what):
    G = {}
    for k in ORDER:
        R = Rom(GAMES[k])
        if what == 'music': G[k] = runs(music(R)[1])
        elif what == 'system':
            y = system(R); F = list(y.F.values()) if isinstance(y.F, dict) else list(y.F)
            G[k] = runs(follow(R, [vector(R, a) for a in (0xfffa, 0xfffc, 0xfffe)] + [a for a in F if isinstance(a, int) and a >= 0xc000], stop=(R.interp, y.call)))
        else:                                                                 # script routines of the last 16K, whole, without addresses, large numbers and variables
            G[k] = set()
            for f in R.starts:
                L = [t for _, (n, t) in sorted(R.func(f).items())] if f >= len(R.d) - 0x4000 else []
                if len(L) >= 10: G[k].add(re.sub(r'\$[0-9A-F]{4}|call [0-9A-F]{4}|jmp \S+|v-\d+|\b\d{3,}\b|:[0-9A-F]{4}|else [0-9A-F]{4}', '@', '\n'.join(L)))
    lib = what == 'library'; print('number of routines that both games have' if lib else '% of the game on the left that the game above has too'); print('   ' + ''.join(f'{k:>4}' for k in ORDER))
    for a in ORDER: print(f'{a:3}' + ''.join(f'{len(G[a] & G[b]) if lib else 100 * len(G[a] & G[b]) // max(1, len(G[a])):>4}' for b in ORDER))
LUA = r'''
local st, fr, began, done = nil, 0, nil, false
local OAM = emu.memType.nesSpriteRam
emu.addEventCallback(function()
  fr = fr + 1
  if fr == LIMIT - 3 then
    local n = 0
    for i = 0, 7 do if emu.read(0, OAM) < 0xe0 and emu.read(4 * i, OAM) == emu.read(0, OAM) and emu.read(4 * i + 3, OAM) == emu.read(3, OAM) + 8 * i then n = n + 1 end end
    print("W sprites " .. n)
  end
end, emu.eventType.endFrame)
emu.addMemoryCallback(function() if not began then began = fr; print("W first " .. fr) end end, emu.callbackType.exec, INTERP, INTERP)
emu.addMemoryCallback(function() if not done and emu.read(0x7ff0, M) == 1 then st = emu.getState()["cpu.cycleCount"]; done = true end end, emu.callbackType.exec, MUL, MUL)
emu.addMemoryCallback(function() if st then print("W cycles " .. emu.getState()["cpu.cycleCount"] - st); st = nil end end, emu.callbackType.exec, INTERP + 0x44, INTERP + 0x44)
emu.addMemoryCallback(function(a, v) if v == 2 then emu.write(2, 0xf0, M); emu.write(3, 0x01, M) end end, emu.callbackType.write, 0x7ff0, 0x7ff0)
'''
def test(names):
    """one short script for each image: it multiplies, then the script stack is put at $01F0, then it counts for a second or more without using the stack"""
    import koeitest as K
    w = K.w; ok = []; K.emulate.__defaults__ = (15, False); product = w(0x1234 * 0x5678 & 0xffff).hex()
    def one(i, f):
        R = Rom(f); y = system(R); p = parts(R); s = K.S(os.path.basename(f), y.call); mul = R.d[cpu(R, y.call - 0x200 + 0xb5)] | R.d[cpu(R, y.call - 0x100 + 0xb5)] << 8
        if p['group'] == 'E': s.before = 'emu.write(0x5113, 0, M); emu.write(0x90, 0, M)'
        s.mark('start'); s.c += b'\x8a' + w(0x1234) + b'\x8c' + w(0x5678) + b'\xb5'; s.store(0x7300); s.mark('product', ('nesMemory', 0x7300, 2))
        s.c += b'\x8a' + w(4000) + b'\x2b'; top = s.org + 5 + len(s.c); s.c += b'\x0b\xd1\x2b\xd7' + w(top); s.mark('still running')
        r = K.run(s, f'version{i}', f'MUL = {mul}\n' + LUA, 900); W = dict(x.split() for x in r['writes']); stopped = 3 not in r; good = 2 in r and r[2][1][0] == product
        ok.append(good and stopped == (p['overflow'] == 'yes'))
        print(f"{os.path.basename(f)[:47]:48} first script after {W.get('first', '?'):>3} pictures; multiplication {W.get('cycles', '?'):>4} cycles, {'right' if good else 'WRONG'}; stack too low: " + (f"stops, {W.get('sprites', '?')} sprites in a row" if stopped else 'goes on'), flush=True)
    with K.keep_saves(): K.parallel([lambda i=i, f=f: one(i, f) for i, f in enumerate(chosen(names))])
    print(sum(ok), 'of', len(ok), 'as the table says')
def main():
    p = options(__doc__); q = p.add_subparsers(dest='command', metavar='COMMAND', required=True)
    for n, h in (('table', 'the version of each part'), ('test', 'the differences, in the emulator')): x = q.add_parser(n, help=h); x.add_argument('roms', nargs='*', metavar='ROM')
    x = q.add_parser('shared', help='how much code the games share'); x.add_argument('what', nargs='?', choices=['system', 'music', 'library'], default='system'); opt = p.parse_args()
    if opt.command == 'shared': shared(opt.what)
    else: {'table': table, 'test': test}[opt.command](opt.roms)
if __name__ == '__main__': main()
