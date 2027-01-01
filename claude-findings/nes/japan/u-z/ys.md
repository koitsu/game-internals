# Ys (J)

Ys (Japan).nes

- MD5: 07eb0e198fd89da66b4dece54d89ecb2
- SHA1: e0563957b5bd80a2226c5a6aaf30f0c6b957d49c
- SHA256: 1f09fa55367568ad4134af7e6f69e1cd96d8c767be41a4e303382c4effe8e4e4

## Secrets

None found that a player can use.

### Leftover: the makers' test buttons

The game still holds test buttons of the makers, but they are switched off in the cartridge, and no button or password switches them on:

- **B** in the game would fill the whole list of things that you carry.
- **A** would set a value whose use we did not find.
- **Select + B**, **Start** and **B** in other places would jump on in the game.

Not confirmed: from the code only. They cannot be used without changing the game.

The button tests of the whole game were read in the code. Nothing was tried in the emulator. The word DEBUG is only part of the names of the makers.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C001, RESET $FFD8, IRQ $C000.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 15 $D23F. Buttons in `$032C`, `$032D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The word DEBUG

It is in the staff list at bank 2 $9E74.

### The test buttons

- New presses are in `$032B` ($D21B). $FF7B loads $FFD0, which is 0, and five routines stop there if it is 0: $FEBD, $FF1B, $FF37, $FF56 and $FF66. Nothing else reads $FFD0.
- $FEBD: B fills `$052C`-`$053D` with $0F and sets `$035E`, `$035F` and `$03D8` to $FF and nine values from `$04FD` to `$0539` to $0F; A sets `$03D7` to $FF.
- $FF1B: Select and B new in the same frame: `$31` = 2, `$30` = $18. $FF56: Start calls $CEB2. $FF66: B clears `$0464` and `$0361`.

### Other places

- 5:$B179 compares the last three places that were entered (`$05AC`-`$05B3`, written at 5:$9656) with the list at $B1B9. It is a puzzle: the right order leads to area $0C.
- 14:$BDD1 and $BE70 check the mark of the saved game (bytes 01 to 10 at `$76F0`).
