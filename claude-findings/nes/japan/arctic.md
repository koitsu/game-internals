# Arctic (J)

Arctic (Japan).nes

- MD5: 09c110c7d4ce009d4285bcd9f2b64dfd
- SHA1: 5cf6916efc814b444e0a665ef7669c26469f0b20
- SHA256: 60ced578410cc7e1948d7bc795272b79de74cf7549e78fd85890f31e18409570

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C96A. Buttons in `$3C`, `$4E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
