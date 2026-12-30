# Big Challenge! Dogfight Spirit (J) (disk)

Big Challenge! Dogfight Spirit (Japan).fds

- MD5: 3f21a0db02254b54c37a44b2f4602b11
- SHA1: ea5151959eb237f8208b264536331b2b868b3c5a
- SHA256: 51e825895f0db3c791a48607381c7821e5243196b47064f119f3a14246a232da

## Secrets

### Continue after Game Over

1. When GAME OVER is on the screen, do not press Start; that leads to the title.
2. Press **B + Select** together. The mission begins again.

Confirmed in the emulator. (GAME OVER was set there by hand, in mission 1. That later missions also begin again at the same mission comes from the code.)

The rest of the game was only checked by a script. No other secret was found, but one may have been missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F7`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

On the GAME OVER screen (`$13` = 2, file 5 $8C4F) **B + Select** together sets `$27` = 1 and `$13` = 3, and the mission is loaded again; the number of the mission (`$11`) is not changed. Start sets `$10` = 0, the title.
An earlier version of this file said that the buttons end the mission in the air. That was wrong.

### Other places with more than one button

- file 4 $8C5F: `lda F7; cmp #60; beq 8C56; lda #F8; ldx #02; ldy #02; jsr EAD2; lda #70` (B + Select)

Seen in MesenCE (26 December 2026): with `$13` set to 2 by hand during mission 1 the words GAME OVER stood on the screen. B + Select set `$27` = 1 and `$13` = 3, and the flight began again. Without the buttons GAME OVER stayed. While flying the buttons do nothing.
