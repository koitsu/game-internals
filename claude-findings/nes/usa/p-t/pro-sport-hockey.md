# Pro Sport Hockey (U)

Pro Sport Hockey (USA).nes

- MD5: d10379082a05761c89bbfe865ce4ac0e
- SHA1: 023855829d60da990d5b9eca775d2b5012d52fb6
- SHA256: 49da8c59e4cadda2e8d8d56e10228c46c862a8746a57a7d2d00b0e85effb1759

## Secrets

No secret that you can use was found. The game has a music test and a screen that shows the players' movements, but nothing in the finished game opens them.

The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 118, 8x16K PRG, 16x8K CHR. NMI $F887, RESET $FD14, IRQ $FA84.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $E2E6. Buttons in `$6B`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The music test cannot be reached

The music test is screen $0D in the list at bank 6 $8020 (start $820B and bank 7 $C39C, controls $C430, drawing $C475). Screens are chosen with `jsr $E313` (A = number). All callers were read and none of them uses $0D. The viewer for player movements ($C06F, screen 2) is not chosen either.

The Japanese version, [USA Ice Hockey in FC](../../japan/u-z/usa-ice-hockey-in-fc.md), is the same.

The button tests of the Japanese version were compared with these. No other use was found.
