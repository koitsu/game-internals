# M.U.S.C.L.E. - Tag Team Match (U)

M.U.S.C.L.E. - Tag Team Match (USA).nes

- MD5: 13b5b8c16918615681fa3868cfbd9bdc
- SHA1: b556c8dac351fc1c1948c64f630bbb148d5a753f
- SHA256: 7fba7b0e491b4d271b35521a3543317aaac3ad7c1c65f2b6ecfa91569ff4da65

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $86CB, RESET $8000, IRQ $8764.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$FA`/`$FB` held, `$F4`/`$F5` before. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Leftover: a routine at $C943 changes the number of the round `$0325` up or down with A + B + Up or Down on controller 2 and B on controller 1, but nothing calls it.
