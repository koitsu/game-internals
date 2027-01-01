# Namcot Mahjong III - Mahjong Tengoku (J)

Namcot Mahjong III - Mahjong Tengoku (Japan).nes

- MD5: 360bbabbedfc354a4540439c0d1a79b5
- SHA1: 7f042bf0a7c5a8581608ebf5329f599967cbb926
- SHA256: 494a45ec0ca9f1f00cff99c17a6fef3ec4249d624587c97ef51b6a1ed892370c

## Secrets

None found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator. The game does not use controller 2 at all, and it looks at no buttons during Reset, unlike some other games from Namco.

## Technical details

Mapper 88, 8x16K PRG, 16x8K CHR. NMI $E070, RESET $E000, IRQ $E000.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CBDA. `$08` = held, `$0A` = new (controller 1); `$09` and `$0B` (controller 2) are never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The counter at bank 4 $A952 moves a cursor through a menu and goes back at the end of a line. The comparisons of lists look for hands of tiles.

Ordinary commands that look like codes: A held (7:$E55E) and Left, Right, Down (7:$E4F2) are the calls. B held after a riichi (7:$FD37) takes it back, and the 1000 points return.
