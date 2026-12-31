# The Untouchables (J)

Untouchables, The (Japan).nes

- MD5: 497336e7faa752a2d54413fb8ce5bd60
- SHA1: c0fa9578be25961539819dfb2859cef07ec9c073
- SHA256: abcdea41ea138dc70cc5740b1ce902e8c34076353d2b0dcc21d7993a5081c3d7

## Secrets

### Skip a scene with the name XVQ

1. Get into the high score list and enter the name **XVQ**. It can stand on any line. Do not switch off.
2. Start a game and wait for the page with the text before a scene, where you go on with Start.
3. Do not press Start. Hold **A + B + Up** and nothing else.

You go on to the next scene. You can do this again on the next page.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0100, RESET $FEA0, IRQ $0103.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C31A. Buttons in `$8A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip with a name

When the three letters in `$0400` have the tile numbers $22, $20 and $1B and you hold **A + B + Up** (`$8A` = $C8), bank 7 $C1DD moves the stage number `$AA` on. The letters were not read as pictures here.

### Other places with more than one button

- bank 1 $8BF7: `lda 8A; and #44; cmp #44; bne 8C09; lda C4; beq 8C10; lda B0; cmp #80` (B + Down)
- bank 7 $C1DD: `lda 8A; cmp #C8; bne C229; ldx #03; lda 0400,x; cmp #22; bne C220; lda 0401,x` (A + B + Up)

### Read again: letters and screen

- `$0400` is the high score list: 5 lines of 13 numbers, copied from bank 7 $D3F4 at power-on (AAA, BBB, CCC, DDD, EEE). In each line the name begins at place 3. Letters are A = $0B, B = $0C and so on, so $22 $20 $1B is **XVQ**. All five lines are looked at.
- The check is in the loop at $C1D4 of the page that comes before a scene ($C170, text chosen by `$AA`). Start alone, newly pressed, leaves this page. Held `$8A` must be exactly $C8. Then `$AA` + 2; after $0C comes 0 again; it does nothing when `$AA` is $0A.

To test: put $22 $20 $1B into `$0403`-`$0405`, go to the page before a scene, hold A + B + Up: `$AA` goes up by 2.

Seen in MesenCE (26 December 2026): `$0403`-`$0405` were set to 22 20 1B (XVQ) by hand. On the page SCENE 1 A + B + Up were held: the title came back (`$AA` = 0), and the next Start led to SCENE 2 THE WAREHOUSE. Without the buttons SCENE 1 began.
