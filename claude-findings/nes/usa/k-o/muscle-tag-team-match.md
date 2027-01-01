# M.U.S.C.L.E. - Tag Team Match (U)

M.U.S.C.L.E. - Tag Team Match (USA).nes

- MD5: 13b5b8c16918615681fa3868cfbd9bdc
- SHA1: b556c8dac351fc1c1948c64f630bbb148d5a753f
- SHA256: 7fba7b0e491b4d271b35521a3543317aaac3ad7c1c65f2b6ecfa91569ff4da65

## Secrets

### Choose the round

1. Start a game for **one player**.
2. On the screen SELECT, before you have chosen your last wrestler, hold **B** on controller 1 and **A + B** on controller 2.
3. Press **Up** or **Down** on controller 2. Each press changes the round in which you begin. No number is shown.
4. Let go and choose your wrestlers.

Confirmed: tried in the emulator: the number of the round went from 1 to 4 and back to 3. We did not play a match. An earlier version of this file said that the code could not be reached. That was wrong.

The Japanese version has the same code.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $86CB, RESET $8000, IRQ $8764.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Buttons: `$FA`/`$FB` held, `$F4`/`$F5` before. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Choice of the round

$C943 is part of the routine for the choice of the wrestlers; $C91F and $C925 branch to it. It needs `$0324` not 0 (game for one), `$FB` A + B and `$FA` B held, and a new press of Up or Down on controller 2. Then `$0325`, the number of the round, goes up or down by 1.

Seen in MesenCE (31 December 2026), `$0324` = $FF: Up twice: `$0325` = 3, Up: 4, Down: 3. Control run without B on controller 1: 1.
