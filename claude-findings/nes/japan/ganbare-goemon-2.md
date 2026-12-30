# Ganbare Goemon 2 (J)

Ganbare Goemon 2 (Japan).nes

- MD5: c7ef4ad3e7bf40a1cedc290348c938bf
- SHA1: bd8f39753b0982ae190a77842dfad59f83d1f02b
- SHA256: 5e241ba9e4472877aadb5a242a92034e0bf682584a506ba264710fcc80020ecc

## Secrets

### A warp that cannot be used

The program has a hidden way through certain doors with **A + B + Up**, but only in the first stage. The doors of this kind are the entrances of the mazes, and there are none in the first stage. So there is no place in the game where the buttons do anything.

Tried, but it did not work: there is no place for it in the finished game (found by reading the code, not by a test).

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $C252, RESET $C201, IRQ $C2B5.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C3AD. Buttons in `$F1`, `$F3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden warp

In one place of the game hold **A + B + Up** (held buttons `$F3,x` = $C8): bank 7 $CEA7 saves the position, writes the number `$0C` into `$07D9` and goes to another room. It works only while `$07B4` = 0 and only once (`$07C4` is set to 1). Without the buttons you get the normal way ($CED9). `$07D9` selects a row in several tables of bank 1, like a place or a shop. Where the spot is was not worked out.

### Other places with more than one button

- bank 7 $CEAC: `lda F3,x; cmp #C8; bne CED9; lda #01; sta 07C4; jsr CEC5; lda 0C; sta 07D9` (A + B + Up)

### Read again in the code (26 December 2026)

$CEA2 is the routine for doors of type 3 (bank 4 $8D8E): the entrance of a maze seen in first person. The number of the maze is `$07D9` (maps bank 1 $A53C, contents $B2E1). The buttons A + B + Up are asked for only while `$07B4` = 0, the first stage. Later **Up alone** is enough.

The door lists (bank 4 $8E16, $8F24) have type 3 only in town 5 (screen 1, x 128, y 208, maze 3) and town 7 (maze 4). Both belong to stage 4 (`$07B4` = 3). Nothing to test.
