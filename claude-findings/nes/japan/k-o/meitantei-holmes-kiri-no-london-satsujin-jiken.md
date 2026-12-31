# Meitantei Holmes - Kiri no London Satsujin Jiken (J)

Meitantei Holmes - Kiri no London Satsujin Jiken (Japan).nes

- MD5: df54f1e099c9ecb7164166372a84fb7f
- SHA1: b915c71fea08c18b228c0a35fec4311ddb07972f
- SHA256: d1fba9ecd0e8463b98aa15cb07a4054275c56121223442e9b9e81ef1fc343307

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C423, RESET $FFB0, IRQ $FFB0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CF11. Buttons in `$00`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
