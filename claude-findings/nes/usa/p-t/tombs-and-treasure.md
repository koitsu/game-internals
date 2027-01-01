# Tombs & Treasure (U)

Tombs & Treasure (USA).nes

- MD5: c97f8c62666bc44a9dea4b1f170bc815
- SHA1: bb4fe88f0e743a0c2d6c1a11a20bc8ca0138079e
- SHA256: debbbbee6287f6b1ccea37bc5e9b28d504ab4d36dcf70371dbd8194e7ce54cee

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test menu of the developers (going to any room, music test) is still in the game, but a player cannot open it.

## Technical details

Mapper 1, 16x16K PRG, CHR RAM. NMI $C003, RESET $C000, IRQ $C006

Status: **from code, not yet run.**

Pad routine: bank 15 $C87A, read until two readings agree. Results in $00/$04 (controllers 1 and 2) and $01/$05.
Bits: A 01, B 02, Select 04, Start 08, Up 10, Down 20, Left 40, Right 80.

### Result: no button code that works on its own

### Leftover: test menu inside the game

Bank 15 $D38A is a set of test tools. Each needs one of two game flags, number $D3 or $D4, to be set.

| Address | Needs | Buttons | What it does |
|---|---|---|---|
| $D51E | either flag | Select (only with $D4) | shows the character's position as numbers |
| $D3A7 | $D4, menu line 7 | Select | plays music and sounds 1 to 64 |
| $D42D | $D4, menu line 10 | Select | goes to any room (0 to 99) and switches any game flag on or off |
| $D5C9 | $D3, menu line 12 | exactly B + Select | picks a number and uses it |

**Nothing in the game sets flag $D3 or $D4, so a player cannot open this menu.** All flags are set by one routine ($D22B), and I checked everything that uses it:

- program code: only other flag numbers
- the text and event data (command $C1 followed by the flag number, $D983): never $D3 or $D4
- the password: only from $E4 up
- a new game clears $D5-$D9, $DD-$E3 and $EE-$FF ($E1F8), and leaves out these two
- the test menu itself can set any flag, but it needs one of the two first

### Leftover: exit in the title sequence that cannot be pressed

Bank 4 $9650 reacts to $00 = $F0, which is all four directions at once. A normal controller cannot do that.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 4 $9F99 | exactly A + B | leaves one of the intro screens for the one at $AD62 |
| bank 4 $AFD9 | Select, B | menus |
| bank 14 $A5F0-$A6EB | A, B | commands |
| bank 3 $9BD8-$9F24 | D-pad, A | walking and fighting |

### The Japanese version

[Taiyou no Shinden](../../japan/p-t/taiyou-no-shinden.md) has a sound test (A + B held at power-on, bank 4 $801E). That test is gone here; the same place begins the title directly.
