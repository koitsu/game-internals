# Igo Shinan '91 (J)

Igo Shinan '91 (Japan).nes

- MD5: 6482cdf251a866014772949406b022d8
- SHA1: 0f27aef82f07d21583c0f8f85327844bc3e6cf39
- SHA256: 5e02b2990bf90be22839c5310a30285dbba37bdcb4bb883fb3afd29f05617455

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C200, RESET $FFC0, IRQ $C100.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C606. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
