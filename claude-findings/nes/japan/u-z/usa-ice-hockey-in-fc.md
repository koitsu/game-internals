# USA Ice Hockey in FC (J)

USA Ice Hockey in FC (Japan).nes

- MD5: 520a647c561b573fd21d71ef59a1be69
- SHA1: f16ad458335e11625a941f82b980c8a4928e7351
- SHA256: 3a2096ef17e3b7d090fd1b6e59979d68ce0155cd12345b7ef1fcf3a392836dfb

## Secrets

No secret that you can use was found. The game has a music test and a screen that shows the players' movements, but nothing in the finished game opens them.

The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F485, RESET $FB2B, IRQ $F66F.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $DED6. Buttons in `$6B`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The music test cannot be reached

The text is at bank 7 $C086. As in the American version, the music test is a screen in the lists at bank 3 $A969 and bank 6 $8359 and $8568. Screens are chosen with `jsr $DF03`. All callers were read and none of them chooses this screen. The code at $C0CF (player movements) is not used either.

The American version is [Pro Sport Hockey](../../usa/p-t/pro-sport-hockey.md).

The button tests were compared with those of the American version, where all were read. Nothing special was found.
