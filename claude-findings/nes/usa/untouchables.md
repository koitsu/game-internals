# The Untouchables (U)

Untouchables, The (USA) (Rev 2).nes

- MD5: 10cce5c77e541539ef8d57022f9d0a13
- SHA1: 5f62ba02e4fa54446362746e58fbb84d01a4b16a
- SHA256: 903ba655c2bb1e1de7f46934673bcd0e49065d61f10d50c25df4055d967681ad

Untouchables, The (USA).nes

- MD5: cd755a2c7ed410f712aa49d9ae114bf1
- SHA1: affb691a24c29d33f6bc0d24e2902205da0982a1
- SHA256: 805ab40d1f1b9d1341e8c10b4dcec4af27b583e7f644a2f325199fbd4045e796

## Secrets

### Skip a scene with the name XVQ

1. Get into the high score list and enter the name **XVQ**. It can stand on any line. Do not switch off.
2. Start a game and wait for the page with the text before a scene, where you go on with Start.
3. Do not press Start. Hold **A + B + Up** and nothing else.

You go on to the next scene. You can do this again on the next page.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0100, RESET $FE50, IRQ $0103.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C3A3. Buttons in `$8A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip with a name

When the three letters in `$0400` have the tile numbers $22, $20 and $1B and you hold **A + B + Up** (`$C8`), bank 7 $C253 moves the stage number `$AA` on. The Japanese version has the same code. The letters were not read as pictures here.

### Other places with more than one button

- bank 1 $8BD5: `lda 8A; and #44; cmp #44; bne 8BE7; lda C4; beq 8BEE; lda B0; cmp #80` (B + Down)
- bank 7 $C253: `lda 8A; cmp #C8; bne C29F; ldx #03; lda 0400,x; cmp #22; bne C296; lda 0401,x` (A + B + Up)

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0108, RESET $FF50, IRQ $0314.

Scanned in the same way. Buttons in `$8A`. The addresses can be different from the first ROM.

- bank 1 $8BD5: `lda 8A; and #44; cmp #44; bne 8BE7; lda C4; beq 8BEE; lda B0; cmp #80` (B + Down)
- bank 7 $C1E9: `lda 8A; cmp #C8; bne C235; ldx #03; lda 0400,x; cmp #22; bne C22C; lda 0401,x` (A + B + Up)


The addresses above the version sections are those of `Untouchables, The (USA) (Rev 2).nes`.

### Read again: letters and screen

- `$0400` is the high score list: 5 lines of 13 numbers, copied from bank 7 $D475 at power-on (AAA, BBB, CCC, DDD, EEE). In each line the name begins at place 3. Letters are A = $0B, B = $0C and so on, so $22 $20 $1B is **XVQ**. All five lines are looked at.
- The check is in the loop at $C24A of the page that comes before a scene ($C1E4, text chosen by `$AA`). Start alone, newly pressed, leaves this page. Held `$8A` must be exactly $C8. Then `$AA` + 2; after $0C comes 0 again; it does nothing when `$AA` is $0A.

To test: put $22 $20 $1B into `$0403`-`$0405`, go to the page before a scene, hold A + B + Up: `$AA` goes up by 2.

Seen in MesenCE (26 December 2026): `$0403`-`$0405` were set to 22 20 1B (XVQ) by hand. On the page SCENE 1 A + B + Up were held: the title came back (`$AA` = 0), and the next Start led to SCENE 2 THE WAREHOUSE. Without the buttons SCENE 1 began. The same in all three versions (first, Rev 1; in Rev 2 only `$AA` = 0 was checked).
