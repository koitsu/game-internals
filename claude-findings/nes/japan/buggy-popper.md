# Buggy Popper (J)

Buggy Popper (Japan).nes

- MD5: f953d3395125693cce4075a1c6ca85f9
- SHA1: c89d22a88b7eca46996442edf90b2ecb47adee9f
- SHA256: 6c88a4f12808185c4207170afe2ffedef2fba01558b7fae88187358eac369bf6

## Secrets

### Continue

You need two controllers.

1. On the GAME OVER screen hold **Select** on controller 1. On **controller 2** press **A** and **B**, and nothing else.
2. Press **Start** on the title screen.

You begin at the scene that you had reached.

Partly confirmed: with the two marks set by hand, the game started at scene 5 in the emulator. The buttons on the GAME OVER screen come from reading the code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8226, RESET $8000, IRQ $8000.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$17`/`$18` held, `$1D`/`$1E` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$8EEB wants Select in `$17` and collects `$1E` in `$3B`, which must be exactly 3. $84A4 then starts at the course `$56`.

Seen in MesenCE: `$3B` = 3 and `$56` = 4 set by hand gave SCENE 05.
