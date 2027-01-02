# Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (J)

Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (Japan).nes

- MD5: b6114a1e3a64336024caadf097a03ee7
- SHA1: 6b7da5b3a123f1293d20fc42866ad5884cdc2d02
- SHA256: 10e77786243fea6265988930b7ea3f75b8e0640b06ba0c837520555b2ca532a0

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C883, RESET $FFF0, IRQ $C9B2.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $AE7B. Controller 1: `$03` held, `$05` new. Controller 2 is read into `$04` and `$06`, but never used.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

3:$BF9A and 8:$BC3F compare the place of the player and the number of the map with lists of places (hidden things to find with the search command, a normal part of the game). 10:$BE92 is the mark MASAHIRO in the save RAM.

The order of the bits was wrong here before. The tests are: A ($F263, $B1B3) to open the commands and to confirm, B ($F27A) to cancel, and the directions for walking (bank 5 $BBC6), the menus and the names (bank 12 $BD9E). Start and Select are used for nothing. A part that would let controller 2 help ($AE4D) is never called, and its switch `$09` is never set. Reset looks at no buttons.
