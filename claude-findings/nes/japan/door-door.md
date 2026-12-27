# Door Door (J)

Door Door (Japan).nes

- MD5: 95aad89a763afe83b6128b6f46431c28
- SHA1: d45149b8d2e9a1d65687e614550355546cc3efc9
- SHA256: 8f58cc8735562462e3298093d042d14892fcdd4b2c54046da940297f03c91c5d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C000, RESET $C3B5, IRQ $EF25.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C761, bank 0 $DE37. Buttons in `$E7`, `$E6`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
