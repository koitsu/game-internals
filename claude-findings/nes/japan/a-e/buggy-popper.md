# Buggy Popper (J)

Buggy Popper (Japan).nes

- MD5: f953d3395125693cce4075a1c6ca85f9
- SHA1: c89d22a88b7eca46996442edf90b2ecb47adee9f
- SHA256: 6c88a4f12808185c4207170afe2ffedef2fba01558b7fae88187358eac369bf6

## Secrets

### Continue

You need two controllers.

1. When GAME OVER appears you have about 4 seconds. Hold **Select** on controller 1, and on **controller 2** press **A** and **B**, and nothing else.
2. Press **Start** on the title screen.

You begin at the scene that you had reached.

Confirmed: tried in the emulator. After a GAME OVER in scene 5 the next game began at scene 5.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8226, RESET $8000, IRQ $8000.

Status: **from code; the code was run in MesenCE.**

Buttons: `$17`/`$18` held, `$1D`/`$1E` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$8EEB wants Select in `$17` and collects `$1E` in `$3B`, which must be exactly 3. $84A4 then starts at the course `$56`.

### Emulator notes

The first game was made to begin at scene 5 by hand (`$3C` = 4 at $851F). All cars were lost, the GAME OVER screen ($8EB6) came, and the buttons were pressed there: `$3B` = 3, `$56` = 4, and Start on the title gave SCENE 05.
