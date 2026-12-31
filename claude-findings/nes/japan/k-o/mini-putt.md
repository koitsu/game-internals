# Mini-Putt (J)

Mini-Putt (Japan).nes

- MD5: d4d0dc17a0038af101b36baf9ffcadbf
- SHA1: 75741aa78f9fb877047357d1a7019827cf7415a9
- SHA256: 7eb01afde3d6d1e32e44a89a4af36547d749c839e9b86df2f1df168e2b6596fd

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05D, RESET $C000, IRQ $C09B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$35` and `$36` (controllers 1 and 2), new press in `$37` by the mask in `$39`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
