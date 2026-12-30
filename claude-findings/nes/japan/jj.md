# JJ (J)

JJ (Japan) (Famicom 3D System).nes

- MD5: e1b95707ad4f4516009977fcb84dd0b2
- SHA1: 8787ea6b987fc091c13b1e8e778af3b1df4db8a9
- SHA256: 6b3d546d369ee4189f1f95fc2273c4d95fdba1a4c9223aaa1b1c9942f50599fb

## Secrets

### Double speed

1. On the title screen press **B** exactly four times.
2. Hold **Up + Left** and press **Start**.
3. The game runs at twice the speed.

Confirmed: tried in the emulator.

### Go on in the last world

After you have lost, hold **A** on the title screen and press **Start**. You begin in the world you reached last.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FFC0, RESET $FF00, IRQ $FEEC.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 5 $8164, bank 6 $896E. Buttons in `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue after Game Over

After a game over (`$28` = 4; not so, see below) hold **Up + Left**: bank 6 $8911 sets `$E4` to 2 and starts again at $8015; without the buttons `$E4` gets another value. It looks like a continue, but what the 2 stands for was not proved.

### Other places with more than one button

- bank 6 $8911: `lda 25; and #0A; cmp #0A; bne 891B; ldx #02; stx E4; jmp 8015; rts` (Up + Left)

### Read again in the code (26 December 2026)

**It is on the title screen, not after Game Over**, and it is not a continue. This is the same program as 3-D WorldRunner (U).

`$28` counts the presses of **B** on the title; it must be 4. At Start bank 6 $8911 looks at the held buttons `$25`: with Up + Left `$E4` = 2, and bank 7 $CA6D gives `$70` = 2, the speed. A + Start keeps the world `$EE`. Select switches the 3-D picture on and off (`$EF`).

To test: title, B four times (`$28` = 4), Up + Left held, Start: `$E4` = 2, in the game `$70` = 2.

Seen in MesenCE (26 December 2026): title, B four times (`$28` = 4), Up + Left held + Start: `$E4` = 2. While running `$70` = 2; in a normal game it was 1.

Seen in MesenCE (26 December 2026): on the title `$EE` was set to 3 by hand. A + Start: WORLD 4 - 1. Start alone: WORLD 1 - 1.
