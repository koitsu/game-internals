# Shounen Ashibe - Nepal Daibouken no Maki (J)

Shounen Ashibe - Nepal Daibouken no Maki (Japan).nes

- MD5: 57c78801e041ff8fb25db763082406b7
- SHA1: 9822635820362e7d4d2f5e52659b65261a125491
- SHA256: c5478aa4eaab1de3f8dab4084d617e6f96f078ae947c359762f8ec5f981e575d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E180, RESET $E100, IRQ $E28A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EA96. Buttons in `$0200`, `$0202`, `$0201`, `$0204`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
