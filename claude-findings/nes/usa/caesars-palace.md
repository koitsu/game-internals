# Caesars Palace (U)

Caesars Palace (USA).nes

- MD5: 16b4e75f602216569e2f900eb960506e
- SHA1: 15081e635f46bbea94282864c218c25b3ef33cba
- SHA256: 56c5afa1cb3663bb813bb55e97dc3a3ea76073f607c5d7b3978a020807299ae0

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FFB2, IRQ $FFB2.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0436` raw, one byte for each button in `$03CE`-`$03D5` (Right first, A last), previous `$03D6`-`$03DD`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
