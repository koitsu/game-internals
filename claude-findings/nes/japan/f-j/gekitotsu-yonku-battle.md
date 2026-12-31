# Gekitotsu Yonku Battle (J)

Gekitotsu Yonku Battle (Japan).nes

- MD5: 0d88b65053711215b62d176133477385
- SHA1: 33d58b67cb161a2a3a2f2193745444499645de17
- SHA256: 878d4e9175d71c225dc1863231a883f5f385e3581b479b10295f4dd7bbda66b6

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0A0, RESET $C02F, IRQ $C02F.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DBD3. Buttons in `$0682`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
