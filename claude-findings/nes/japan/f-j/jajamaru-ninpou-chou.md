# Jajamaru Ninpou Chou (J)

Jajamaru Ninpou Chou (Japan).nes

- MD5: 7511ba5323eb4a79cbe57139ddd6a881
- SHA1: ab56c716922b22046e9d756885df4d25da20e0ad
- SHA256: 1c1bb97e6a22ed66a3d06fa60059aa552b1a2c4109b90e841c18d2ce56dd5fc2

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $FFE0, IRQ $C02B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C65B. Buttons in `$0607`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
