# Darkman (U)

Darkman (USA).nes

- MD5: ee9f02bf357289206f3705f64f6eb5c1
- SHA1: 04dd75a182571adf7ef5290d883e917441b428f5
- SHA256: b83515428466c4d95a44027e53061f211273ab0e43722b617c43987c9629ecba

## Secrets

### Password DERM: choose the stage

1. In the menu of the title go to **HI SCORE**. Hold **Right** and press **A**.
2. A computer appears: DARKMAN CONTROL SCREEN, ENTER PASSWORD. Write **DERM** and one more letter; any letter will do.
3. A list of letters appears. Enter one of them, for example **A** to **C** for the warehouse, **E** to **G** for the park, **J** to **L** for the funhouse, **N** to **P** for Chinatown, **S** to **V** for the girders, or **W** for the last messages.
4. Back in the menu choose **CONTINUE**.

Partly confirmed: the password screen was opened in the emulator. The password and the list come from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F5DC, RESET $FF60, IRQ $F633.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$17`/`$18` raw, `$03F4`/`$03F5` held, `$15` held and `$16` new of the active player. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$F2BB: Right in `$03F4` or `$03F5` gives screen 7 instead of the scores. Bank 0 $8F44 compares four letters with $8EDC (derm), but the screen waits for five. $8F5E stores the letter as the stage `$04A6`/`$04B3`. D, I, M and R are the photo stages, H and Q the helicopter games.

Seen in MesenCE: the control screen.
