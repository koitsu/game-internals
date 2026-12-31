# Burai Fighter (J)

Burai Fighter (Japan).nes

- MD5: 53b08e662284f7b0531fb4161f17c0f6
- SHA1: e09768f6c23d379b2ab8907303a4896112aca0d6
- SHA256: b419c600638f3b0eaff730bcb7d4fb3816e016cfe95679d08281e496c9360e07

## Secrets

### Passwords

Choose PASSWORD on the title screen. Up and Down turn the wheel and **A** takes a letter. Press **A** once more after the fourth letter; Start does nothing here.

- **LOBB**: all weapons at their highest
- **KAGA**: 100 lives
- **GOOD**: the level ULTIMATE, stage 1

The passwords for all stages are the same as in the [American version](../../usa/a-e/burai-fighter.md).

Confirmed: these three were tried in the emulator. The passwords for the stages were not tried here, but this part of the program is exactly the same as in the American version.

## Technical details

Mapper 4, 2x16K PRG, 4x8K CHR. NMI $F99C, RESET $F8E2, IRQ $FC94.

Status: **from code; LOBB, KAGA and GOOD were run in MesenCE.**

Buttons: `$3D` both controllers, `$3E`/`$74` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

The password program is stored with the graphics (CHR). The list is at $0302, the check at $048B.

### Emulator notes

Nothing was set in RAM.

- LOBB: `$C3`, `$C4`, `$C5` = $20; the status line shows A for LASER, RING and MISSILE.
- KAGA: `$072F` = $64 (100).
- GOOD: accepted, STAGE 1 begins with "PASSWORD GOOD" on the screen. The level itself is not shown.
