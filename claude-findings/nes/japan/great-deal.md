# Great Deal (J)

Great Deal (Japan) (En).nes

- MD5: e65e59bdf4aad6071742023037ce4f3d
- SHA1: 85a21558103d919fb1e820927a462b255d88694d
- SHA256: 0a7ef9196b0aa4b599092a4a15f5f16a3209d24154f82fb0b3f902836a6e6982

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $F4B6, RESET $FFB4, IRQ $F4DF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F8C5. Buttons in `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $9697: "Wani"
