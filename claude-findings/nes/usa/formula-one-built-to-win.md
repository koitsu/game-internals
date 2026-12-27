# Formula One - Built to Win (U)

Formula One - Built to Win (USA).nes

- MD5: 1d18e2f957a921dda588171f09b487f3
- SHA1: 65085e6156e09dc56b5b2195814891df98393f9f
- SHA256: da65ab012cbecb595dde248c2af2b86cdd3d85f94a8d9d158a6abe3205cc77d0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F853, RESET $FFD5, IRQ $FFFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E0B6. Buttons in `$5C`, `$00`, `$29`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
