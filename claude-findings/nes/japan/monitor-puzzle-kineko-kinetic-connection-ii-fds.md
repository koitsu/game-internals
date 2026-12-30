# The Monitor Puzzle Kineko - Kinetic Connection II (J) (disk)

Monitor Puzzle Kineko, The - Kinetic Connection II (Japan) (Disk Writer).fds

- MD5: d99c22232c2ab2e5cb2e3d33812b3cf9
- SHA1: 67c3feaaee356f6bba2ce4cb5066b364233902fe
- SHA256: 85189a4e3e52bc198633e315626638659ef6afce08bee07454a7139b44a739ff

## Secrets

### See the completion scene again

When all puzzles of a level are already solved, finish one of them again while you hold exactly **B + Up**. By the code the completion scene is shown again.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 3 $A32B `lda $F7; cmp #$48`, `$8C`. File 3 $9EC4 counts changes of direction with Select held (`$82A9`, `$82AB`); what for is not known.
