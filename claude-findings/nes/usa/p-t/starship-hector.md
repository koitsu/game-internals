# Starship Hector (U)

Starship Hector (USA).nes

- MD5: 1af05c43257e8fe0d9c53ff347fc95c8
- SHA1: d4b0c0619d1a11afcb021317924d0f75c56da0fd
- SHA256: fa0d6513035c26143d972a903c7b77e981179db440c7be57e72c58307bc672f0

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A stage select of the developers is still in the game, but no button leads to it. We saw it only by changing the program in the emulator.

## Technical details

Mapper 2, PRG 8 x 16K (bank 7 fixed), CHR RAM.

Status: **read in the code; no secret found.** The unused stage select was run in the emulator.

Pad routine bank 7 $D72A-$D776. Held: `$38`/`$39`, ORed in `$3C`. Newly pressed: `$3A`/`$3B`, ORed in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no joypad or Reset secret found

No sequence table, no press counter, and no held-button combination is checked anywhere.
Pad 2 works alongside pad 1 for flying and shooting, but not in the menus.

### Unused: stage select

Bank 7 $F328 is a complete stage select screen:

- Up/Down ($F377) changes the stage `$61` from 0 to 5, shown as 1 to 6.
- Start jumps to $DC5A, which starts the game without clearing `$61`, so it would begin on the chosen stage.

Nothing leads to it. The code before it ends in a jump, and no `JMP`, `JSR` or address-table entry for $F328 exists in the fixed bank.
The byte pair `28 F3` turns up in banks 4 and 6, but only as data. **No input reaches it.**

Seen in MesenCE (1 January 2027): with the jump at $F325 changed to $F328 in the memory of the emulator, the screen came (SHOOTING GAME HECTOR TEST, HISTORY 1), Up twice made HISTORY 3, and Start began that stage. The Japanese version, [Hector '87](../../japan/f-j/hector-87.md), has the same screen at $F4EA.

### Reset

$D6A5 clears zero page below `$B2`. $FBA6 then checks a 6-byte signature at `$B2` and keeps the high scores after it if it matches.
There is no Reset counter.

### Button consumers

| Address | Use |
|---|---|
| $F366 | Start skips the intro |
| $F566, $F65C | title: Start, Select |
| $F58E | leave the high score screen |
| $F60A, $F623 | mode menu: Up, Down, Select, Start (`$62` = 0-3) |
| $DF3F, $DF5B | pause; in the demo, Start returns to the title |
| $DEB9, $DF05, $DF19 | Select leaves the end screen of a timed game |
| bank 6 $9588, $95DB | movement |
| bank 6 $98F1, $98FF | shooting |
| $F33D, $F377 | stage select (unused) |
