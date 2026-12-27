# Shikinjou (J)

Shikinjou (Japan).nes

- MD5: d2b173c03655258aa42919374d699240
- SHA1: 46bc15e30d2ac5a9333b7fab85669d1c33f2e711
- SHA256: 8656ef0a7bd47705a8a31ac003e7c0f01be75c2dd2a26779bb1e72ddd98eec79

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D3A5. Buttons in `$8E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
