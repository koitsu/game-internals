#!/usr/bin/env python3
"""Starts a battle in MesenCE and tries the button that shows the map without the units.

  koeibattle.py [BK|SU|DJ|UW ...]   (all four without a name; run it from the project folder)

BK Bandit Kings, SU Suikoden: B twice at the orders. DJ Daikoukai Jidai, UW Uncharted Waters: Select.
The battle is not reached by playing: the records of two small armies or fleets are written into memory,
then the game's own routines build the battle and run it, and the buttons are pressed on the pad.
Compared is the name table (the tiles of the background, no sprites). The pictures go to work/koei/battle*.png.
In BK and SU the colours are ours, because the game sets them before the battle.
"""
import argparse
import os
import koeidatatest as D
import koeitest as K

GAMES = ('BK', 'SU', 'DJ', 'UW')
PERSON, REGION = 0x6005, 0x733A
# the routine that makes the sides, and the two words of free memory that the battle takes its buffers from
LAND = {'BK': (0x3102, (0x7A60, 0x7A42)), 'SU': (0x3172, (0x7A5A, 0x7A3C))}
# the routine that builds the battle and the one for the turn of a ship
SEA = {'DJ': (0x1C9BA, 0x19594), 'UW': (0x1C99D, 0x1958B)}
# what is pressed: frame:button; frame:! looks at the screen
PLACE = '380:D 400:D 420:D 450:A 520:D 540:A 610:D 630:A 720:A '
PLANS = {
    'land': (PLACE + '960:! 980:B 1030:! 1050:B 1100:! 1130:A 1300:!', PLACE + '960:! 980:B 1030:! 1050:A 1300:!'),
    'sea': ('110:A 200:A 290:A 480:! 490:s 540:! 565:s 610:!',
            '110:A 200:A 290:A 480:A 540:! ' + ' '.join(f'{f}:s' for f in range(560, 620, 6)) + ' 600:! 660:!')}
BUTTONS = {'A': 'a', 'B': 'b', 's': 'select', 'S': 'start', 'U': 'up', 'D': 'down', 'L': 'left', 'R': 'right'}


def words(*values):
    return [x for v in values for x in (v & 255, v >> 8 & 255)]


def land(k, s, c, put):
    """Two regions with five people each; three of the first attack the second. The player has the first."""
    person = lambda i: PERSON + 18 * i
    for i in range(10):
        following = person(i + 1) if i in (0, 1, 5, 6) else 0
        put(person(i), words(following) + [30, i // 5 * 5, i // 5, 90, 90, 70, 70, 70, 0, 0, 0, 80] + words(200)
            + [100, 3 if i in (0, 5) else 5])
    for r, head in ((0, 0), (1, 5)):
        put(REGION + 24 * r, words(person(head), 0, 0, 500, 500, 100, 100) + [50, 50, 50, 50, 80, 50, 50, 0]
            + words(person(head)))
    put(0x7231, [0] + [255] * 6)                        # the player is ruler 0
    put(0x71F4, words(1101, 5) + [0, 1, 0, 0, 1])       # year, month
    put(D.RIGHT[k], [30])                               # right edge of the text
    sides, free = LAND[k]
    for a in free:
        put(a, words(0xB7DA))
    s.org, s.room = 0x6600, 0x600
    s.data[:6] = bytes(words(*(person(i) for i in range(3))))
    put(0x7000, s.data[:6])
    s.call(D.banks(s, c, sides), REGION, REGION + 24, 0x7000, 3, 100)
    s.mark('built')
    s.call(D.banks(s, c, 0x12157))


def sea(k, s, c, put):
    """Fleets 0 and 1 with two ships each: durability 60, crew 40."""
    for n in (0, 1, 5, 6):
        put(0x6C90 + 7 * n, [60, 50, 50, 5] + words(40) + [0x42])
        put(0x6AA4 + 24 * n, [n % 5] + [255] * 5 + words(0) * 5 + words(200, 200, 40) + [50, 0])
    for n in range(20):
        put(0x6BBE + 10 * n, [30, 60, 60, 60, 60, 60] + words(100, 100))
        put(0x6542 + 7 * n, [0, 0, 10, 10] + words(n % 40 + 1) + [1])
    put(0x6662, [0, 0, 10, 10] + [0] * 12 + [0, 0, 11, 10] + [0] * 12)
    put(0x729D, [1])
    put(0x74C0, [0] * 4)
    put(0x7231, [0] * 2)
    s.org, s.room = 0x7600, 0x400
    s.mark('start')
    for n, f in enumerate(SEA[k]):
        if n:
            s.mark('built')                             # here lua() gives the ship of the turn its place
        s.sys(3, 1, f >> 13 | 0x80)
        s.sys(3, 2, 0x81)
        s.call(0x8000 + (f & 0x1FFF), 0)


def lua(kind, plan):
    """The script for the pad and the looks. Returns it and the last frame."""
    out = ('local bf, on = 0, false\n'
           'local function hex(t) return (t:gsub(".", function(c) return string.format("%02x", c:byte()) end)) end\n'
           'emu.addMemoryCallback(function(a, v) if v == 1 then on = true end end, emu.callbackType.write, 0x7FF0, 0x7FF0)\n'
           'emu.addEventCallback(function()\n if not on then return end\n bf = bf + 1; PAD = {{}, {}}\n')
    if kind == 'land':
        out += (' local pal = {0x0F,0x30,0x27,0x17,0x0F,0x30,0x2A,0x1A,0x0F,0x30,0x21,0x11,0x0F,0x30,0x16,0x06}\n'
                ' for i = 0, 31 do emu.write(i, pal[i % 16 + 1], emu.memType.nesPaletteRam) end\n')
    else:                                               # as the loop over the ships does ($16238 in DJ)
        out = ('emu.addMemoryCallback(function(a, v) if v == 2 then local p = emu.read(0x74AC, M)'
               ' emu.write(0x74C4, p, M) emu.write(0x74C0, p % 15, M) emu.write(0x74C2, p // 15, M) end end,'
               ' emu.callbackType.write, 0x7FF0, 0x7FF0)\n') + out
    n = last = 0
    for step in plan.split():
        frame, what = step.split(':')
        last = int(frame)
        if what == '!':
            out += (f' if bf == {last} then print("PNG {n} " .. hex(emu.takeScreenshot())) local t = {{}}'
                    ' for i = 0, 959 do t[#t + 1] = string.format("%02x", emu.read(0x2000 + i, emu.memType.nesPpuDebug)) end'
                    ' print("W " .. table.concat(t)) end\n')
            n += 1
        else:
            out += f' if bf >= {last} and bf < {last + 6} then PAD[1] = {{{BUTTONS[what]} = true}} end\n'
    return out + 'end, emu.eventType.endFrame)\n', last


def look(k, kind, n):
    """Runs one plan. Returns the name tables at its looks."""
    _, c, s, _ = D.script(k)

    def put(address, data):
        s.before += ''.join(f' emu.write({address + i}, {x}, M)' for i, x in enumerate(data))

    (land if kind == 'land' else sea)(k, s, c, put)
    s.mark('end')
    extra, last = lua(kind, PLANS[kind][n])
    return [bytes.fromhex(x) for x in K.run(s, f'battle{k}{n}', extra, last + 900)['writes']]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('games', nargs='*', help='BK, SU, DJ, UW (default: all)')
    games = p.parse_args().games or GAMES
    os.makedirs('work/koei', exist_ok=True)
    good = total = 0

    def check(k, text, ok):
        nonlocal good, total
        total += 1
        good += bool(ok)
        print(f'{k}: {text}: {"yes" if ok else "NO"}')

    for k in games:
        if k not in GAMES:
            p.error(f'unknown game {k}')
        differ = lambda a, b: sum(x != y for x, y in zip(a, b))
        if k in LAND:
            orders, bare, ground, back = look(k, 'land', 0)
            check(k, f'the second B changes the map ({differ(bare, ground)} tiles)', differ(bare, ground))
            check(k, 'A brings units and orders back', back == orders)
            orders, _, back = look(k, 'land', 1)
            check(k, 'A after the first B only brings the orders back', back == orders)
        else:
            orders, numbers, back = look(k, 'sea', 0)
            check(k, f'Select at the orders changes the map ({differ(orders, numbers)} tiles)', differ(orders, numbers))
            check(k, 'Select again brings the ships back', back == orders)
            ships, numbers, back = look(k, 'sea', 1)
            check(k, f'the same while Select is held at the choice of a place ({differ(ships, numbers)} tiles)',
                  differ(ships, numbers))
            check(k, 'letting go brings the ships back', back == ships)
    print(f'{good} of {total} checks right')
    return good != total


if __name__ == '__main__':
    raise SystemExit(main())
