# John Elway's Quarterback (U)

John Elway's Quarterback (USA).nes

- MD5: bb231c1f1d19349b66d8c607a8617477
- SHA1: d36c90f7bad4cb5959b66908a8f18037ff2ab728
- SHA256: cb72215141798e124a274d9da98fb12e0cbdbb03dcf66e9b5428d7c8d71dd1ed

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8087, RESET $FF87, IRQ $8087.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8282. Buttons in `$25`, `$27`, `$0742`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
