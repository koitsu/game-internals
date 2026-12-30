# Dokuganryuu Masamune (J)

Dokuganryuu Masamune (Japan).nes

- MD5: ceab2855e540de8370a9b993dc99ed68
- SHA1: 380702c15f5e80c28031b12206e03295422188d7
- SHA256: bff52af669add50a040d06161611d991a95852a821f5f138ab540e26572c280e

## Secrets

### Back to the first level

In one of the two modes the game remembers a level that rises each time you finish. To set it back, hold **A + B** on **both controllers** on the very last screen with the result. Nothing answers. Press **Reset** afterwards.

Not tried yet: this comes from reading the game's code. What the level is good for is our reading of the code: it seems to make the enemies stronger.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FF20, IRQ $FF20.

Status: **from code.** Nothing was run.

Buttons: `$22`/`$23` held, `$24`/`$25` previous. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Endless loop $F67E: `lda $22; and $23; and #$C0; cmp #$C0` sets the level `$BF` to 0 and saves it. `$BF` rises at bank 3 $BD6C (at most 50) and is used at bank 0 $9447, bank 2 $9A16 and $FE10.
