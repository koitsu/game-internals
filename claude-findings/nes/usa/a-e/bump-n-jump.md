# Bump 'n' Jump (U)

Bump 'n' Jump (USA).nes

- MD5: bfa1a5409bbbbd41cd9bff2018da0341
- SHA1: 9f9f6377ca6f15f21b8560ff3f80d32ed7640f92
- SHA256: 40e45122fc9ecbda7e94a18c3b4ff6b5022675220872bbc6f02107ec842ce6a6

## Secrets

### Continue

You need two controllers.

1. When GAME OVER appears you have about 4 seconds. Hold **Select** on controller 1, and on **controller 2** press **A** and **B**, and nothing else.
2. Press **Start** on the title screen.

You begin at the scene that you had reached.

Confirmed: tried in the emulator. After a GAME OVER in scene 5 the next game began at scene 5.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81F9, RESET $8000, IRQ $8000.

Status: **from code; the code was run in MesenCE.**

Buttons: `$17`/`$18` held, `$1D`/`$1E` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$8EC9 wants Select in `$17` and collects `$1E` in `$3B`, which must be exactly 3. $8480 then starts at the course `$56`.

### Emulator notes

The first game was made to begin at scene 5 by hand (`$3C` = 4 at $84FD). All cars were lost, the GAME OVER screen ($8E94) came, and the buttons were pressed there: `$3B` = 3, `$56` = 4, and Start on the title gave SCENE 05. With Up pressed as well on controller 2, `$3B` = $13, which $8482 does not accept.
