# Moero!! Pro Tennis (J)

Moero!! Pro Tennis (Japan).nes

- MD5: 9952be9a910f7fe214fe57f3a9b790a9
- SHA1: 9b6e8fef7cbf38d81a1fa18868e05281ff2d34c9
- SHA256: 7295ce40e8c1b917e38e142019dac3b77fbfa3b53ac39a4dad9f1c8a22c5cd17

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 72, 8x16K PRG, 16x8K CHR. NMI $C1EA, RESET $C140, IRQ $C263.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C36C. Buttons in `$6B`, `$74`, `$73`, `$70`, `$71`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
