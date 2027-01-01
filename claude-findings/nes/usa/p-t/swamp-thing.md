# Swamp Thing (U)

Swamp Thing (USA).nes

- MD5: 73658f053af1dc829531ed33812e6dca
- SHA1: 6a1eedc2d84c98b5d6b958ead987365851bf99d9
- SHA256: 2dd114e969770d4dd0581caf1d98037c87f5e6a6fc9eed893dff7dfbf121e962

## Secrets

### An extra life for ALISON

1. Reach the **last part of the third stage** (a stage has four parts).
2. Pause the game and hold **A + Select + Left**. The name ALISON appears at the top of the screen, and you get **one extra life**.

It works once after switching on, and not if you have 9 lives already.

Confirmed: tried in the emulator: 2 lives became 3, and a second try gave nothing. We did not play up to that part; the game was sent there by hand.

### An extra life for BRITTANY

1. In the **fourth stage**, climb on top of the **big machine with the two round dials**, not far from the beginning.
2. Stand there, pause the game and hold **A + Select + Right**. The name BRITTANY appears, and you get **one extra life**.

This also works once after switching on, and not with 9 lives.

Confirmed: tried in the emulator: 2 lives became 3. At the start of the stage only the name came. We did not climb there; Swamp Thing was put there by hand, and he can stand there.

### Two names in the pause

Everywhere else the same buttons only show the names ALISON and BRITTANY. They are probably names of people close to the makers.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C109, RESET $FFF1, IRQ $C15C.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C3BA. Buttons in `$0372`, `$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The two names

- Pause: `$05A3` bit 7. Bank 7 $FD0B: `$0372` = $A2 (A + Select + Left) calls $F330, $A1 (A + Select + Right) calls $F366.
- $F330 draws ALISON. If `$06F8` = 0, `$2A` = 1 and `$05B4` = 3, it raises `$06F8` and jumps to $E515, which adds a life (`$050B`, at most 9).
- $F366 draws BRITTANY. If `$06F9` = 0, `$2A` = 4, `$6C` = 3, `$0483` = 4 and `$7B` = $38, it does the same with `$06F9`. `$6C`/`$5D` is the horizontal position, `$0483`/`$7B` the height.
- `$2A` is the stage. The table $F1B0 gives the order 3, 2, 1, 4, so 1 is the third stage. `$05B4` is the part, 0 to 3.
- No instruction was found that clears `$06F8` or `$06F9` during the game.

Seen in MesenCE (31 December 2026), stage set by hand: `$2A` = 1 and `$05B4` = 3: `$06F8` = 1, `$050B` 2 to 3; again: still 3. `$2A` = 4 at the start: BRITTANY, `$050B` stays 2; with the position set by hand: `$06F9` = 1, `$050B` = 3. Put down at `$6C`/`$5D` = $03/$28 he lands on the machine at `$0483`/`$7B` = $04/$38, just the height that the game wants; at seven other places of the same page he stood at other heights.
