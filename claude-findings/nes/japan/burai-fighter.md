# Burai Fighter (J)

Burai Fighter (Japan).nes

- MD5: 53b08e662284f7b0531fb4161f17c0f6
- SHA1: e09768f6c23d379b2ab8907303a4896112aca0d6
- SHA256: b419c600638f3b0eaff730bcb7d4fb3816e016cfe95679d08281e496c9360e07

## Secrets

### Passwords

Choose PASSWORD on the title screen.

- **LOBB**: all weapons at their highest
- **KAGA**: 100 lives
- **GOOD**: the level ULTIMATE, stage 1

The passwords for all stages are the same as in the [American version](../usa/burai-fighter.md).

Not tried yet: this comes from reading the game's code. The part of the program with the passwords is exactly the same as in the American version.

## Technical details

Mapper 4, 2x16K PRG, 4x8K CHR. NMI $F99C, RESET $F8E2, IRQ $FC94.

Status: **from code.** Nothing was run.

Buttons: `$3D` both controllers, `$3E`/`$74` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

The password program is stored with the graphics (CHR). The list is at $0302, the check at $048B.
