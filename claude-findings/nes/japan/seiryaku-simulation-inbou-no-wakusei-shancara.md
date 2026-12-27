# Seiryaku Simulation - Inbou no Wakusei - Shancara (J)

Seiryaku Simulation - Inbou no Wakusei - Shancara (Japan).nes

- MD5: 4cac28352577bc52b503bcaee3616756
- SHA1: f299790ddce5194a583f97d4c7e5ef791d98420b
- SHA256: f316655944a77c1c55b9f4b4b0dd8d1765bf0ab725493252fe0111e6ae2f66c5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E2E4, RESET $E000, IRQ $E242.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $B4C8, bank 3 $B4C8. Buttons in `$0600`, `$0601`, `$07`, `$D6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
