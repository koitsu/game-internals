# Meitantei Holmes - Kiri no London Satsujin Jiken (J)

Meitantei Holmes - Kiri no London Satsujin Jiken (Japan).nes

- MD5: df54f1e099c9ecb7164166372a84fb7f
- SHA1: b915c71fea08c18b228c0a35fec4311ddb07972f
- SHA256: d1fba9ecd0e8463b98aa15cb07a4054275c56121223442e9b9e81ef1fc343307

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C423, RESET $FFB0, IRQ $FFB0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CF11. Buttons in `$00`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
