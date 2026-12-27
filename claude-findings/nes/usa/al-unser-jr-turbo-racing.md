# Al Unser Jr. Turbo Racing (U)

Al Unser Jr. Turbo Racing (USA).nes

- MD5: 020ab24e69f7d5aeb1be870f6c123ed0
- SHA1: 9fdd026f250c657d83bbf874bca2f8c21cf7b55b
- SHA256: e8774d5969ccc393e2365fda914a3a81a818c8a693e28e6047ec5ca8f1934e6d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E9E4, RESET $FF80, IRQ $EA26.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EA13. Buttons in `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 6 $800B: "DATA EAST"
