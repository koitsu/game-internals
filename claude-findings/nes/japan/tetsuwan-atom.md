# Tetsuwan Atom (J)

Tetsuwan Atom (Japan).nes

- MD5: 518f820444223e528cfa1e4fb497539c
- SHA1: f9ad5428a6440344d01b13de5414a37683272227
- SHA256: 10f61e742212870b35814fd12c828d2b17743d558dda65635ecac68fd08510a0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E101, RESET $E0A5, IRQ $E253.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E2A5. Buttons in `$1C`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
