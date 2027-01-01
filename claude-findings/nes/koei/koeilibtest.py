"""Tests of the shared script routines and the data formats of Suikoden in MesenCE: calls them from a script of our own and compares with what the code says.

  python koeilibtest.py [calc] [battle] [text] [input] [draw] [save]      default: all; `save` runs alone, because it uses the battery memory
  python koeilibtest.py games [ROM ...]       the calculating and text routines of the other games, at the addresses that koeimatch.py found
Pictures of `draw`: work/koei/draw-N.png. The battery file of the emulator is put back afterwards.
"""
import sys
import koeitest as K, koeidata as G
from koeitest import w, C, PPU
from koei import options
RES = []
BTN = {'A': 'a', 'B': 'b', 'L': 'left', 'R': 'right', 'U': 'up', 'D': 'down', 'H': 'hold'}
SEQ = r'''
local cur, t1 = nil, 0
emu.addMemoryCallback(function(a, v) if SEQS[v] then cur, t1 = SEQS[v], frame end end, emu.callbackType.write, 0x7FF0, 0x7FF0)
emu.addEventCallback(function()
  local p = {}
  if cur then local f = frame - t1 - 20; local i = f // 22 + 1; if f >= 0 and cur[1] == "hold" then p.a = true elseif f >= 0 and f % 22 < 8 and cur[i] then p[cur[i]] = true end end
  emu.setInput(p, 0, 0)
end, emu.eventType.inputPolled)
'''
class T(K.S):
    org, room = 0x6100, 0xe80
    def __init__(s, tag): super().__init__(); s.tag = tag; s.exp = {}; s.seqs = {}; s.data = bytearray(0x300); s.top = 0; s.r = 0x7300; s.q = []
    def put(s, b):
        """data into memory from $7000; the answer is its address"""
        a = 0x7000 + s.top; s.data[s.top:s.top + len(b)] = b; s.top += len(b); assert s.top <= 0x300; return a
    def txt(s, b): return s.put(b + b'\0')
    def ans(s): s.store(s.r); s.r += 2; return s.r - 2
    def check(s, name, *pairs):
        """pairs: (address, expected bytes)"""
        s.mark(name, *[(C, a, len(e)) for a, e in pairs]); s.exp[s.n] = [e.hex() for _, e in pairs]
    def value(s, name, v): a = s.ans(); s.check(name, (a, w(v & 0xffff)))
    def keys(s, k): s.mark('(buttons ' + k + ')'); s.seqs[s.n] = [BTN[x] for x in k]
    def far(s, bank, a, *args): s.call(0xc118, 2, bank, a, *args)
    def read(s, x, y, wd, h): s.sys(24, x, y, wd, h, 0x7400, 0x7500, 0xff)
    def go(s, limit=3000):
        ex = 'local SEQS = {' + ','.join('[%d]={%s}' % (k, ','.join(f'"{x}"' for x in v)) for k, v in s.seqs.items()) + '}\n' + SEQ
        R = K.run(s, s.tag, ex, limit); o = []
        for n, name in s.names.items():
            if n in s.exp:
                g = R[n][1] if n in R else None; ok = g == s.exp[n]; RES.append(ok)
                o.append(f'{"ok  " if ok else "FAIL"} {s.tag}: {name}' + ('' if ok else f'\n       expected {s.exp[n]}\n       got      {g}'))
            elif 'time' in name: o.append(f'     {s.tag}: {name}: {R[n][0] if n in R else "-"} frames')
        print('\n'.join(o), flush=True)

def calc():
    s = T('calc'); L = lambda f, *a: s.call(f, *a)
    L(0xe139, 50000, 3, 7); s.value('mul_div 50000 x 3 / 7', 21428); L(0xe139, 5, 5, 0); s.value('mul_div / 0', -1)
    n = s.put(w(200)); L(0xe15d, n, 100, 250); s.check('add_max 200 + 100, highest 250', (n, w(250)))
    n = s.put(w(5)); L(0xe16f, n, 9); s.check('sub_0 5 - 9', (n, w(0)))
    n = s.put(w(200)); L(0xe184, n, 15); a = s.ans(); s.check('lose_percent 200, 15', (a, w(30)), (n, w(170)))
    for a, b, v in ((30, 10, 75), (0, 0, 50), (0, 5, 1), (5, 0, 99)): L(0xe19d, a, b); s.value(f'share {a} {b}', v)
    L(0xe1c6, 80, 3, 20, 1); s.value('average of 80 (3) and 20 (1)', 65)
    n = s.put(bytes([200, 77])); L(0xe223, n, 30, 220); s.check('add_max_byte 200 + 30, highest 220', (n, bytes([220, 77])))
    n = s.put(bytes([5, 77])); L(0xe23c, n, 9); s.check('sub_0_byte 5 - 9', (n, bytes([0, 77])))
    n = s.put(bytes([200, 77])); L(0xe254, n, 15); a = s.ans(); s.check('lose_percent_byte 200, 15', (n, bytes([170, 77])))
    n = s.put(bytes(range(10))); L(0xe2c7, n, n + 2, 6); s.check('copy up, overlapping', (n, bytes([0, 1, 0, 1, 2, 3, 4, 5, 8, 9])))
    n = s.put(bytes(range(10))); L(0xe2c7, n + 2, n, 6); s.check('copy down, overlapping', (n, bytes([2, 3, 4, 5, 6, 7, 6, 7, 8, 9])))
    a, b = s.put(b'ABCD'), s.put(b'ABCE'); L(0xe308, a, b, 3); s.value('same, 3 bytes', 1); L(0xe308, a, b, 4); s.value('same, 4 bytes', 0)
    L(0xe391, a, b); s.check('swap_bytes 41 41', (a, b'A'), (b, b'A')); L(0xe391, a + 3, b + 3); s.check('swap_bytes 44 45', (a, b'ABCE'), (b, b'ABCD'))
    for t, v in ((b'  -123x', -123), (b'+45', 45), (b'32759', 32759), (b'32760', 32760), (b'40000', 32760)): L(0xe32b, s.txt(t)); s.value('text_to_number ' + t.decode(), v)
    d = s.put(bytes(5)); L(0xcc4d, d, 47, 4); s.check('number_to_digits 47, 4 digits', (d, b'0047\0'))
    L(0xe210, 0); s.value('random 0', 0); L(0xdbb2, 0); s.value('chance 0', 0); L(0xdbb2, 100); s.value('chance 100', 1)
    for m, v in ((1, 3), (3, 0), (5, 0), (6, 1), (11, 2), (12, 3)): s.poke(0x71f6, [m]); L(0xd12a); s.value(f'season, month byte {m}', v)
    P = lambda i: 0x6005 + 18 * i; Q = lambda i: 0x733a + 24 * i
    L(0xd1a7, P(3)); s.check('person_name 3 (Song Jiang)', (0x79ce, '宋江'.encode('shift_jis') + b'\0')); L(0xd1cc, P(3)); s.check('person_kana 3', (0x79d6, 'ｿｳｺｳ'.encode('shift_jis') + b'\0'))
    L(0xd14d, P(1), 2); s.value('person_ability 1, 2', G.person(1)[5][2]); L(0xd247, P(1)); s.value('highest_ability 1', max(G.person(1)[5])); L(0xd4b2, P(4)); s.value('which_is_highest 4', G.person(4)[5].index(max(G.person(4)[5]))); L(0xd33e, P(1)); s.value('sum_abilities 1', sum(G.person(1)[5]))
    L(0xd0e2, Q(0), Q(11)); s.value('are_neighbours 0 11', 1); L(0xd0e2, Q(0), Q(5)); s.value('are_neighbours 0 5', 0)
    L(0xd6df)
    for i in (1, 2, 3): s.poke(P(i) + 3, [i, 9, 0]); s.poke(P(i) + 16, [10 * i, 0]); L(0xdab0, Q(4), P(i))
    L(0xd02e, Q(4)); s.value('add_1 three times, count_people', 3); L(0xd04f, Q(4)); s.value('count_soldiers 10 + 20 + 30', 60)
    L(0xd963, Q(4), Q(5), P(2)); s.value('move_1_2 to region 5', 0); L(0xd02e, Q(4)); a = s.ans(); L(0xd0ca, Q(5)); b = s.ans(); s.check('  first list of 4, second list of 5, region byte, status byte', (a, w(2)), (b, w(1)), (P(2) + 4, b'\5'), (P(2) + 17, b'\x80'))
    L(0xd7c9, Q(4), P(2)); s.value('take_from_1, a person who is not there', -1)
    s.go()
def battle():
    """orders, commands and battles: the routines in the banks $F0, $E2 and $E9 whose result can be worked out"""
    s = T('battle'); P = lambda i: 0x6005 + 18 * i; Q = lambda i: 0x733a + 24 * i; F0 = lambda a, *x: s.far(0xf0, a, *x); E2 = lambda a, *x: s.far(0xe2, a, *x); E9 = lambda a, *x: s.call(0xc118, 1, 0xe9, a, *x)
    s.poke(P(1) + 4, [2, 50]); s.poke(P(1) + 7, [75, 80, 40]); s.poke(P(1) + 13, [50]); s.poke(P(1) + 16, [40, 0x40]); s.poke(P(2) + 7, [20, 30, 60]); s.poke(P(2) + 16, [45, 0]); s.poke(Q(2) + 22, w(P(2)))
    for b, v in ((50, 70), (10, 42)): s.poke(Q(2) + 14, [b]); E2(0xa20a, Q(2), 70); s.value(f'region_price of 70 at level {b}', v)
    E2(0xa13e, P(1), Q(2), 200); s.value('gather 200', 156); E2(0xa165, P(1), 200); s.value('procure 200', 75)
    for n, v in ((33, 1), (34, 0)): F0(0xac31, P(1), n); s.value(f'strong_enough {n}', v)
    E2(0xa21d, s.put(w(P(1)) + w(P(2))), 2); s.value('food_for_30_days, 40 + 45 soldiers', 90)
    a = s.put(w(1234) + w(5678)); F0(0xab46, a, a + 2); s.check('swap_words', (a, w(5678) + w(1234)))
    for last, x, e in ((0, 0x303, (0x303, 0x101, 0x202)), (1, 0x101, (0x202, 0x303, 0x101))): s.poke(0x793e, [1, 1, 2, 2, 3, 3, 0, 0]); F0(0xab56, 3, x, last); s.check(f'move_in_list, last {last}', (0x793e, b''.join(map(w, e))))
    for x, v in ((50, 40), (15, 10), (10, 10)): s.poke(P(3) + 5, [x]); E2(0xbcc0, P(3)); s.check(f'tire {x}', (P(3) + 5, bytes([v])))
    s.poke(0x7a8c + 5 * 14 + 3, [9]); s.poke(0x7bdc + 5 * 14 + 3, [0xc0]); E9(0x8948, 3, 5); s.value('ground 3, 5', 9); E9(0x9707, 3, 5); s.value('marked', 128); E9(0x971b, 3, 5); s.value('burns', 64)
    s.poke(0x77ed, [*w(P(2)), 0, 0, 0, 1, 1, *w(P(1)), 0x18, 0, 0x23, 3, 5, 0, 0]); E9(0x8847, 0x77f4); s.value('side_of, in the first list', 0); E9(0x8847, 0x7809); s.value('side_of, elsewhere', 1)
    E9(0x95ac, 0x77f4); s.value('has_boat', 64); E9(0x95a1, 0x77f4); s.value('sails_well', 8); E9(0x9596, 0x77f4); s.value('bewildered', 3); E9(0x89e6, P(1), 1); s.value('ability 1', 80); E9(0x8887, 3, 5); s.value('unit_at 3, 5', 0x77f4); E9(0x8887, 9, 9); s.value('unit_at 9, 9', 0)
    E2(0xb2cf, 0x77f4); s.check('mark_caught', (0x77f6, b'\x48')); s.go()
def text():
    s = T('text'); out = lambda k, t, *a: s.call(k, s.txt(t), *a); kata, hira = 0xb6 - 64, 0xb6
    def row(name, x, y, e, attr=None): s.read(x, y, len(e), 1); s.check(name, (0x7400, bytes(e)), *([(0x7500, bytes(attr))] if attr else []))
    c = lambda t: [ord(q) - 32 for q in t]
    s.sys(6, 0, 0, 0); s.poke(0x7999, [0])
    out(0xc223, b'\x1bR#\x1bE,\x1b="$AB\x1bC2C\x1bK\xb6\x1bH\xb6\xb6\xde\n12')
    row('print: place, colour, kana, GA', 4, 2, c('ABC') + [kata, hira, 0xb6 - 157], [0, 0, 128, 128, 128, 129]); row('  after a new line, at the left edge 3', 3, 3, c('12') + [0])
    out(0xc223, b'\x1bC0\x1b=%#ABCDEFGHIJKLMN'); row('print: wraps after column 12', 3, 5, c('ABCDEFGHIJ') + [0]); row('  next row', 3, 6, c('KLMN') + [0])
    out(0xc223, b'\x1b=%&\x1bT'); row('ESC T clears to the end of the row', 3, 5, c('ABC') + [0] * 8)
    out(0xc223, b'\x1b=\'#A\x08\x01\x07B'); row('print skips the bytes 08 01 07', 3, 7, c('AB'))
    s.poke(0x79b0, list(w(457)))   # the number of kanji, which start_memory sets
    q, r = G.KANJI[int.from_bytes('宋'.encode('shift_jis'), 'big')], G.KANJI[int.from_bytes('江'.encode('shift_jis'), 'big')]
    out(0xc7b5, b'\x1b=(#\x1bC1' + '宋'.encode('shift_jis') + b'A' + '江'.encode('shift_jis') + b'\xb6\xde')
    at = lambda *v: [64 + x for x in v]
    row('print_kanji, upper row', 3, 8, [q[0], q[2], 0, r[0], r[2], 0xde], at(q[1], q[3]) + [0] + at(r[1], r[3], 0)); row('  lower row', 3, 9, [q[4], q[6]] + c('A') + [r[4], r[6], 0xb6], at(q[5], q[7], 0, r[5], r[7], 0))
    s.poke(0x7999, [0]); s.poke(0x7996, [31]); s.call(0xc43a, 0, 11)
    out(0xc687, b'%5d|%-5d|%.2s|%-4s|%c|%%|%ld|%d', 42, 42, s.txt(b'XYZ'), s.txt(b'AB'), ord('Q'), 100000 & 0xffff, 1, 7); row('printf; %ld takes two words, but the next number starts one word too early (1, not 7)', 0, 11, c('   42|42   |XY|AB  |Q|%|100000|1'))
    s.call(0xc43a, 1, 12); out(0xc687, b'<%d>', -7 & 0xffff); row('printf of -7 writes the character 48 - 7 = )', 1, 12, c('<)>'))
    s.call(0xc43a, 1, 13); s.poke(0x7994, [2]); s.call(0xcf16); out(0xcf36, b'%d\n\n%s', 12, s.txt(b'OK')); row('messagef after message_clear_6: row 22', 2, 22, c('12')); row('  two rows down', 2, 24, c('OK'))
    s.call(0xc743); a = s.ans(); s.call(0xc74c); b = s.ans(); s.check('  the other text place is kept', (a, w(1)), (b, w(13)))
    s.call(0xc6fb, -1 & 0xffff, 40); s.call(0xc743); a = s.ans(); s.call(0xc74c); b = s.ans(); s.check('locate_safe(-1, 40)', (a, w(1)), (b, w(29)))
    s.go()
def inp():
    s = T('input'); s.sys(6, 0, 0, 0); s.poke(0x7994, [2, 0, 31, 0]); s.poke(0x71fc, [2])
    def num(lo, hi, k, v, name): s.call(0xcfa8, 2, 22); s.keys(k); s.call(0xcc89, lo, hi); s.value(f'input_number {lo}-{hi}, {k}: {name}', v)
    num(10, 250, 'LA', 250, 'Left on the first digit = the highest'); num(10, 250, 'RRRA', 10, 'Right on the last digit = the lowest'); num(10, 250, 'URUUA', 120, 'digits'); num(10, 250, 'DRA', -1 if 0 else 900, 'x') if 0 else None
    num(10, 250, 'DAUA', 100, '900 is too high: starts again at 000'); num(10, 250, 'UB', -1, 'B'); num(5, 3, '', 0, 'nothing to choose from')
    s.keys('AUL'); s.call(0xce72); s.value('ask_yes_no: A and Up do nothing, Left', 1); s.keys('BDR'); s.call(0xce72); s.value('ask_yes_no: B and Down do nothing, Right', 0)
    s.poke(0x79ae, [0, 0]); M = lambda k, v, n, name: (s.poke(0x79ae, [0, 0]), s.keys(k), s.far(0xf0, 0xa48f, n, 2, 5, 4, 2, 3), s.value(f'menu of {n} in 3 rows, {k}: {name}', v))
    M('DDA', 3, 7, 'down twice'); M('RDA', 5, 7, 'right, down'); M('UA', 3, 7, 'up from the top goes to the bottom'); M('B', -1, 7, 'B')
    s.wait(1); s.mark('-'); s.call(0xd567, 2); s.mark('time of wait_9(2), expected 18'); s.call(0xd575, 1); s.mark('time of wait_reading(1) with text speed 2, expected 36'); s.keys('H'); s.call(0xd575, 5); s.mark('time of wait_reading(5) = 180, with A held from picture 20, expected 36')
    s.go()
def draw():
    s = T('draw'); s.sys(6, 0, 0, 0); col = list(range(1, 13)) + [15, 48, 16, 0] * 5; l = s.put(bytes(col))
    s.call(0xd51d, l); s.check('set_colours', (0xaf, bytes(col)), (0x79e0, bytes(col))); s.call(0xd60d); s.check('fade_out: all colours 0F, $7A00 = 0', (0xaf, b'\x0f' * 32), (0x7a00, b'\0')); s.call(0xd597); s.check('fade_in', (0xaf, bytes(col)), (0x7a00, b'\1'))
    def pic(name, x, n, k): s.read(x, 4, 5, 6); t, a, q = G.face(n); s.check(name, (0x7400, t), (0x7500, a), (0x79e0, q)); s.sys(14); s.sys(14); s.mark('shot', ('SHOT', 0, 0))
    s.far(0xf0, 0xb429, 4, 4, 0x6005 + 18 * 3); pic('portrait of person 3 (Song Jiang)', 4, G.person(3)[2], 1)
    for i, n in enumerate((0x155, 0x555, 0x955, 0xd55, 0x1155)): s.far(0xf0, 0xb3ae, 10, 4, n); pic(f'portrait_parts {n:04X}', 10, n, 2)
    s.poke(0x7a5a, list(w(0xb7da))); W = (G.D[G.bank(0xf0, 0xbd57)], G.D[G.bank(0xf0, 0xbd58)]); a = G.face(G.person(3)[2])
    s.far(0xf0, 0xa7ae, 0, 4, 4, 1, 1); s.sys(7, 4, 4, W[0], W[1], 0x33, 0); s.read(4, 4, 5, 1); s.check(f'window_open of {W[0]} x {W[1]}, then filled', (0x7400, b'\x33' * 5)); s.far(0xf0, 0xa84b); s.read(4, 4, 5, 6); s.check('window_close puts the picture back', (0x7400, a[0]), (0x7500, a[1]), (0x7a5a, w(0xb7da)))
    s.go()
def save():
    s = T('save'); s.poke(0x71f4, [0x4d, 4, 7]); s.poke(0x77d2, [0x99]); B = b'\xa5\x5a\x12\x34'; s.poke(0x7200, B)
    s.call(0xc118, 2, 0xe6, 0xb131);
    s.sys(3, 2, 1); s.mark('saved: year, month, sum and mark in RAM bank 1', (C, 0xb1f4, 3), (C, 0xb7d2, 7), (C, 0xa004, 16)); s.exp[s.n] = None; s.sys(3, 2, 0xe1)
    s.poke(0x7200, [0, 0, 0, 0]); s.call(0xc118, 1, 0xe0, 0x8bfa); s.value('load: answer 0', 0); s.check('  the changed bytes are back, and the month', (0x7200, B), (0x71f4, bytes([0x4d, 4, 7])))
    s.sys(3, 2, 1); s.poke(0xb201, [0x5b]); s.sys(3, 2, 0xe1); s.call(0xc118, 1, 0xe0, 0x8bfa); s.value('one byte of the saved game changed: answer 2', 2)
    s.sys(3, 2, 1); s.poke(0xb7d5, [0]); s.sys(3, 2, 0xe1); s.call(0xc118, 1, 0xe0, 0x8bfa); s.value('mark KOEI broken: answer 1', 1)
    old = K.run; raw = {}
    def run(*a): raw.update(old(*a)); return raw
    K.run = run; n = [k for k, v in s.exp.items() if v is None][0]; del s.exp[n]; s.go(); K.run = old
    print('     in RAM bank 1 after saving (year month | last byte, sum, KOEI):', ' | '.join(raw.get(n, (0, ['nothing']))[1][:2]))
PRESS = '''
local t2; emu.addMemoryCallback(function(a, v) if v == %d then t2 = frame + 40 end end, emu.callbackType.write, 0x7FF0, 0x7FF0)
emu.addEventCallback(function() if frame == t2 then PAD = {{a = true}, {}} end end, emu.eventType.endFrame)
'''
EMPTY = 'for a = 0x6000, 0x7fff do emu.write(a, 0, M) end'      # not what an earlier run left in the battery file
def all_games(only=()):
    """the names that koeimatch.py gave to the routines of the other games, in the last two banks: calculating and texts in memory (one; new: names that only some games have), and the screen and the buttons (two)"""
    import koeinames; from koeisysmap import Sys
    J = koeinames.other_games()
    def one(file, new=False):
        g = Sys(file).find(); s = K.S(file, g.call); minus = not file.startswith(('Daikoukai', 'Uncharted', 'Empereur', 'Nobunaga no Yabou - Bushou', 'Aoki Ookami to Shiroki Mejika - Genchou')); s.before = ('emu.write(0x5113, 0, M); emu.write(0x90, 0, M); ' if g.funcs().group() == 'E' else '') + EMPTY; top = len(s.R.d) - 0x4000; A = {n: 0xc000 + x[0] - top for n, x in J[file].items() if x[0] >= top}; used = set(); r = [0x7300]; d = [0]
        def put(b): a = 0x7000 + d[0]; s.data[d[0]:d[0] + len(b)] = b; d[0] += len(b); assert d[0] <= 256; return a
        def val(n, want, *a):
            if n in A: s.call(A[n], *[x & 0xffff for x in a]); s.store(r[0]); s.expect(f'{n}{a}', w(want & 0xffff).hex(), (C, r[0], 2)); r[0] += 2; used.add(n)
        def mem(n, want, at, *a):
            if n in A: s.call(A[n], *[x & 0xffff for x in a]); s.expect(f'{n}{a[1:]}', want.hex(), (C, at, len(want))); used.add(n)
        if new:                                                            # names that only some games have
            val('is_digit', 1, ord('7')); val('is_digit', 0, ord('x')); val('bits', 5, 0x5a, 0x70); val('distance', 5, 4, 9); val('distance', 5, 9, 4); val('direction_distance', 2, 1, 7); val('direction_distance', 3, 2, 5); val('is_small_letter', 1, ord('q')); val('is_small_letter', 0, ord('Q'))
            val('mix', 35, 80, 20, 300, 100, 100); val('high_digit', 10, 0xa7); val('is_person', 1, 200); val('is_person', 0, 201); val('is_place', 1, 201); val('is_place', 0, 200); val('place_number', 2, 205); val('chance', 1, 100); val('random_2', 0, 1)
            for what, n in (('region', 3), ('person', 5), ('family', 2), ('province', 3), ('ruler', 2), ('fief', 3), ('daimyo', 2), ('country', 3)):
                if {what + '_record', what + '_number'} <= set(A): s.call(A[what + '_record'], n); s.c += b'\xb3\xe9' + w(A[what + '_number']) + b'\2'; s.store(r[0]); s.expect(f'{what}_number({what}_record({n}))', w(n).hex(), (C, r[0], 2)); r[0] += 2; used.update((what + '_record', what + '_number'))
            t = put(b'Koei\0'); p = put(bytes(6)); mem('fill_rising', b'\x07\x08\x09\0', p, p, 3, 7); val('same_text', 1, t, t); val('same_text', 0, t, put(b'Koe\0')); val('begins_with', 1, t, put(b'Koe\0')); val('begins_with', 0, t, put(b'Ko!\0')); val('read_decimal', 145, put(b' 145\0')); val('count_bytes', 3, put(b'\1\2\3\xff'))
            p = put(b'\1\2\3\xff'); mem('list_without', b'\1\3\xff', p, p, 2); p = put(b'AXB'); val('find_byte', p + 1, p, ord('X'), 3); val('find_byte', 0, p, ord('Y'), 3); p = put(b'ABCD'); mem('swap_memory', b'CDAB', p, p, p + 2, 2)
            a = put(bytes(8)); b = a + 4; h = put(w(a)); s.data[a - 0x7000:a - 0x7000 + 2] = w(b); val('list_length', 2, a);
            if used: report(file, s, used, 'new names')
            return
        val('mul_div', 2142, 5000, 3, 7); val('mul_div', 21428, 30000, 5, 7); val('percent', 750, 3000, 25); val('share', 75, 30, 10); val('average', 65, 80, 3, 20, 1)
        val('smaller', 5, 5, 300); val('smaller', 5, 300, 5); val('larger', 300, 5, 300); val('larger', 300, 300, 5); val('absolute', 7, -7); val('absolute', 7, 7); val('sign', -1, -7); val('sign', 1, 7); val('sign', 0, 0)
        val('digits_of', 3, 250); val('square_root', 12, 150); val('random', 0, 1); val('chance', 0, 0); val('chance', 1, 100); val('capital', ord('Q'), ord('q')); val('capital', ord('7'), ord('7')); val('small_letter', ord('q'), ord('Q'))
        p = put(w(200)); mem('add_max', w(250), p, p, 100, 250)
        p = put(w(900)); mem('add_to_999', w(999), p, p, 100); p = put(b'\x50\x4d'); mem('add_to_100_byte', b'\x64\x4d', p, p, 30)
        p = put(w(200)); mem('sub_0', w(150), p, p, 50); mem('sub_0', w(0), p, p, 900)
        p = put(w(200)); mem('lose_percent', w(170), p, p, 15)
        p = put(b'\xc8\x4d'); mem('add_max_byte', b'\xdc\x4d', p, p, 30, 220)
        p = put(b'\x05\x4d'); mem('sub_0_byte', b'\0\x4d', p, p, 9)
        p = put(b'\xc8\x4d'); mem('lose_percent_byte', b'\xaa\x4d', p, p, 15)
        p = put(w(29990)); mem('add_to_30000', w(30000), p, p, 50); mem('add_to_30000', w(0), p, p, -30001)
        p = put(w(3000)); mem('mul_div_word', w(750), p, p, 25, 100)
        p = put(b'ABCD'); mem('swap_bytes', b'BACD', p, p, p + 1); mem('swap_words', b'CDBA', p, p, p + 2)
        t = put(b'Koei\0'); p = put(bytes(12)); mem('text_copy', b'Koei\0', p, p, t); mem('text_add', b'KoeiKoei\0', p, p, t); val('text_length', 4, t); val('text_compare', 0, t, t); val('text_width', 4, t); val('text_to_number', 145, put(b' 145x\0')); val('text_to_number', -12 if minus else 0, put(b'-12\0'))
        p = put(bytes(6)); mem('fill', b'\x41\x41\x41\0', p, p, 3, 0x41); p = put(bytes(6)); mem('copy', b'Koe\0', p, t, p, 3); val('same', 1, t, t, 4); p = put(bytes(6)); mem('number_to_digits', b'0047\0', p, p, 47, 4)
        report(file, s, used, 'numbers')
    def report(file, s, used, what, extra=''):
        R = K.run(s, f'{what}{list(J).index(file):02}', extra, 600); T = list(K.compare(s, R)); RES.extend(t[1] for t in T); DONE[file] |= used
        print(f'{file[:58]}, {what}: {sum(t[1] for t in T)} of {len(T)} ok, {len(used)} routines' + ''.join(f'\n       {n}: got {x}, expected {y}' for n, ok, x, y in T if not ok) + ('\n       ' + R['end'] if 'end' in R else ''), flush=True); return R
    def two(file):
        g = Sys(file).find().funcs(); s = K.S(file, g.call); f = g.group(); top = len(s.R.d) - 0x4000; A = {n: 0xc000 + x[0] - top for n, x in J[file].items() if x[0] >= top}; used = set(); y = 4
        s.before = EMPTY
        if f == 'E': s.before = 'emu.write(0x5113, 0, M); emu.write(0x90, 0, M); ' + EMPTY      # these games begin without cartridge RAM
        wait = lambda n=3: s.sys(17 if f == 'F' else 18, n) if f in 'EF' else [s.sys(14 if f == 'D' else 19) for _ in range(n)]
        s.sys(6 if f == 'D' else 7, 0, 0xfe, 0) if f in 'DEF' else s.sys(5, 0, 0xfe)
        s.data[0:2] = b'7\0'; s.data[4:7] = b'%d\0'; loc = next((n for n in ('locate', 'locate_safe') if n in A), None)
        if 'text_area' in A: s.call(A['text_area'], 1, 1, 30, 28); used.add('text_area')      # Top Management: without one, print goes on behind the text
        for n, a in (('print', [0x7000]), ('print_mode', [0x7000, 0]), ('printf', [0x7004, 7]), ('print_kanji', [0x7000]), ('print_mode', [0x7000, 1]), ('printf_kanji', [0x7004, 7])):
            if n not in A: continue
            if loc: s.call(A[loc], 4, y); used.add(loc)
            else: s.poke(0x681c, [4, y])                                     # Royal Blood and Gemfire: the place of the text
            big = 'kanji' in n or a[1:] == [1]; s.call(A[n], *a); wait(); used.add(n)
            s.expect(f'{n}{a}: the digit 7 at 4,{y}', 'fe00fefe17fe|feeefefeeffe|fe2efefe2ffe' if big else 'fe17fefefefe|fe0ffefefefe|fe11fefefefe|fe09fefefefe', (PPU, 0x2000 + 32 * y + 3, 3), (PPU, 0x2020 + 32 * y + 3, 3)); y += 3
        def val(n, want, *a):
            if n in A: s.call(A[n], *a); s.store(0x7300); s.expect(f'{n}{a}', want, (C, 0x7300, 2)); used.add(n)
        turn = lambda: s.poke(0x7fc7, [2, 0]) if file.startswith(('Sangokushi (', 'Romance of the Three Kingdoms (')) else s.poke(0x7fd3, [2, 0]) if f == 'A' else None      # whose turn it is: controller 1
        turn(); val('any_button', '0000'); val('wait_button', '0000', 3); val('buttons', '0000', 0)
        s.mark('A and Up of controller 1 down', ('PAD', 17, 0)); wait(4); val('any_button', '0100'); val('wait_button', '0100|1100', 3); val('buttons', '1100', 0); s.mark('up again', ('PAD', 0, 0)); wait(4); extra = PRESS % s.n
        if 'wait_new_press' in A: s.call(A['wait_new_press']); used.add('wait_new_press'); s.expect('wait_new_press: A goes down 40 pictures later', '', (C, 0, 0))
        elif 'wait_press' in A: val('wait_press', '0100')
        R = report(file, s, used, 'screen and buttons', extra); late = R[s.n][0] if s.n in R else 0
        if {'wait_new_press', 'wait_press'} & set(A) and not 40 <= late <= 75: RES.append(False); print('       the wait for A took', late, 'pictures, expected 40 or a little more')
    DONE = {f: set() for f in J}; L = [f for f in J if not only or any(f.startswith(x) for x in only)]
    K.parallel([lambda f=f, t=t: t(f) for t in (one, two, lambda f: one(f, True)) for f in L]); print('routines called:', sum(len(DONE[f]) for f in L), 'of', sum(len(J[f]) for f in L))
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); p = options(__doc__); G_ = {'calc': calc, 'battle': battle, 'text': text, 'input': inp, 'draw': draw, 'save': save}; p.add_argument('tests', metavar='TEST', nargs='*', help=', '.join(G_) + '; or: games [ROM ...]'); want = p.parse_args().tests or list(G_)
    if want[0] != 'games' and (bad := [x for x in want if x not in G_]): p.error('unknown test: ' + ' '.join(bad))
    with K.keep_saves():
        if want[0] == 'games': all_games(want[1:])
        else: K.parallel([G_[x] for x in want if x != 'save'], 2)
        if 'save' in want: save()
    print(f'{sum(RES)} of {len(RES)} as expected')
